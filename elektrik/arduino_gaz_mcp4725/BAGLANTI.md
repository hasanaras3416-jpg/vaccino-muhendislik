# Arduino Uno + MCP4725 gaz kontrolü: bağlantılar

Kod: `arduino_gaz_mcp4725.ino`. Analog gaz girişli BLDC sürücü içindir (tezgâh testi). SEM-G4 gazı UART ile alır, ona bağlanmaz.
Kütüphane gerekmez (yalnızca `Wire`). Uno için derlendi: 11,4 KB flash, 537 B RAM [Ölçüm: avr-gcc derlemesi].

## Malzeme
- Arduino Uno + USB kablo
- MCP4725 DAC kartı (adres 0x60–0x67 arası otomatik bulunur)
- Hall gaz pedalı / kolu (3 kablo: +5 V, GND, sinyal)
- STOP butonu (normalde açık, mantar tip olursa iyi)
- Dirençler: 1 kΩ (gaz hattına seri), 10 kΩ (gaz hattı → GND), 100 kΩ (pedal sinyali → GND)
- Tercihen 100 nF kondansatör (DAC çıkışı → GND, gürültü için)

## Bağlantı tablosu
| Nereden | Nereye | Not |
|---|---|---|
| Uno **D7** | MCP4725 **VCC** | DAC beslemesi pinden: Uno resetlenince DAC söner (güvenlik katmanı 1) |
| Uno **GND** | MCP4725 **GND** | |
| Uno **A4** | MCP4725 **SDA** | |
| Uno **A5** | MCP4725 **SCL** | |
| MCP4725 **A0** (adres) | GND ya da boş | Kart üzerindeki varsayılan kalsın |
| MCP4725 **OUT** | **1 kΩ** → sürücü **GAZ SİNYAL** | |
| Sürücü GAZ SİNYAL | **10 kΩ** → GND | DAC sönükken hattı 0 V'ta tutar |
| Sürücü **GAZ GND** | Uno **GND** | **Ortak toprak şart** |
| Sürücü **GAZ +5 V** | **BOŞTA** (izole edin) | Uno'nun 5 V'u ile birleştirmeyin |
| Pedal **+5 V** (kırmızı) | Uno **5V** | |
| Pedal **GND** (siyah) | Uno **GND** | |
| Pedal **sinyal** (yeşil) | Uno **A0** + **100 kΩ** → GND | Kablo koparsa A0 0 V'a düşer, kod kilitler |
| STOP butonu | Uno **D3** ↔ **GND** | Dahili pull-up kullanılır |

```
                 +---------------- Arduino Uno ----------------+
  Pedal +5V ---- | 5V                                       D7 |---- VCC  MCP4725
  Pedal GND ---- | GND                                      A4 |---- SDA     |
  Pedal sinyal - | A0 --[100k]-- GND                        A5 |---- SCL     |
  STOP buton --- | D3 (buton diğer ucu GND)                GND |---- GND     |
                 +---------------------------------------------+            OUT
                                                                            |
                                                                         [1 kΩ]
                                                                            |
                                    Sürücü GAZ SİNYAL  ---------------------+---[10 kΩ]--- GND
                                    Sürücü GAZ GND     ---- Uno GND (ortak toprak)
                                    Sürücü GAZ +5V     ---- BOŞTA
```

## İlk çalıştırma
1. **Sürücüyü bağlamadan** yükleyin. Seri monitörü 115200 baud ve "Yeni satır" ile açın: `MCP4725 @0x60` benzeri bir satır görmelisiniz. İlk açılışta "EEPROM açılış değeri rölantiye yazılıyor... tamam" bir kez çıkar.
2. `k` yazın; pedalı bırakıp ve sonuna kadar basıp A0 gerilimini okuyun. Koddaki `P_BOS` ve `P_TAM` değerlerine yazın.
3. Sürücünün kendi gaz kolunu takıp multimetreyle sinyal kablosunun rölanti ve tam gaz gerilimini ölçün. Koddaki `V_BOS` ve `V_TAM` değerlerine yazın. D7'deki gerilimi ölçüp `V_REF`'e yazın.
4. Sürücünün gaz sinyal pinini boşta ölçün. Yaklaşık 0 V değil de 5 V civarı okuyorsanız sürücünün içinde pull-up vardır; 10 kΩ'luk direnci çıkarın ve haber verin.
5. Tekerler havada, akü şalteri elinizdeyken sürücüyü bağlayın. Pedal 1 s rölantide durunca "HAZIR" yazar.

## Seri komutlar
`p` pedal modu · `s 40` gaz %40 · `t` test profili (%25×5 s, %75×5 s, %100×2 s) · `0` gaz sıfır · `x` anında sıfır · `k` pedal kalibrasyonu · `?` durum

## Güvenlik notları
- Yazılımdaki önlemler yardımcıdır; asıl güvenlik akü (+) hattındaki şalter ve tekerlerin havada olmasıdır.
- MCP4725 açılırken EEPROM'undaki değerle başlar; fabrika ayarı yarım skaladır (≈2,5 V, yani yarım gaz). Kod ilk açılışta bunu rölantiye yazar. Başka bir projede kullanılmış bir kartı takarken bu yüzden önce sürücüsüz çalıştırın.
- Seri monitörü açmak Uno'yu resetler. D7 beslemesi sayesinde reset sırasında DAC söner ve gaz 0 V'a düşer.
- STOP kilitler. Çözmek için butonu bırakın ve pedalı 1 s rölantide tutun.
