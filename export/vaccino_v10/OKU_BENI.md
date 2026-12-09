# Vaccino v10 — STEP paketi (9 Aralık 2026)

**Tek dosya:** `Vaccino_v10_TAM_STEP.zip` → `Vaccino_v10_TAM.step` (397 MB): aracın bütün parçaları (543 ürün, 10 alt montaj kökü) tek dosyada.
Aşağıdaki 10 dosyanın `araclar/step_birlestir.py` ile birleştirilmiş hâlidir (varlık numaraları kaydırıldı; OpenCASCADE okuyucusuyla
doğrulandı: okuma tamam, 4 307 521 varlık, 10 kök). Bilgisayarınız zorlanırsa aynı içeriği bölünmüş iki zip'ten açabilirsiniz.

`Vaccino_v10_STEP_1_mekanik.zip` (7 dosya, 51 MB) ve `Vaccino_v10_STEP_2_kabuk.zip` (3 dosya, 37 MB) içindeki bütün dosyalar (GitHub 100 MB sınırı için iki zip) **aynı koordinat sisteminde** (X geri, Y yukarı, zemin y = −164, Z sola; mm). Hepsini aynı montaja ekleyin; tam v10 aracı oluşur. (Tek dosya bu makinenin belleğine sığmadığı için alt sistemlere bölündü.)

| Dosya | İçerik |
|---|---|
| `Vaccino_v10_01a_sase_saclar.step` | Şase v4 (6061 Ø30×2), taban/bölme sacları, çeki kancası, akü tepsisi |
| `Vaccino_v10_01b_suspansiyon_direksiyon_teker.step` | Salıncaklar, rotlar, coilover, porya, rulman, göbek, jant, lastik, disk, kremayer, direksiyon |
| `Vaccino_v10_01c_tahrik_fren_enerji.step` | Motor–diferansiyel, aks milleri, fren hidroliği, akü, BMS/kontaktör, joulemetre, SEM-G4, ADC bilgisayarı, kablo demeti, montaj braketleri |
| `Vaccino_v10_01d_ic_donanim.step` | PFD koltuk, 5 noktalı kemer, gösterge paneli, pedallar |
| `Vaccino_v10_01g_surucu_modeli.step` | Ekibin sürücü modeli (174 cm, mesh) — yalnız referans |
| `Vaccino_v10_01e_baglantilar_sensorler.step` | Kabuk bağlantı ayakları/pedleri, Dzus, menteşe, kilit, bagaj paneli mandalları, ayna kameraları, sensör tacı, LiDAR, kamera |
| `Vaccino_v10_01f_diger.step` | Cıvatalar (salıncak, amortisör, toe, jant), kilit somunları, jant 5 kollu merkezleri, toe kolları/kulakları, gaz pedalı + potansiyometre, park freni mandalı, panel butonları |
| `Vaccino_v10_02a_kabuk_panelleri.step` | Karbon kabuk kalıp parçaları (2,5 mm derzli), iç çamurluklar dahil değil |
| `Vaccino_v10_02b_camlar.step` | Ön cam (A direkleriyle sınırlı), kapı ve yan camlar, bagaj paneli (arka cam, 4 × Ø9 mandal deliği) |
| `Vaccino_v10_02c_trim_lamba_aksesuar.step` | Izgara, farlar + ön sinyaller, ışık bandı, amber pençeler, maske, yazı, tampon, plaka, acil durdurma, valans, difüzör, silecek, kapı kolları, iç çamurluklar, teker kanatçıkları |

**Ölçüler:** 3240 × 1222 (aynalar hariç) × 1210 mm · iz 1080 · dingil 2000 · yerden 114 mm.

## Bilinmesi gerekenler
- Büyük kabuk ve cam parçaları **dış yüzey + kenar şeridi** olarak yazıldı (3 mm et STEP'te yok, `DEVIR/07` madde 12). Konya A-sınıfı yüzeyi bu dış yüzeyden örecek.
- Kabuğa değen bağlantı/trim parçaları STEP'te kabuğun ofsetsiz yaklaşık hacmine göre kırpıldı: kabuk iç/dış yüzüyle ≤~1,3 mm fark (yapıştırıcı katmanı içinde).
- Temsili (ürün seçilmemiş) parçalar: fren bileşenleri, elektronik kutuları, motor bağlantı deliği, kremayer, menteşe/kilit/Dzus. Ayrıntı ve üretim kararı: `DEVIR/13_URETIM_HAZIRLIK_v10.md`.

## Görüntüler
`goruntu/` — CAD önizlemeleri (v10e). Stüdyo render'ları: `tasarim/gt3d/render/v10/`.
