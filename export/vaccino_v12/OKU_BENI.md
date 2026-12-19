# Vaccino V12 — STEP paketi (16 Aralık 2026)

**Tek zip:** `Vaccino_v12_STEP.zip` (85 MB; açılmış 395 MB, 10 dosya, 595 parça). Koordinat: X geri, Y yukarı (zemin −164), Z sola; mm. Kabuk dosyaları (02a–c) v11'den aynen kopyalandı (kabuk değişmedi). Toplu teknik resim: `cizim/VACCINO_V12_Cizim_Paketi.pdf` (21 sayfa).

**16 Ara — V12 (kaptan: "bitmiş V12", önerilen düzeltme uygulansın)**
- 7" disk tam iç kilitte Ø14 ön rota değiyordu (216 mm³). **Düzeltme:** Kaz kremayeri iç mafsalı TRi x 330 → **290** (y 86,81, z ±213,68 aynı; porya kolu 113,9 aynı). [Hesap] dış/iç 19,87° / 20,81°, R 5,88 m ✓ (madde 47), bump steer ≤0,227°, Ackermann %21,9 (önce %45), rot pim–göz 348,5 → **rot boyu 271,8** (VCN-v11-420 Rev C), kremayer kuvveti 96 N park / 118 N 0,5 g. Köşe taraması 110 poz 0 çakışma, disk–rot ≈3,4 mm. Porya ön Rev G (rot cebi).
- MC2 (motorlu ana silindir) 50 mm öne: x 3,6–250 (kremayer gövdesine yer). Pinyon ekseni kardan mafsalına yönlendi (tek kardan, ≈18°).
- Zincir: mesh 81 çift (v11: 80; yeni çift menteşe–kapı sağ 78 mm³, sol eşinin aynısı, mesh gürültüsü), B-rep gerçek çakışma yalnız bilinen 2 kemer omuz–B102 (192 mm³, koltuk kararına bağlı), boşta parça 0, şartname kuralları ✓, mafsal açıları ✓.

**16 Ara öğleden sonra — onaylı ürünler (kaptan; sipariş yok)**
- Coilover DNM RCP2S 190×51, yay ön 350 / arka 475 lb/in (**19 Ara: dört köşe 550 lb/in** — ürünle gelen yay; statik çökme ön 12,5 mm %24 / arka 15,8 mm %31, sürüş frekansı ön 2,13 / arka 2,04 Hz (monolitik; sandviç 2,17 / 2,11) — 19 Ara coilover A ile (alt kulak pivota, MR 0,297/0,341) [Hesap]). İç rot başı QA1 GMR4T. Fren diski 7" Ø177,8 × 4,76, PCD 76,2 (disk taşıyıcı Rev C). Fren hesabı [Hesap]: 0,8 g'de ayak 292 N, ilk kilit ön 0,881 g.

## v11 notları (geçerli)

**Tek zip:** `Vaccino_v11_STEP.zip` (89 MB; açılmış 394 MB, 10 dosya). Bütün dosyalar **aynı koordinat sisteminde** (X geri, Y yukarı, zemin y = −164, Z sola; mm). Hepsini aynı montaja ekleyin; tam v11 aracı oluşur. Tek parça birleşik STEP bu turda üretilmedi (v10'daki `step_birlestir.py` ile yapılabilir).

**14 Ara (kaptan onayı: önerilen dört ürün, `DEVIR/15` §1–2; sipariş verilmedi)**
- Kaliper: Wilwood PS-1 ×4 [Ürün: FL40] dört köşe 1,12" 120-8373/8374 (kaptan: dördü aynı çap; M8 dişli kulak, M10×1,25 giriş). Disk Ø160 × 4,8 mm (önce 3,5).
- Ana silindir: Wilwood 260-14957 7/8" tandem ×2 [Ürün: FL467]; MC1 pedal, MC2 motorlu (öne alındı, x 54–300). Gövde Ø, rezervuar, flanş dış hattı, port dişi [VARSAYIM].
- Porya kaliper kulağı **Rev D**: 2 × Ø8,4, aralık 63,5, disk merkezinden 49,1, yüzey disk orta düzleminden 21,1. Pedal oranı 4 → 5,5 : 1 (0,8 g, valfli: ön 47,5 / arka 27,3 bar, ayak ≈335 N).
- Arka devrede ayarlı oransal valf Wilwood 260-8419 (14 Ara akşam, kaptan: "Valfi ekle"); 175 psi başlangıç ayarı → ilk kilit ön 0,867 g [Hesap]. Gövde ölçüleri [VARSAYIM].
- Rot başı SKF SIKAC 10 M (karşı yön SILKAC 10 M) seçildi; katalog ölçüleri okunamadı, model [VARSAYIM]; **13° eğim teyidi açık**.

**13 Ara (kaptan kararı: Kaz kremayeri, `DEVIR/16`)**
- Porya direksiyon kolu 140 → 113,9 mm; TRo (373,81; 100; 551,75) (v5 koord.). Kremayer temsili modeli Kaz stroku ±40,3 mm. Dış teker 20,7° → R 5,66 m (madde 47 ✓), iç 22,6°.
- Ön köşe modelleri düz / sol 22,6° / sağ 20,7°. Kremayer uç mafsalı ≥16,7° sapma vermeli (ürün notu, `DEVIR/15` §3).

**12 Ara akşam (kaptan kararları A1–B3, `DEVIR/14` §F)**
- A1 46h: arka üst çapraz boru B066 (x 2680) iki mansonlu flanşla (4×M8) sökülebilir; 1 mm AL5754 bagaj kabı (taban + yan duvar) ve 4 ayak. Parçalar `sase_46h_*`, `bagaj_kabi_*` (01a).
- A2 kemer kulakları 6 mm + 3 mm takviye; bel kayışı yassı, delik y 42.
- B1 rot gözü TRo'da; 42CrMo4 konik ara burç, M10 cıvata, rot başı iç bileziği (ön rot ve arka toe kolu).
- B2 coilover göz cıvataları coilover eksenine dik (alt kulaklar ve üst braketler döndürüldü).
- B3 ön alt salıncak Ø25×3,5 boru (arka Ø25×2,5 aynı), kulak tabanı köşeleri R5.
- Difüzör kanatçıkları arka panele uzatıldı (sol iç kanatçık 3,2 mm boştaydı).

**v10'dan farkı**
- Ön köşe v11: porya çatalı + GE 10 E küresel yatak salıncak ucunda, M10 cıvata kingpin yönünde (`DEVIR/14`, `src/on_kose_v11.py`).
- **Salıncak düzeltmesi:** v8–v10 STEP'lerinde ön alt salıncakların yalnız çatalı vardı, borular boolean hatasıyla düşmüştü; arka çatallar salıncağa bağlı değildi. v11'de dört salıncak da tek katı, borulu (ön alt 141 cm³, ön üst 98, arka alt 152, arka üst 101). **v10 STEP'ini salıncak için kullanmayın.**

| Dosya | İçerik |
|---|---|
| `Vaccino_v12_01a_sase_saclar.step` | Şase v4 (6061 Ø30×2), taban/bölme sacları, çeki kancası, akü tepsisi |
| `Vaccino_v12_01b_suspansiyon_direksiyon_teker.step` | Salıncaklar (borulu, 12 Ara düzeltmesi), ön köşe v11 (porya çatalı, GE 10 E rotil, M10 cıvata, ara burçlar), rotlar, coilover, porya, rulman, göbek, jant, lastik, disk, kremayer, direksiyon |
| `Vaccino_v12_01c_tahrik_fren_enerji.step` | Motor–diferansiyel, aks milleri, fren hidroliği, akü, BMS/kontaktör, joulemetre, SEM-G4, ADC bilgisayarı, kablo demeti, montaj braketleri |
| `Vaccino_v12_01d_ic_donanim.step` | PFD koltuk, 5 noktalı kemer, gösterge paneli, pedallar |
| `Vaccino_v12_01g_surucu_modeli.step` | Ekibin sürücü modeli (174 cm, mesh) — yalnız referans |
| `Vaccino_v12_01e_baglantilar_sensorler.step` | Kabuk bağlantı ayakları/pedleri, Dzus, menteşe, kilit, bagaj paneli mandalları, ayna kameraları, sensör tacı, LiDAR, kamera |
| `Vaccino_v12_01f_diger.step` | Cıvatalar (salıncak, amortisör, toe, jant), kilit somunları, jant 5 kollu merkezleri, toe kolları/kulakları, gaz pedalı + potansiyometre, park freni mandalı, panel butonları |
| `Vaccino_v12_02a_kabuk_panelleri.step` | Karbon kabuk kalıp parçaları (2,5 mm derzli), iç çamurluklar dahil değil |
| `Vaccino_v12_02b_camlar.step` | Ön cam (A direkleriyle sınırlı), kapı ve yan camlar, bagaj paneli (arka cam, 4 × Ø9 mandal deliği) |
| `Vaccino_v12_02c_trim_lamba_aksesuar.step` | Izgara, farlar + ön sinyaller, ışık bandı, amber pençeler, maske, yazı, tampon, plaka, acil durdurma, valans, difüzör, silecek, kapı kolları, iç çamurluklar, teker kanatçıkları |


**Ölçüler [Ölçüm, mesh_kural_v11]:** 3239,6 × 1222 × 1210 mm · iz 1080 · dingil 2000 · yerden 114 mm.

## Kontroller (15 Ara zinciri 10: Kaz iç mafsalı gerçek konumda, TRi z ±213,7 / x 330, çatal + rot başı + adaptör; `araclar/v11_zincir.sh`)
| Kontrol | Sonuç |
|---|---|
| Boşta parça | 0 (595 parça, tek bileşen) [Ölçüm, mesh] |
| Çakışma | 81 mesh çifti → B-rep doğrulamasında 2 gerçek: omuz kemeri ↔ D8 borusu 192 mm³ (×2, bilinçli sarma, v10’dan beri). Difüzör kanatçığı ve menteşe–kabuk çiftleri mesh artığı (B-rep 0) [Ölçüm, CAD] |
| Şartname | 45 a–h, 26b, 46b/d/h/j, 48b, 50g ✓ (46h: B066 sökülünce 500×400×200 kutu ve yukarı çıkış yolu açık) [Ölçüm, mesh] |
| Mafsal açıları | ön rotil 5,7 / 6,7° ✓, rot başı dış (SIKAC) 8,08°, rot iç 14,13° (çatal pimi dikey; rot başına düşey ≈10°), coilover gözleri ≤1,4°, bump steer ±0,239° (kaptan kararıyla kabul ≤0,25) (`out/mafsal_aci_v11.json`) |
| Ön köşe taraması | 110 poz (yaylanma × direksiyon, Kaz stroku, PS-1 kaliperli, Kaz çatalı + adaptörlü rot) 0 çakışma (`out/kose_tarama_v11.json`) |
| Parça hacmi | salıncaklar tek katı, hacim kontrolü ✓ (`out/parca_hacim_v11.json`) |
| Bilinen | Kemer bacak kulağı ↔ koltuk modeli alt çerçevesi 5930 mm³ (mesh): koltuk ürünü/montajı belli olunca kulak konumu teyit edilecek |

## Bilinmesi gerekenler
- Büyük kabuk ve cam parçaları **dış yüzey + kenar şeridi** olarak yazıldı (3 mm et STEP'te yok, `DEVIR/07` madde 12).
- Kabuğa değen bağlantı/trim parçaları kabuğun ofsetsiz yaklaşık hacmine göre kırpıldı (≤~1,3 mm fark).
- Temsili (ürün seçilmemiş) parçalar [VARSAYIM]: MC2 aktüatörü ve mekik valf, fren hatları, elektronik kutuları, motor bağlantı deliği, kremayer, rot başları, menteşe/kilit/Dzus. Ürün adayları: `DEVIR/14` §D. Üretim durumu: `DEVIR/13_URETIM_HAZIRLIK_v11.md`.
- Kaliper ve ana silindir katalog ölçülerinden modellendi (katalogda olmayan ölçüler [VARSAYIM]); Kaz kremayeri ve çatalı ürün resimlerinden (ETG-0215/0234; gövde çapı ve çatal düzlükleri [VARSAYIM]); rot başları hâlâ temsili ölçülü. Ürünler: `DEVIR/15_URUN_ADAYLARI_v11.md`.

## Paftalar
`rapor/plan/cizim/VCN-v11-000_genel.pdf` (genel görünüş), `VCN-v11-210` / `-220` (ön alt / üst salıncak, **Rev B, imalat**), `VCN-v8-100` şase **Rev B** (3 sayfa, 46h), `VCN-v11-410` rot iç adaptörü, `VCN-v11-420` rot çubuğu. Dizin: `cizim/GUNCEL_CIZIMLER.md`.
