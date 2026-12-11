/*
  Vaccino — Arduino Uno + MCP4725 (12 bit I2C DAC) ile gaz kontrolü (atölye / tezgâh testi)
  Analog gaz girişli BLDC sürücü içindir (SEM-G4 gazı UART ile alır, ona uygulanmaz).

  NE YAPAR
    Gaz pedalını (hall, 3 kablo) A0'dan okur, MCP4725 ile sürücüye temiz bir analog gaz gerilimi verir.
    Modlar (seri monitör 115200, "Satır sonu: Yeni satır"):
      p        pedal modu (varsayılan)
      s 40     seri mod: gaz %40 (pedal yok sayılır)
      t        test profili: %25×5 s → %75×5 s → %100×2 s → dur
      0        gaz sıfır (seri modda kalır)
      x        anında gaz sıfır (Enter beklemez)
      k        kalibrasyon: pedal gerilimini canlı yazar (tekrar k ile kapanır)
      ?        durum

  GÜVENLİK KATMANLARI (hiçbiri akü şalterinin yerini tutmaz: tekerler havada, şalter elinizde)
    1. DAC, Uno'nun D7 pininden beslenir: Uno resetlenirse (seri monitör açılınca da resetlenir) pin boşa düşer,
       DAC söner, gaz hattı 10 kΩ ile 0 V'a çekilir.
    2. İlk açılışta MCP4725'in EEPROM'una rölanti değeri yazılır (fabrika değeri yarım skala ≈ 2,5 V = yarım gaz!).
    3. Pedal kablosu koparsa (A0 < 0,40 V ya da > 4,70 V) gaz sıfır ve kilit.
    4. Açılışta ve her hatadan sonra pedal rölantide görülmeden gaz verilmez (kilit).
    5. STOP butonu (D3) kilitler; çözmek için butonu bırakıp pedalı 1 s rölantide tutun.
    6. Gaz artışı rampalı (%60/s), azalışı hızlı (%300/s). Donanım bekçi köpeği (watchdog) 250 ms.

  KALİBRASYON: V_BOS / V_TAM (sürücünün gaz aralığı) ve P_BOS / P_TAM (pedalın aralığı) değerlerini
  multimetre ve "k" komutuyla ölçüp aşağıya yazın. [VARSAYIM] etiketli her değer ölçülmeden doğru kabul edilmez.
*/
#include <Wire.h>
#include <avr/wdt.h>

// ----------------------------------------------------------------- ayarlar
const float V_REF = 5.00;   // [VARSAYIM] DAC besleme = D7 pin gerilimi (USB'de 4,7–5,0 V); ölçüp yazın
const float V_BOS = 0.90;   // [VARSAYIM] sürücünün "gaz yok" gerilimi (V)
const float V_TAM = 4.20;   // [VARSAYIM] sürücünün tam gaz gerilimi (V)
const float P_BOS = 0.85;   // [VARSAYIM] pedal bırakıkken A0 gerilimi (V); "k" ile ölçün
const float P_TAM = 4.20;   // [VARSAYIM] pedal sonuna kadar basılıyken A0 gerilimi (V)
const float P_ALT = 0.40, P_UST = 4.70;   // bu aralık dışı = kablo kopuk / kısa devre
const float OLU_BOLGE = 3.0;               // % — pedalın ilk %3'ü yok sayılır
const float RAMPA_ARTIS = 60.0, RAMPA_AZALIS = 300.0;   // %/s

const uint8_t PIN_DAC_GUC = 7, PIN_STOP = 3, PIN_PEDAL = A0, PIN_LED = 13;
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
    delay(5); wdt_reset();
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

float pedalVolt() {
  uint16_t t = 0; for (uint8_t i = 0; i < 4; i++) t += analogRead(PIN_PEDAL);
  return t / 4.0 * V_REF / 1023.0;
}
void kilitle(const char *neden) {
  if (!kilit) { Serial.print(F("KILIT: ")); Serial.println(neden); }
  kilit = true; kilitNedeni = neden; cikis = 0; hedef = 0; dacYaz(yuzdeKod(0));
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
    if (c == 'x') { seriHedef = 0; hedef = 0; cikis = 0; dacYaz(yuzdeKod(0)); Serial.println(F("GAZ SIFIR")); n = 0; continue; }
    if (c != '\n' && c != '\r') { if (n < sizeof(satir) - 1) satir[n++] = c; continue; }
    if (n == 0) continue;
    satir[n] = 0; n = 0;
    switch (satir[0]) {
      case 'p': mod = PEDAL; kilitle("mod degisti"); Serial.println(F("PEDAL modu; pedali birakin")); break;
      case 's': { int y = atoi(satir + 1); seriHedef = constrain(y, 0, 100);
                  if (mod != SERI) { mod = SERI; kilit = false; } Serial.print(F("SERI hedef %")); Serial.println(seriHedef, 0); } break;
      case '0': seriHedef = 0; Serial.println(F("GAZ SIFIR")); break;
      case 't': mod = TEST; kilit = false; testBas = millis(); Serial.println(F("TEST: %25x5s, %75x5s, %100x2s")); break;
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
  wdt_disable();
  pinMode(PIN_STOP, INPUT_PULLUP); pinMode(PIN_LED, OUTPUT);
  pinMode(PIN_DAC_GUC, OUTPUT); digitalWrite(PIN_DAC_GUC, HIGH);   // DAC'a güç ver
  Serial.begin(115200);
  delay(10);                                    // DAC açılışı (EEPROM'daki değerle başlar)
  Wire.begin(); Wire.setClock(400000); Wire.setWireTimeout(3000, true);   // I2C takılırsa kod donmasın
  if (!dacBul()) { Serial.println(F("HATA: MCP4725 bulunamadi (SDA=A4, SCL=A5, VCC=D7, GND)")); digitalWrite(PIN_DAC_GUC, LOW); while (1) { digitalWrite(PIN_LED, millis() / 100 % 2); } }
  dacYaz(yuzdeKod(0));                          // önce RAM: anında rölanti
  if (dacEepromOku() != (int)yuzdeKod(0)) {     // açılış değeri rölanti değilse bir kez yaz
    Serial.print(F("EEPROM acilis degeri rolantiye yaziliyor... "));
    Serial.println(dacEepromYaz(yuzdeKod(0)) ? F("tamam") : F("HATA"));
  }
  Serial.print(F("Vaccino gaz (MCP4725 @0x")); Serial.print(dacAdr, HEX); Serial.println(F(")."));
  Serial.println(F("Tekerler havada, aku salteri elinizde. Pedal rolantide 1 s -> kilit acilir."));
  Serial.println(F("komutlar: p | s 40 | t | 0 | x | k | ?"));
  wdt_enable(WDTO_250MS);
}

void loop() {
  static unsigned long son = 0;
  wdt_reset();
  komutOku();
  unsigned long simdi = millis();
  if (simdi - son < DONGU_MS) return;
  float dt = (simdi - son) / 1000.0; son = simdi;

  float pv = pedalVolt();
  bool pedalHatali = (pv < P_ALT || pv > P_UST);
  float pedalYuzde = constrain((pv - P_BOS) / (P_TAM - P_BOS) * 100.0, 0, 100);
  if (pedalYuzde < OLU_BOLGE) pedalYuzde = 0;

  if (digitalRead(PIN_STOP) == LOW) { kilitle("STOP"); rolantiBas = simdi; }
  else if (mod == PEDAL && pedalHatali) { kilitle("pedal kablosu"); rolantiBas = simdi; }

  if (kilit) {                                  // kilit çözme: pedal rölantide (ve sağlam) 1 s
    if (mod == PEDAL && !pedalHatali && pedalYuzde == 0 && digitalRead(PIN_STOP) == HIGH) {
      if (simdi - rolantiBas > 1000) { kilit = false; Serial.println(F("HAZIR")); }
    } else rolantiBas = simdi;
    if (mod != PEDAL && digitalRead(PIN_STOP) == HIGH && simdi - rolantiBas > 1000) { kilit = false; mod = SERI; seriHedef = 0; Serial.println(F("HAZIR (seri, %0)")); }
    hedef = 0;
  } else {
    hedef = (mod == PEDAL) ? pedalYuzde : (mod == SERI) ? seriHedef : testHedef(simdi - testBas);
  }

  float fark = hedef - cikis;                   // rampa
  float adim = (fark > 0 ? RAMPA_ARTIS : RAMPA_AZALIS) * dt;
  cikis += constrain(fark, -adim, adim);
  if (!dacYaz(yuzdeKod(cikis))) { kilitle("I2C hatasi"); }
  digitalWrite(PIN_LED, cikis > 0.5);

  if (kalibrasyon && simdi - sonYazdir > 200) { sonYazdir = simdi; Serial.print(F("pedal ")); Serial.print(pv, 3); Serial.println(F(" V")); }
  else if (!kalibrasyon && cikis > 0.5 && simdi - sonYazdir > 500) { sonYazdir = simdi; durumYaz(pv); }
}
