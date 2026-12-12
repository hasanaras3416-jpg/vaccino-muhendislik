# ESP32 + MCP4725 gaz kontrolü: bağlantılar

Kod: `esp32_gaz_mcp4725.ino`. Kart: ESP32 DevKit (ESP32-WROOM-32), Arduino IDE ile "ESP32 Dev Module". Kütüphane gerekmez (yalnızca `Wire`).
Analog gaz girişli BLDC sürücü içindir (tezgâh testi). SEM-G4 gazı UART ile alır, ona bağlanmaz.
Uno sürümü: `../arduino_gaz_mcp4725/` (aynı mantık, aynı komutlar).

## Uno'dan farkı: ESP32 3,3 V'tur
1. **I2C seviye dönüştürücü şart.** MCP4725 tam gaz gerilimine (≈4,2 V) çıkabilmek için **5 V** ile beslenir ve kartındaki pull-up'lar SDA/SCL'yi 5 V'a çeker. ESP32 pinleri 5 V'a dayanıklı değildir. Ayrıca 5 V'taki MCP4725, 3,3 V'u güvenilir biçimde "1" olarak okumaz. Bu yüzden araya 4 kanallı BSS138 seviye dönüştürücü kartı koyun.
2. **Pedal için gerilim bölücü şart.** Pedal sinyali 5 V'a kadar çıkabilir, ESP32 ADC'si en fazla ≈3,1 V okur. Bölücü 10 kΩ + 15 kΩ: 5 V → 3,0 V. Alttaki 15 kΩ aynı zamanda kablo kopunca girişi 0 V'a çeker.
3. **Gaz kelepçesi (MOSFET).** Uno'daki "DAC'ı pinden besle" yöntemi burada olmaz, çünkü ESP32 pini 5 V veremez. Onun yerine bir N-MOSFET gaz hattını GND'ye çeker. Kapısı 10 kΩ ile 3,3 V'a bağlıdır. ESP32 resetlenirken ya da açılırken (seri monitörü açmak da resetler) pinler boşta kalır, kapı yüksek olur ve hat **kendiliğinden 0 V'ta tutulur**. Kod kelepçeyi yalnızca kilit açıkken kaldırır.

## Malzeme
- ESP32 DevKit + USB kablo
- MCP4725 DAC kartı (adres 0x60–0x67 arası otomatik bulunur)
- BSS138 4 kanallı I2C seviye dönüştürücü kartı (LV/HV)
- N-MOSFET: AO3400 ya da BS170 (mantık seviyeli olsun; 2N7000 3,3 V'ta sınırda çalışır)
- Hall gaz pedalı (3 kablo, 5 V) ve STOP butonu (normalde açık)
- Dirençler: 1 kΩ (DAC çıkışına seri), 10 kΩ × 3 (gaz hattı → GND, MOSFET kapısı → 3,3 V, bölücü üstü), 15 kΩ (bölücü altı)

## Bağlantı tablosu
| Nereden | Nereye | Not |
|---|---|---|
| ESP32 **5V/VIN** | MCP4725 **VCC**, seviye dönüştürücü **HV**, pedal **+5 V** | USB'den gelen 5 V |
| ESP32 **3V3** | seviye dönüştürücü **LV**, MOSFET kapısı pull-up (10 kΩ) | |
| ESP32 **GND** | MCP4725 GND, dönüştürücü GND, pedal GND, MOSFET source, sürücü gaz GND | **Ortak toprak şart** |
| ESP32 **GPIO21** | dönüştürücü **LV1** → **HV1** → MCP4725 **SDA** | |
| ESP32 **GPIO22** | dönüştürücü **LV2** → **HV2** → MCP4725 **SCL** | |
| MCP4725 **OUT** | **1 kΩ** → sürücü **GAZ SİNYAL** | |
| Sürücü GAZ SİNYAL | **10 kΩ** → GND, ve MOSFET **drain** | Kelepçe ve tutma direnci |
| ESP32 **GPIO27** | MOSFET **gate** (+ 10 kΩ → 3V3) | HIGH = gaz hattı GND'de |
| Pedal **sinyal** | **10 kΩ** → ESP32 **GPIO34** → **15 kΩ** → GND | GPIO34 yalnız giriş, ADC1 |
| STOP butonu | ESP32 **GPIO32** ↔ **GND** | Dahili pull-up |
| Sürücü **GAZ +5 V** | **BOŞTA** (izole edin) | |

```
  ESP32 DevKit                      Seviye dönüştürücü              MCP4725 (5 V)
  3V3 ---------------------------- LV           HV ------------- 5V ---- VCC
  GPIO21 ------------------------- LV1         HV1 ---------------------- SDA
  GPIO22 ------------------------- LV2         HV2 ---------------------- SCL
  GND ---------------------------- GND         GND ---------------------- GND
                                                                          OUT
                                                                           |
                                                                        [1 kΩ]
                                                                           |
  Sürücü GAZ SİNYAL  ------------------------------------------------------+----[10 kΩ]---- GND
                                                                           |
                                                                      drain (AO3400)
  GPIO27 -----+------------------------------------------------------- gate
              |                                                       source --- GND
           [10 kΩ]
              |
             3V3

  Pedal +5V ---- 5V/VIN        Pedal GND ---- GND
  Pedal sinyal --[10 kΩ]--+-- GPIO34
                          |
                       [15 kΩ]
                          |
                         GND
  STOP butonu: GPIO32 ---- buton ---- GND
  Sürücü GAZ GND ---- ESP32 GND (ortak toprak)      Sürücü GAZ +5V ---- BOŞTA
```

## Önemli not: seri direnç gazı ≈%9 düşürür
MCP4725 çıkışındaki 1 kΩ seri direnç ile gaz hattındaki 10 kΩ tutma direnci bir gerilim bölücü oluşturur: sürücüye giden gerilim DAC çıkışının 10/11'i, yani **≈%9 daha düşük** olur (sürücünün kendi giriş direnci de eklenir). Bu yüzden `V_BOS`/`V_TAM` kalibrasyonunu **DAC çıkışında değil, sürücünün gaz sinyal pininde** (her şey bağlıyken) multimetreyle yapın; ölçtüğünüz gerçek gerilimlere göre değerleri düzeltin.

## İlk çalıştırma
1. **Sürücüyü bağlamadan** yükleyin. Seri monitörü 115200 baud ve "Yeni satır" ile açın: `MCP4725 @0x60` benzeri bir satır görmelisiniz. İlk açılışta EEPROM'a rölanti bir kez yazılır.
2. `k` yazın; pedalı bırakıp ve sonuna kadar basıp okunan pedal gerilimini (bölücüden önceki gerçek değer) `P_BOS` ve `P_TAM`'a yazın. Multimetreyle pedal sinyalini ölçüp karşılaştırın; ESP32 ADC'si ±%2–3 sapabilir.
3. Sürücünün kendi gaz kolunun rölanti ve tam gaz gerilimini ölçüp `V_BOS` ve `V_TAM`'a yazın. MCP4725 VCC'sini ölçüp `V_REF`'e yazın.
4. Sürücünün gaz sinyal pini boştayken ≈5 V okuyorsa sürücünün içinde pull-up vardır; 10 kΩ'luk tutma direncini çıkarın ve haber verin.
5. Multimetre gaz hattında takılıyken ESP32'nin EN (reset) butonuna basın: hat 0 V'a düşmeli (kelepçe testi).
6. Tekerler havada, akü şalteri elinizdeyken sürücüyü bağlayın. Pedal 1 s rölantide durunca "HAZIR" yazar.

## Seri komutlar
`p` pedal modu · `s 40` gaz %40 · `t` test profili (%25×5 s, %75×5 s, %100×2 s) · `0` gaz sıfır · `x` anında sıfır **ve kilit** · `k` pedal kalibrasyonu · `?` durum

**Kilit kuralı (12 Ara düzeltmesi):** Kilit yalnız tek bir koşulla açılır: STOP bırakılmış ve pedal modunda pedal rölantide (sağlam), seri modda hedef %0, **1 s kesintisiz**. `x` her modda (test ve pedal dahil) gazı keser, kilitler ve seri moda geçer; test profili kaldığı yerden devam etmez. `s N` ve `t` kilidi açamaz: başka moddan geçişte önce kilitlenir, "HAZIR" yazınca komutu tekrarlayın. `t` yalnız seri modda kilit açıkken başlar.

## Durum
- (12 Ara) Güvenlik düzeltmeleri: `x` kalıcı kilit + seri mod, `s`/`t` kilidi açamaz, kilit açma koşulu tek yerde (önceden seri modda 1 s koşulu hiç sağlanamıyordu: bekleme sayacı her döngüde sıfırlanıyordu, kilidi yalnız `s`/`t` zorla açıyordu).
- (12 Ara) [Ölçüm] arduino-cli 1.6.0 + esp32:esp32 4.0.0, kart `esp32:esp32:esp32`, `--warnings all`: derlendi, uyarı yok (program 328 309 B / %25, RAM 24 760 B / %7). 2.x çekirdek yolu (WDT) bu derlemede denenmedi.
- **Donanımda denenmedi.** İlk denemede sürücü bağlanmadan önce DAC çıkışını multimetreyle izleyin: `x`, STOP ve reset sonrasında 0 V, kilit 1 s koşuldan önce açılmamalı.
- Asıl güvenlik akü (+) hattındaki şalter ve tekerlerin havada olmasıdır.
- Wi-Fi ve Bluetooth bilerek kapalı: kablosuz gaz, kopma anında güvenli duruma geçmeyi garanti edemez. İstenirse yalnızca izleme (telemetri) için eklenebilir.
