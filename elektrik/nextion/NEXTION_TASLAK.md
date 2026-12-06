# 7" Nextion gösterge: arayüz taslağı (v0)

**Ekran:** 1 adet 7" Nextion. Referans NX8048P070, 800×480, UART, 5 V. Model ve dış ölçü tedarikte teyit edilecek.

**Konum:** `src/gosterge_paneli.py`.
- Ekran merkezi araç koordinatında x 1150, y 593. Yüzey sürücünün gözüne dik, eğim yaklaşık 8°.
- Görüş kontrolü: aktif alanın %100'ü simidin üst açıklığından görünüyor (jant iç Ø284, göbek kolu ve çabuk sökme göbeği hesaba katıldı).
- Panel Ø20×1,5 bir kirişte duruyor. Kiriş, ön halka dikmelerine cıvatalı kelepçeyle bağlı; şaseye kaynak yok.

**Veri yolu:** Ekranı araç kartı (STM32F103 #1, gaz) ikinci UART'tan sürer: 115200 bit/s, Nextion komut seti `t0.txt=`, `n0.val=`, `j0.val=` + `0xFF 0xFF 0xFF`.
- Kaynak 1: SEM-G4 `TLM_FAST` (50 Hz) ve `TLM_SLOW` (5 Hz) çerçeveleri.
- Kaynak 2: BMS (hücre min/maks, sıcaklık).
- Kaynak 3: fren kartı (basınç), direksiyon kartı (kavrama), ana bilgisayar (`VC_STATUS`/`HOST_MODE`).
- Ekran 10 Hz'de güncellenir, yalnız değişen alanlar gönderilir (UART yükü < %20).

| Sayfa | İçerik | Veri kaynağı |
|---|---|---|
| 1 SÜRÜŞ | Hız (büyük), hedef ortalama ve fark, tur ve tur süresi, Wh/km, batarya %, anlık güç | rpm → hız (teker R250, oran), TLM_FAST Vbus·I, BMS SoC, tur sayacı (araç kartı) |
| 2 ENERJİ | Harcanan / kalan Wh, ortalama Wh/km, paket V/A, hücre min/maks, sıcaklık, mAh | TLM_SLOW enerji (mWh) ve şarj (mAh), BMS |
| 3 SİSTEM | SEM-G4 durumu, Iq/ref, rpm, MOSFET ve motor sıcaklığı, UART sağlığı, fren basıncı, fren motoru, direksiyon kavraması, 12 V, acil durdurma zinciri, hata kodu | TLM_FAST/SLOW, fren ve direksiyon kartları |
| 4 OTONOM | Otonom durum (Bölüm IV), Jetson/LiDAR/kamera yayın hızları, organizatör kutusu, uzaktan acil stop | VC_STATUS, HOST_CMD frekansı |
| Uyarı şeridi | Sarı: sınırlama (sıcaklık, düşük gerilim). Kırmızı: acil durdurma veya hata (sayfadan bağımsız, en üstte) | Hata ve uyarı bayrakları |

**Sayfa değiştirme:** Sol paneldeki SAYFA butonu (Ø22) ile, dokunmatiğe gerek yok; sürüşte eldivenle dokunmak güvenli değil.

**Tasarım kuralları (Nextion kısıtı):**
- Tek font ailesi, bitmap olarak 3 boyut: 150 / 38 / 13 px.
- Düz renk alanları, gradyan yok.
- Renk dili: altın = vurgu, yeşil = normal, sarı = sınırlama, kırmızı = durdurma.
- Sürüş sayfasında en fazla 6 bilgi; hız her zaman en büyük öğe.

**Dosyalar:**
- `arayuz.html`: tarayıcı taslağı, örnek veri. `?s=0..3` sayfa, `&u=1|2` uyarı.
- `nextion_*.png`: 800×480 ekran görüntüleri (2× çözünürlük). Nextion Editor'da arka plan ve bileşen yerleşimi için referans.
