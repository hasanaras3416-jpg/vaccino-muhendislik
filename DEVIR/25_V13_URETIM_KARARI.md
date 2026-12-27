# 25 — V13 üretim kararı ve son denetim (27 Ara 2026)
## GECE EKİ: Rev D (geçerli olan budur; aşağıdaki Rev C sayılarının yerine geçer)
**Hata:** `v13_pivot_yuk.py` yükleri `susp_kinematik.json` ile (iz 1010, porya z 505) hesaplıyordu; doğrusu `susp_kinematik_v5.json` (iz 1080, z 540). Pivot kuvvetleri ~%17–20 eksikti. Ayrıca N1–N3 modelleri kesit uçlarını sabit tuttuğu için iyimserdi. `v13_alt_model.py` artık pivot düğümlerini de kirişten gelen gerçek kuvvetlerle çözüyor (M6–M10).

| Düğüm [Hesap, 3 g + 0,8 g fren; kaynaktan ≥3 mm] | Rev C biçimi | Rev D |
|---|---|---|
| M8 ön üst (amortisör eninesi) | **277** | 87 |
| M6 arka üst (amortisör eninesi) | **192** | 100 |
| M9 ön alt LR + dikme x550 | **155** | 81 |
| M7 arka alt LF + dikme x2410 | **141** | 92 |
| M10 kabin X ortası | 65 | 65 |
| M1 ana halka ayağı (3 g) | 104 | 104 |

M2–M5 yeni yükle yeniden çözülmedi (eskisi 7–68 MPa, sınırdan uzak). Ağ 4–5 mm (M7/M9'da kulak ucu sade çokgen). Çubuk modelde arka yan kiriş 125 MPa görünür; model yan plakaları saymaz, katı modelde aynı yer ≤100.
**Kök neden:** enine, rayın 2 mm duvarına basıyordu. Çözüm: 6 mm sürekli iç plaka + dikme takviyeleri (+0,6 kg). Rev D: 65 profil, 149 plaka; iç içe 0, hareket taraması 42 poz 0 çakışma, donanımla yeni çakışma yok.
**Porya Rev H CAD'de (kaptan: "yeni porya bana çok daha mantıklı geldi, sağlamlıkta kusur yoksa yapılabilir").** `src/porya_revh.py`; yük `araclar/porya_yuk_revh.py`, FEA `porya_fea.py`, tarama `porya_montaj_mesh.py` + `porya_tarama.py`, pafta `porya_cizim.py`; çıktı `out/v13/porya/`.

| Parça | En yüksek MPa (akma 503) | Durum | SF |
|---|---|---|---|
| Arka gövde | 118 | 3 g + 1,2 g yanal | 4,3 |
| Ön gövde | 88 | aynı | 5,7 |
| Alt çatal | 117 | arka, aynı | 4,3 |
| Üst çatal | 66 | arka, 1,2 g viraj | 7,7 |

- M8 grubu: ayrılma payı ≥7,5, kayma payı ≥2,9 (önyük 15 kN, sürtünme 0,15 [VARSAYIM]). Çatal ucu esnemesi en çok 0,46 mm.
- DFM 3 eksen: dört parçada 0 hata (eski PO-F 23, PO-R 3). Tarama ±40 mm × tam direksiyon: 0 çakışma. En dar: arka alt salıncak–disk ±25'te 1,8, ±40'ta 0,4; ön alt salıncak–çatal ±25'te 1,15, ±40'ta 0,1 mm.
- **Kütle:** gövde + çatallar 1,38 (ön) / 1,54 (arka) kg; eskisi 0,80 / 0,81. Araçta **+2,6 kg**, cıvatalar ~0,5 kg [VARSAYIM]. SF ≥4 olduğu için cep açıp hafifletme yeri var; yapılmadı.
- Eski poryada rulman eksende 1,5 mm boştaydı (omuz 1 + segman 0,5); Rev H'de 0.
- Arka salıncak uçları öndeki düzene geçti (GE 10 E salıncakta, kingpin yönünde). Bütün araç modeline işlenmedi.
- **Salıncaklar doğru iz (rotil +35 mm) ile yeniden çözüldü** (`araclar/salincak_fea_v13.py`, 3 g + 0,8 g fren, E355 355 MPa): alt arka tepe 235 MPa (SF 1,5; amortisör kulağı iç köşesi, 3 mm ötede 151 → 2,3), alt ön tepe 219 (3 mm ötede 136; boru 173 → 2,05), Ø15 boyun 153 → 2,3; üstler ≤36. Kulak köşesinde SF hedefi 2 tepe değerle sağlanmıyor; a4 dikiş şart.

**3B baskı** (kaptan: "baskı tamamen gösterim için, şasenin tam hali lazım, çok fazla parça var"): 10 dosyalık gösterim seti, `araclar/v13_gosterim_baski.py`; eski poz poz set kaldırıldı.
**Aynı hatayı taşıyabilecek yerler:** `aks_mili*.py`, `susp_yukler.py` (`porya_yukler.py` yerine `araclar/porya_yuk_revh.py`) hâlâ eski json'u okuyor; alt takım turunda denetlenecek.

---
# Rev C kaydı (akşam)
**Kaptan:** "son halinde miyiz, üretime hazır mıyız … testler tamamsa bütün zip dosyalarını at … cnc parçaları cnc için olmalı, kaynak kolaylığı, gerekirse oluklu yapı … 3D yazıcı."

## Karar
- **Alt şase kesilebilir** (kremayer bloğu C-T01 (Rev D: D-T01) hariç; kemer parçaları kaynatılmaz).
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
