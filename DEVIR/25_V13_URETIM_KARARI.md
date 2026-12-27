# 25 — V13 Rev C üretim kararı ve son denetim (27 Ara 2026, akşam)
**Kaptan:** "son halinde miyiz, üretime hazır mıyız … testler tamamsa bütün zip dosyalarını at … cnc parçaları cnc için olmalı, kaynak kolaylığı, gerekirse oluklu yapı … 3D yazıcı."

## Karar
- **Alt şase kesilebilir** (kremayer bloğu C-T01 hariç; kemer parçaları kaynatılmaz).
- **Üst şase borusu alınır**, kesim alt şase kaynaklanıp ölçülünce.
- **CNC parçaları işletilmez**: ön/arka porya CNC'ye uygun değil, FL-F revizyon ister. Alt takım turunun ilk işi.
- "Her şey tamam" **denmedi**; şase kesimi için tamam, araç için değil.

## Bu turda bulunan ve düzeltilenler
| Bulgu | Düzeltme |
|---|---|
| Ana halka ayağı 3 g'de katı FEA 217 MPa (sınır 105 [VARSAYIM]); çubuk model 77 gösteriyordu | 5 mm ayak plakası (8 adet) → 105 MPa. Sınırda, pay yok |
| Kaynak yardımcı biçimi yoktu | Kanat uçlarında 6,3×3 yuva, pivot mastarı, markalama tablosu |
| Çeki kancası, kemer alt kulakları V13'te yoktu | Eklendi |
| P7 kayar kovan (Rev C, 19 Ara) iki ayrı katıydı | Rev D: kör delik 80 + 10 mm dip + Ø3 hava deliği |
| 46d denetimi yalnız boru köşe noktalarına bakıyordu ("73,4 mm") | Yüzey örnekleme; `araclar/v13_kapi_sablon.py` |

## Dayanım [Hesap, lineer; kaynaktan ≥3 mm]
| Düğüm | Yük | En büyük MPa |
|---|---|---|
| Ana halka ayağı (M1) | 3 g | **105** |
| Arka yan kiriş (çubuk) | 3 g | 107 |
| Arka üst pivot + amortisör (N2) | 3 g + 0,8 g fren | 91 |
| Arka alt pivot (N1) | 3 g + 0,8 g fren | **≤97**: yuvası daha zayıf olan ilk sürümün sonucu; yuvasız Rev B 86. Son biçimde ağ örücü çöktü, ayrıca çözülemedi |
| Ön üst pivot + amortisör (N3) | 3 g + 0,8 g fren | 76 |
| Çatı düğümü (M4) | 700 N, 6 yön | 68 |
| A direği ayağı (M3) / arka ayak (M5) / ön çapraz ayağı (M2) | 3 g | 43 / 31 / 7 |

105 MPa, TIG kaynaklı 6061-T6 için alınan sınırdır [VARSAYIM]; ana malzeme 240. 3 g nadir çukur yüküdür. Burulma 850 N·m/°.
**Yorulma kaba tahmini** (IIW FAT 36, ±0,5 g → Δσ ≈36 MPa → ~2 milyon çevrim): 500 km ≈ 0,14 milyon çevrim, ömrün ~%7'si. ±1 g sürekli olursa ~0,25 milyon çevrim. Ölçüm değildir; ilk 50 km'den sonra ana halka ayağı, arka yan kiriş ve pivot dikişleri penetrantla bakılmalı.

## Denetimler
Şase içi iç içe girme 0 · 204 uç, en büyük boşluk 0,77 mm · kabuk kesişmesi 0 (en dar 12,7 mm) · hareket taraması 42 poz, çakışma 0 · mastar–şase çakışması 0 · STEP geri okuma tamam.
Şartname: `export/v13_RevC/SARTNAME_UYGUNLUK.md`. Donanım çakışmaları: `out/v13/donanim_cakisma.json`.

## Alt takım turuna kalanlar (şase kesimini durdurmaz)
Önceki turlarda yalnız hareketli parçalar denetlenmişti; tüm donanım ilk kez bu turda bakıldı. Taban üst yüzü y 15 → 25 olduğu için:
1. MC2 braketi, pedal tabanı, valf ve kablo braketleri +10 mm; akü tepsisi +15 mm; koltuk ~+10 mm.
2. Taban sacı profillerin altına (kaynaktan sonra perçin). Bölme sacı arka yüze, çentikli. y −24'teki fren hattı enineden geçiyor, yeniden yol.
3. P3 motor askısı y 231'de kesilecek (216 mm³ giriyor). Pivot cıvataları M10×80/85.
4. Poryalar CNC'ye göre yeniden (malzeme kararıyla). FL-F kama kanalı ucu.
5. Kabuk kapı kesim çizgisi 46d için genişletilecek (kalıptan önce).
6. Ölçüm/ürün: motor–diferansiyel PCD, Kaz gövde çapı, DNM göz genişliği, SIKAC 13°, koltuk, MC2 aktüatörü + organizatör cevabı.
7. Robotaksi 2027 şartnamesi ve "150–225 cm" ifadesi için organizatör sorusu.
