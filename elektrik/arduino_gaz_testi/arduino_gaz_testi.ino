/*
  Vaccino — 1 kW BLDC motor gaz testi (Arduino Uno)
  Profil: %25 × 5 s → %75 × 5 s → %100 × 2 s → kendiliğinden durur.

  BAĞLANTI
    Uno D9  ── 1 kΩ ──┬── sürücü GAZ SİNYAL pini
                      │
                    10 µF (+ ucu sinyal tarafına)
                      │
    Uno GND ──────────┴── sürücü GAZ GND pini   (ortak toprak şart)
    Sürücünün gaz +5V kablosu BOŞTA (Uno USB'den beslenir).
    D2 ── START butonu ── GND   (dahili pull-up)
    D3 ── STOP  butonu ── GND   (dahili pull-up; basınca anında boşa alır)

  KALİBRASYON: Mevcut gaz kolunun sinyalini multimetreyle ölçüp aşağıya yazın.
  GÜVENLİK: Tekerler havada, akü (+) hattında elle açılan şalter. Kodun durdurması tek güvenlik değildir.
*/

const float V_BOS = 0.90;   // [VARSAYIM] gaz bırakıkken sinyal gerilimi (V) — ölçüp düzeltin
const float V_TAM = 4.20;   // [VARSAYIM] tam gazda sinyal gerilimi (V) — ölçüp düzeltin
const float V_REF = 5.00;   // Uno'nun 5 V hattı (USB'de 4,7–5,0 V olabilir; ölçüp yazın)

const uint8_t PIN_GAZ = 9, PIN_START = 2, PIN_STOP = 3;
const unsigned long RAMPA_MS = 400;   // basamaklar arası yumuşak geçiş (akım sıçramasını önler)

struct Adim { uint8_t yuzde; unsigned long sure_ms; };
const Adim PROFIL[] = { {25, 5000}, {75, 5000}, {100, 2000} };
const uint8_t N = sizeof(PROFIL) / sizeof(PROFIL[0]);

float suanki = 0;   // anlık gaz yüzdesi

// Timer1 (D9/D10) PWM frekansını ~31,4 kHz'e çıkar: RC filtre sonrası dalgalanma birkaç mV'a iner
void pwmHizli() { TCCR1B = (TCCR1B & 0b11111000) | 0x01; }

uint16_t yuzdeyiPwm(float y) {
  y = constrain(y, 0, 100);
  float v = V_BOS + (V_TAM - V_BOS) * y / 100.0;
  return (uint16_t) constrain(v / V_REF * 255.0 + 0.5, 0, 255);
}
void gazYaz(float y) { suanki = y; analogWrite(PIN_GAZ, yuzdeyiPwm(y)); }

void bosa() {
  gazYaz(0);
  Serial.println(F("GAZ BOŞTA"));
}

bool stopBasildi() { return digitalRead(PIN_STOP) == LOW; }

// hedefe RAMPA_MS içinde doğrusal geçiş, ardından sure_ms boyunca tut; STOP'ta false döner
bool adimCalistir(uint8_t hedef, unsigned long sure_ms) {
  float bas = suanki; unsigned long t0 = millis();
  while (millis() - t0 < RAMPA_MS) {
    if (stopBasildi()) return false;
    gazYaz(bas + (hedef - bas) * (float)(millis() - t0) / RAMPA_MS);
  }
  gazYaz(hedef);
  Serial.print(F("% ")); Serial.print(hedef); Serial.print(F("  (")); Serial.print(sure_ms / 1000.0, 1); Serial.println(F(" s)"));
  t0 = millis();
  while (millis() - t0 < sure_ms) if (stopBasildi()) return false;
  return true;
}

void setup() {
  pinMode(PIN_GAZ, OUTPUT); pwmHizli(); gazYaz(0);        // açılışta gaz kesinlikle boşta
  pinMode(PIN_START, INPUT_PULLUP); pinMode(PIN_STOP, INPUT_PULLUP);
  Serial.begin(115200);
  Serial.println(F("Vaccino gaz testi. Profil: %25x5s, %75x5s, %100x2s, sonra dur."));
  Serial.println(F("Tekerler havada mı, akü şalteri elinizde mi? START (D2) ile başlat, STOP (D3) acil boşa."));
}

void loop() {
  if (digitalRead(PIN_START) != LOW) return;
  delay(30); if (digitalRead(PIN_START) != LOW) return;   // buton zıplaması
  Serial.println(F("Başlıyor..."));
  bool tamam = true;
  for (uint8_t i = 0; i < N && tamam; i++) tamam = adimCalistir(PROFIL[i].yuzde, PROFIL[i].sure_ms);
  // bitişte de rampa ile boşa (STOP'ta anında)
  if (tamam) { float b = suanki; unsigned long t0 = millis();
    while (millis() - t0 < RAMPA_MS) gazYaz(b * (1.0 - (float)(millis() - t0) / RAMPA_MS)); }
  bosa();
  Serial.println(tamam ? F("Profil bitti, motor durdu.") : F("STOP basıldı, motor boşta."));
  while (digitalRead(PIN_START) == LOW) {}                // yeniden başlatmak için butonu bırakıp tekrar bas
  delay(500);
}
