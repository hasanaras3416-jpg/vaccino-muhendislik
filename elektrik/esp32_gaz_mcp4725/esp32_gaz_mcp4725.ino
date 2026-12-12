/*
  Vaccino — ESP32 + MCP4725 (12 bit I2C DAC) ile gaz kontrolü (atölye / tezgâh testi)
  Analog gaz girişli BLDC sürücü içindir (SEM-G4 gazı UART ile alır, ona uygulanmaz).
  Kart: ESP32 DevKit (ESP32-WROOM-32). Arduino-ESP32 çekirdeği 2.x ve 3.x ile yazıldı. Wi-Fi/Bluetooth kullanılmaz.

  NE YAPAR
    Gaz pedalını (hall, 3 kablo, 5 V) bölücü üzerinden GPIO34'ten okur, MCP4725 ile sürücüye analog gaz verir.
    Modlar (seri monitör 115200, "Satır sonu: Yeni satır"):
      p        pedal modu (varsayılan)
      s 40     seri mod: gaz %40 (pedal yok sayılır). Başka moddan geçişte önce kilitlenir; "HAZIR" sonrası tekrar yazın
      t        test profili: %25×5 s → %75×5 s → %100×2 s → dur. Yalnız SERI modda ve kilit açıkken başlar
      0        gaz sıfır (seri modda kalır)
      x        anında gaz sıfır + KİLİT, mod SERI'ye geçer (Enter beklemez; test profili de durur)
      k        kalibrasyon: pedal gerilimini canlı yazar (tekrar k ile kapanır)
      ?        durum

  GÜVENLİK KATMANLARI (hiçbiri akü şalterinin yerini tutmaz: tekerler havada, şalter elinizde)
    1. Gaz kelepçesi: GPIO27 → N-MOSFET, gaz hattını GND'ye çeker. Kapı 10 kΩ ile 3,3 V'a bağlı olduğundan ESP32
       resetlenirken / açılırken (pinler boşta) hat KENDİLİĞİNDEN 0 V'tadır. Kod yalnızca kilit açıkken bırakır.
    2. İlk açılışta MCP4725'in EEPROM'una rölanti değeri yazılır (fabrika değeri yarım skala ≈ 2,5 V = yarım gaz!).
    3. Pedal kablosu koparsa / kısa devre olursa gaz sıfır ve kilit.
    4. Açılışta ve her hatadan sonra pedal rölantide görülmeden gaz verilmez (kilit).
    5. STOP butonu (GPIO32) ve "x" kilitler. Kilit YALNIZ şu koşul 1 s kesintisiz sağlanınca açılır: STOP bırakılmış ve
       pedal modunda pedal rölantide/sağlam, seri modda hedef %0. Hiçbir seri komut kilidi doğrudan açamaz.
    6. Gaz artışı rampalı (%60/s), azalışı hızlı (%300/s). Görev bekçisi (task watchdog) 300 ms, I2C zaman aşımı.

  KALİBRASYON: V_REF, V_BOS / V_TAM (sürücünün gaz aralığı) ve P_BOS / P_TAM (pedalın aralığı) değerlerini
  multimetre ve "k" komutuyla ölçüp aşağıya yazın. [VARSAYIM] etiketli her değer ölçülmeden doğru kabul edilmez.
*/
#include <Wire.h>
#include <esp_task_wdt.h>
#include <esp_arduino_version.h>

// ----------------------------------------------------------------- ayarlar
const float V_REF = 5.00;   // [VARSAYIM] DAC besleme = DevKit 5V/VIN pini (USB'de 4,7–5,0 V); ölçüp yazın
const float V_BOS = 0.90;   // [VARSAYIM] sürücünün "gaz yok" gerilimi (V)
const float V_TAM = 4.20;   // [VARSAYIM] sürücünün tam gaz gerilimi (V)
const float P_BOS = 0.85;   // [VARSAYIM] pedal bırakıkken pedal sinyali (V, bölücüden önce); "k" ile ölçün
const float P_TAM = 4.20;   // [VARSAYIM] pedal sonuna kadar basılıyken pedal sinyali (V)
const float BOLUCU = 15.0 / (10.0 + 15.0);   // pedal sinyali → 10 kΩ → GPIO34 → 15 kΩ → GND  (5 V → 3,0 V)
const float P_ALT = 0.40, P_UST = 4.70;   // bu aralık dışı = kablo kopuk / kısa devre
const float OLU_BOLGE = 3.0;               // % — pedalın ilk %3'ü yok sayılır
const float RAMPA_ARTIS = 60.0, RAMPA_AZALIS = 300.0;   // %/s

const uint8_t PIN_SDA = 21, PIN_SCL = 22, PIN_PEDAL = 34, PIN_STOP = 32, PIN_KELEPCE = 27, PIN_LED = 2;
const uint16_t DONGU_MS = 10;   // 100 Hz

// ----------------------------------------------------------------- MCP4725
uint8_t dacAdr = 0;

bool dacBul() {                                   // 0x60–0x67 arasında ilk yanıt veren
  for (uint8_t a = 0x60; a <= 0x67; a++) { Wire.beginTransmission(a); if (Wire.endTransmission() == 0) { dacAdr = a; return true; } }
  return false;
}
bool dacYaz(uint16_t kod) {                       // hızlı yazma (EEPROM'a dokunmaz)
  kod = min(kod, (uint16_t)4095);
  Wire.beginTransmission(dacAdr); Wire.write((uint8_t)(kod >> 8)); Wire.write((uint8_t)(kod & 0xFF));
  return Wire.endTransmission() == 0;
}
int dacEepromOku() {                              // EEPROM'daki açılış kodu; hata: -1
  if (Wire.requestFrom(dacAdr, (uint8_t)5) != 5) return -1;
  uint8_t b[5]; for (uint8_t i = 0; i < 5; i++) b[i] = Wire.read();
  return ((b[3] & 0x0F) << 8) | b[4];
}
bool dacEepromYaz(uint16_t kod) {                 // DAC + EEPROM (yalnızca farklıysa, ömür için)
  Wire.beginTransmission(dacAdr); Wire.write(0x60); Wire.write((uint8_t)(kod >> 4)); Wire.write((uint8_t)((kod & 0x0F) << 4));
  if (Wire.endTransmission() != 0) return false;
  for (uint8_t i = 0; i < 20; i++) {              // RDY biti 1 olana kadar bekle (tipik 25 ms)
    delay(5); esp_task_wdt_reset();
    if (Wire.requestFrom(dacAdr, (uint8_t)1) == 1 && (Wire.read() & 0x80)) return true;
  }
  return false;
}
uint16_t voltKod(float v) { return (uint16_t)constrain(v / V_REF * 4095.0 + 0.5, 0, 4095); }
uint16_t yuzdeKod(float y) { return voltKod(V_BOS + (V_TAM - V_BOS) * constrain(y, 0, 100) / 100.0); }

// ----------------------------------------------------------------- durum
enum Mod : uint8_t { PEDAL, SERI, TEST };
Mod mod = PEDAL;
bool kilit = true;            // açılışta kilitli
float hedef = 0, cikis = 0;   // %
float seriHedef = 0;
bool kalibrasyon = false;
unsigned long rolantiBas = 0, testBas = 0, sonYazdir = 0;
const char *kilitNedeni = "acilis";

float pedalVolt() {                              // pedal sinyali (bölücüden önceki gerilim), V
  uint32_t t = 0; for (uint8_t i = 0; i < 4; i++) t += analogReadMilliVolts(PIN_PEDAL);   // çekirdeğin kalibre okuması
  return t / 4.0 / 1000.0 / BOLUCU;
}
void kelepce(bool kapali) { digitalWrite(PIN_KELEPCE, kapali ? HIGH : LOW); }   // HIGH = gaz hattı GND'de
void kilitle(const char *neden) {
  if (!kilit) { Serial.print(F("KILIT: ")); Serial.println(neden); }
  kilit = true; kilitNedeni = neden; cikis = 0; hedef = 0; kelepce(true); dacYaz(yuzdeKod(0));
  rolantiBas = millis();                         // 1 s bekleme kilitlenme anından başlar
}

void durumYaz(float pv) {
  Serial.print(F("mod=")); Serial.print(mod == PEDAL ? F("pedal") : mod == SERI ? F("seri") : F("test"));
  Serial.print(F(" kilit=")); Serial.print(kilit ? kilitNedeni : "yok");
  Serial.print(F(" pedal=")); Serial.print(pv, 2); Serial.print(F(" V hedef=%")); Serial.print(hedef, 0);
  Serial.print(F(" cikis=%")); Serial.print(cikis, 1); Serial.print(F(" (")); Serial.print(V_BOS + (V_TAM - V_BOS) * cikis / 100.0, 2); Serial.println(F(" V)"));
}

void komutOku() {
  static char satir[16]; static uint8_t n = 0;
  while (Serial.available()) {
    char c = Serial.read();
    if (c == 'x') { mod = SERI; seriHedef = 0; kilitle("x"); Serial.println(F("GAZ SIFIR + KILIT (seri mod)")); n = 0; continue; }
    if (c != '\n' && c != '\r') { if (n < sizeof(satir) - 1) satir[n++] = c; continue; }
    if (n == 0) continue;
    satir[n] = 0; n = 0;
    switch (satir[0]) {
      case 'p': mod = PEDAL; kilitle("mod degisti"); Serial.println(F("PEDAL modu; pedali birakin")); break;
      case 's': { int y = atoi(satir + 1);
                  if (mod != SERI) { mod = SERI; seriHedef = 0; kilitle("mod degisti"); Serial.println(F("SERI moda gecildi; HAZIR yazinca tekrar 's N'")); break; }
                  if (kilit) { Serial.println(F("Kilitli: STOP birakili ve hedef %0 iken 1 s sonra HAZIR; sonra tekrar 's N'")); break; }
                  seriHedef = constrain(y, 0, 100); Serial.print(F("SERI hedef %")); Serial.println(seriHedef, 0); } break;
      case '0': seriHedef = 0; Serial.println(F("GAZ SIFIR")); break;
      case 't': if (mod != SERI || kilit) {
                  if (mod != SERI) { mod = SERI; seriHedef = 0; kilitle("mod degisti"); }
                  Serial.println(F("Test icin once SERI modda HAZIR olmali; HAZIR yazinca tekrar 't'")); break; }
                mod = TEST; testBas = millis(); Serial.println(F("TEST: %25x5s, %75x5s, %100x2s")); break;
      case 'k': kalibrasyon = !kalibrasyon; break;
      case '?': durumYaz(pedalVolt()); break;
      default: Serial.println(F("komutlar: p | s 40 | t | 0 | x | k | ?"));
    }
  }
}

float testHedef(unsigned long t) {
  if (t < 5000) return 25;
  if (t < 10000) return 75;
  if (t < 12000) return 100;
  mod = SERI; seriHedef = 0; Serial.println(F("TEST bitti, gaz sifir (seri mod)")); return 0;
}

void setup() {
  pinMode(PIN_KELEPCE, OUTPUT); kelepce(true);    // önce gaz hattını kelepçele
  pinMode(PIN_STOP, INPUT_PULLUP); pinMode(PIN_LED, OUTPUT);
  Serial.begin(115200);
  delay(200);
  Wire.begin(PIN_SDA, PIN_SCL); Wire.setClock(400000); Wire.setTimeOut(10);   // I2C takılırsa kod donmasın
  if (!dacBul()) {
    Serial.println(F("HATA: MCP4725 bulunamadi (seviye donusturucu: GPIO21->SDA, GPIO22->SCL; DAC VCC=5V, GND)"));
    while (1) { digitalWrite(PIN_LED, millis() / 100 % 2); delay(10); }
  }
  dacYaz(yuzdeKod(0));                          // önce RAM: anında rölanti
  if (dacEepromOku() != (int)yuzdeKod(0)) {     // açılış değeri rölanti değilse bir kez yaz
    Serial.print(F("EEPROM acilis degeri rolantiye yaziliyor... "));
    Serial.println(dacEepromYaz(yuzdeKod(0)) ? F("tamam") : F("HATA"));
  }
  Serial.print(F("Vaccino gaz, ESP32 (MCP4725 @0x")); Serial.print(dacAdr, HEX); Serial.println(F(")."));
  Serial.println(F("Tekerler havada, aku salteri elinizde. Pedal rolantide 1 s -> kilit acilir."));
  Serial.println(F("komutlar: p | s 40 | t | 0 | x | k | ?"));
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  esp_task_wdt_config_t wdt = { .timeout_ms = 300, .idle_core_mask = 0, .trigger_panic = true };
  esp_task_wdt_reconfigure(&wdt);               // 3.x: bekçi çekirdekçe başlatılmış, yeniden ayarla
#else
  esp_task_wdt_init(1, true);                   // 2.x: saniye cinsinden (en az 1 s)
#endif
  esp_task_wdt_add(NULL);                       // loop görevini bekçiye ekle
}

void loop() {
  static unsigned long son = 0;
  esp_task_wdt_reset();
  komutOku();
  unsigned long simdi = millis();
  if (simdi - son < DONGU_MS) { delay(1); return; }
  float dt = (simdi - son) / 1000.0; son = simdi;

  float pv = pedalVolt();
  bool pedalHatali = (pv < P_ALT || pv > P_UST);
  float pedalYuzde = constrain((pv - P_BOS) / (P_TAM - P_BOS) * 100.0, 0, 100);
  if (pedalYuzde < OLU_BOLGE) pedalYuzde = 0;

  if (digitalRead(PIN_STOP) == LOW) { kilitle("STOP"); rolantiBas = simdi; }
  else if (mod == PEDAL && pedalHatali) { kilitle("pedal kablosu"); rolantiBas = simdi; }

  if (kilit) {                                  // kilit çözme: TEK yol, koşul 1 s kesintisiz
    if (mod == TEST) { mod = SERI; seriHedef = 0; }   // kilitliyken test profili sürmez
    bool kosul = digitalRead(PIN_STOP) == HIGH &&
                 (mod == PEDAL ? (!pedalHatali && pedalYuzde == 0) : (seriHedef == 0));
    if (!kosul) rolantiBas = simdi;
    else if (simdi - rolantiBas > 1000) { kilit = false; Serial.println(mod == PEDAL ? F("HAZIR") : F("HAZIR (seri, %0)")); }
    hedef = 0;
  } else {
    hedef = (mod == PEDAL) ? pedalYuzde : (mod == SERI) ? seriHedef : testHedef(simdi - testBas);
  }

  float fark = hedef - cikis;                   // rampa
  float adim = (fark > 0 ? RAMPA_ARTIS : RAMPA_AZALIS) * dt;
  cikis += constrain(fark, -adim, adim);
  if (!dacYaz(yuzdeKod(cikis))) { kilitle("I2C hatasi"); }
  if (!kilit) kelepce(false);                   // kelepçe yalnızca kilit açıkken kalkar
  digitalWrite(PIN_LED, cikis > 0.5);

  if (kalibrasyon && simdi - sonYazdir > 200) { sonYazdir = simdi; Serial.print(F("pedal ")); Serial.print(pv, 3); Serial.println(F(" V")); }
  else if (!kalibrasyon && cikis > 0.5 && simdi - sonYazdir > 500) { sonYazdir = simdi; durumYaz(pv); }
}
