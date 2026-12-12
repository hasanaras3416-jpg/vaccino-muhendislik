# Vaccino v11 — STEP paketi (12 Aralık 2026)

**Tek zip:** `Vaccino_v11_STEP.zip` (88,5 MB; açılmış 390 MB, 10 dosya). Bütün dosyalar **aynı koordinat sisteminde** (X geri, Y yukarı, zemin y = −164, Z sola; mm). Hepsini aynı montaja ekleyin; tam v11 aracı oluşur. Tek parça birleşik STEP bu turda üretilmedi (v10'daki `step_birlestir.py` ile yapılabilir).

**v10'dan farkı**
- Ön köşe v11: porya çatalı + GE 10 E küresel yatak salıncak ucunda, M10 cıvata kingpin yönünde (`DEVIR/14`, `src/on_kose_v11.py`).
- **Salıncak düzeltmesi:** v8–v10 STEP'lerinde ön alt salıncakların yalnız çatalı vardı, borular boolean hatasıyla düşmüştü; arka çatallar salıncağa bağlı değildi. v11'de dört salıncak da tek katı, borulu (ön alt 141 cm³, ön üst 98, arka alt 152, arka üst 101). **v10 STEP'ini salıncak için kullanmayın.**

| Dosya | İçerik |
|---|---|
| `Vaccino_v11_01a_sase_saclar.step` | Şase v4 (6061 Ø30×2), taban/bölme sacları, çeki kancası, akü tepsisi |
| `Vaccino_v11_01b_suspansiyon_direksiyon_teker.step` | Salıncaklar (borulu, 12 Ara düzeltmesi), ön köşe v11 (porya çatalı, GE 10 E rotil, M10 cıvata, ara burçlar), rotlar, coilover, porya, rulman, göbek, jant, lastik, disk, kremayer, direksiyon |
| `Vaccino_v11_01c_tahrik_fren_enerji.step` | Motor–diferansiyel, aks milleri, fren hidroliği, akü, BMS/kontaktör, joulemetre, SEM-G4, ADC bilgisayarı, kablo demeti, montaj braketleri |
| `Vaccino_v11_01d_ic_donanim.step` | PFD koltuk, 5 noktalı kemer, gösterge paneli, pedallar |
| `Vaccino_v11_01g_surucu_modeli.step` | Ekibin sürücü modeli (174 cm, mesh) — yalnız referans |
| `Vaccino_v11_01e_baglantilar_sensorler.step` | Kabuk bağlantı ayakları/pedleri, Dzus, menteşe, kilit, bagaj paneli mandalları, ayna kameraları, sensör tacı, LiDAR, kamera |
| `Vaccino_v11_01f_diger.step` | Cıvatalar (salıncak, amortisör, toe, jant), kilit somunları, jant 5 kollu merkezleri, toe kolları/kulakları, gaz pedalı + potansiyometre, park freni mandalı, panel butonları |
| `Vaccino_v11_02a_kabuk_panelleri.step` | Karbon kabuk kalıp parçaları (2,5 mm derzli), iç çamurluklar dahil değil |
| `Vaccino_v11_02b_camlar.step` | Ön cam (A direkleriyle sınırlı), kapı ve yan camlar, bagaj paneli (arka cam, 4 × Ø9 mandal deliği) |
| `Vaccino_v11_02c_trim_lamba_aksesuar.step` | Izgara, farlar + ön sinyaller, ışık bandı, amber pençeler, maske, yazı, tampon, plaka, acil durdurma, valans, difüzör, silecek, kapı kolları, iç çamurluklar, teker kanatçıkları |


**Ölçüler [Ölçüm, mesh_kural_v11]:** 3239,6 × 1222 × 1210 mm · iz 1080 · dingil 2000 · yerden 114 mm.

## Kontroller (12 Ara zinciri, `araclar/v11_zincir.sh`)
| Kontrol | Sonuç |
|---|---|
| Boşta parça | 0 (555 parça, tek bileşen) [Ölçüm, mesh] |
| Çakışma | 79 mesh çifti → B-rep doğrulamasında 2 gerçek: omuz kemeri ↔ D8 borusu 192 mm³ (×2, kemerin boruya sarılması; v10'dan beri bilinen, bilinçli) [Ölçüm, CAD] |
| Şartname | 45 a–g, 26b, 46b/d/j, 48b, 50g ✓; **46h (bagaj) ✗**, kaptan kararı bekliyor (`DEVIR/14` A1) |
| Mafsal açıları | `out/mafsal_aci_v11.json`: ön rotil 5,8 / 6,8° (sınır 12°) ✓ |

## Bilinmesi gerekenler
- Büyük kabuk ve cam parçaları **dış yüzey + kenar şeridi** olarak yazıldı (3 mm et STEP'te yok, `DEVIR/07` madde 12).
- Kabuğa değen bağlantı/trim parçaları kabuğun ofsetsiz yaklaşık hacmine göre kırpıldı (≤~1,3 mm fark).
- Temsili (ürün seçilmemiş) parçalar [VARSAYIM]: fren bileşenleri, elektronik kutuları, motor bağlantı deliği, kremayer, rot başları, menteşe/kilit/Dzus. Ürün adayları: `DEVIR/14` §D. Üretim durumu: `DEVIR/13_URETIM_HAZIRLIK_v11.md`.
- Ön salıncak boru kesiti kaptan kararı B3'e bağlı (FEA SF 1,4–1,6 < 2); rot başı ara burcu B1'e bağlı.

## Paftalar
`rapor/plan/cizim/VCN-v11-000_genel.pdf` (genel görünüş), `VCN-v11-210` / `-220` (ön alt / üst salıncak, ön yayın).
