# VACCINO 26/27 — DEVİR PAKETİ (yeni sohbetler için)

> Hazırlanma: 5 Aralık 2026. Kaynak: 30 Kasım – 5 Aralık 2026 arasındaki tek ana Claude Code oturumu (mekanik + elektrik mimari + Robotaksi raporları + web sitesi + dış kabuk).
> Bu klasör, yeni bir sohbetin hiçbir şeyi kaçırmadan devam etmesi için yazıldı. Önce bu dosyayı, sonra işin konusuna ait dosyayı okuyun.

## 1. Proje tek paragrafta
**Vaccino**, OİB VACCİNO takımının iki yarışmaya hazırladığı batarya-elektrikli bir şehir aracıdır:
- **Shell Eco-marathon 2027:** Urban Concept sınıfı, Autonomous Driving Challenge (ADC) ve Mileage kategorileri.
- **TEKNOFEST Robotaksi 2027:** Özgün Araç kategorisi.

Şase 6061-T6 alüminyum boru (Ø30×2) uzay kafes olarak tasarlandı. Süspansiyon çift salıncaklı, tahrik arkadan (48 V 1 kW motor + diferansiyel). Dört disk hidrolik fren var; otonom frenleme ikinci bir ana silindir ve mekik valfle yapılıyor. Dış kabuk karbon fiber, çok parçalı ve GT tarzında; nihai kalıp ve üretim Konya'da yapılacak. Mekanik tasarım ve testler büyük ölçüde bitti; dış kabuk v7'de; elektronik mimari v1 düzeyinde.

**Takım:** OİB VACCİNO. Kaptan: Hasan Aras Aslan. Raporlarda "danışman/kaptan" olarak bu isim kullanılıyor.

## 2. Klasördeki dosyalar
| Dosya | İçerik |
|---|---|
| `00_BASLA_BURADAN.md` | Bu dosya: özet, güncel durum, nasıl devam edilir |
| `01_PROJE_VE_KURALLAR.md` | Yarışmalar, uyulan şartname maddeleri, ölçü sınırları |
| `02_MEKANIK.md` | Şase (v3.1 → v4), süspansiyon (v1 → v5), direksiyon, göbek/teker, tahrik, fren, koltuk/sürücü, kütleler, malzeme ve üretim |
| `03_ELEKTRIK_ELEKTRONIK_YAZILIM.md` | Akü, SEM-G4 motor sürücü, güç zinciri, otonom donanım, fren/direksiyon aktüatörleri, simülasyon modeli |
| `04_DIS_KABUK_TASARIM.md` | Kabuk tasarımının bütün geçmişi, beğenilen/beğenilmeyen her şey, v7'nin tam tanımı |
| `05_ROBOTAKSI_RAPORLARI.md` | 2027 TYF ve KTR raporları |
| `06_WEB_SITESI.md` | vaccino-showcase deposu ve yapılanlar |
| `28_GOBEK_REV_E.md` | Göbek Rev E: montaj hataları düzeltildi, patlatılmış görünüm, kalan işler |
| `29_SALINCAK_REV_F.md` | Salıncaklar Rev F: küresel mafsallı FEA, güçlendirme, pafta ve açık işler |
| `30_SATIN_ALMA_OLCULERI.md` | Satın alınacakların ölçü denetimi, hangi parça neyi bekliyor |
| `31_HAZIR_ALT_TAKIM.md` | (GEÇERSİZ, 1 Ocak: kendi alt takım, bkz. 35 ve 36) alt takım hazır alınacak; profil listesi, adaylar, bütçe |
| `32_ESKI_ARABA_SOKUM.md` | Eski arabanın alt takımı, söküm/ölçüm formu, profil siparişi |
| `37_PORYA_H2.md` | Porya Rev H2: kaliperi beklemeyen arayüz, ek yükler, disk boşluğu (kaptan onaylı) |
| `../pr/is_dosyasi/` | Sponsor iş dosyası v3 (2 Oca, V13 + Rev H2; `araclar/is_dosyasi.py`) |
| `36_ALT_TAKIM_ALIM_LISTESI.md` | **EN GÜNCEL:** alım listesi, mailler, CAD'de ne güncel, profil kesimi |
| `33_LIDAR_MID360.md` | LiDAR karşılaştırması: Mid-360 ve JT128, montaj açısı |
| `27_V13_TAM_ARAC.md` | V13 tam araç montajı (28 Ara): uyarlamalar, denetim, kütle |
| `26_V13_REVE_SASE.md` | **En güncel şase (28 Ara): Rev D üretimde** (kremayer, motor, toe ekleriyle); Rev E rafta |
| `25_V13_URETIM_KARARI.md` | (27 Ara gece) V13 **Rev D** ne kesilir, ne bekler; FEA, şartname, alt takım listesi |
| `07_KOD_VE_IS_AKISI.md` | Klasör ve dosya haritası, betiklerin nasıl çalıştırıldığı, araç kurulumu, öğrenilen dersler |
| `08_ACIK_ISLER.md` | Yapılacaklar ve bilinen eksikler (öncelik sırasıyla) |
| `09_CALISMA_TERCIHLERI.md` | Kaptanın çalışma tercihleri ve iletişim kuralları |
| `10_YENI_SOHBET_BASLANGIC_METINLERI.md` | Konu bazında yeni sohbete yapıştırılacak hazır başlangıç metinleri |
| `13_URETIM_HAZIRLIK_v11.md` | **Güncel** v11 kontrol sonuçları (şartname, çakışma, boşta parça, mafsal açıları, FEA, kütle) ve alt sistem bazında üretime hazır mı kararı (`13_..._v10.md` arşiv) |
| `14_V11_KARARLAR_VE_URUNLER.md` | A1–B3 kararları (12 Ara'da hepsi onaylandı ve uygulandı, §F) ve temsili parçalar için ürün adayları |
| `15_URUN_ADAYLARI_v11.md` | Rot başı, fren seti, kremayer için karşılaştırmalı aday listesi (seçim kaptanda) |
| `16_KREMAYER_KISA_KOL_v11.md` | Hazır kremayer + kısa porya kolu: Kaz ve Pegasus için kol boyu, R47, mafsal açıları, simit kuvveti, FEA, kayıplar (seçim kaptanda) |
| `12_V9_KABUK_TASARIM_NOTU.md` | v9 kabuk kapsamı: tasarım değişiklikleri, kural/üretim/kütle işleri, kabul ölçütleri |
| `11_DIS_GOZ_ANALIZ.md` | 6 Ara proje bütünü dış göz analizi: süreç, kural, takvim riskleri |
| `KRONOLOJI.md` | Gün gün ne istendi, ne yapıldı, ne karar verildi |
| `gorseller/` | Güncel tasarımın görselleri (render, eskiz, CAD) |
| `belgeler/` | Mevcut teknik raporların md kopyaları (şase, süspansiyon, göbek, tahrik, oturma, fren/elektrik, simülasyon, dış göz incelemesi, B planı, kaynak/malzeme) |

## 3. Güncel durum (5 Aralık 2026 itibarıyla)
| Konu | Durum | Son sürüm |
|---|---|---|
| Şase | Bitti; 46h için B066 sökülebilir boru (12 Ara, A1), FEM yeniden koşuldu (sökülü 3 g SF 1,32) | **v4** (`out/v4_graph.json`) |
| **V13 şase Rev C (27 Ara)** | Alt şase 30×50 / 30×30, üst kafes Ø30×2 (V12 düğümleri, bütün çaprazlar). Kabin dışı **1010 mm**, V12 kabuğu değişmeden. Paket `export/v13_RevD/`; üst borular alt şase kaynağından sonra kesilir | `DEVIR/24`, `src/alt_sase_v13.py`, `src/ust_sase_v13.py` |
| Süspansiyon / direksiyon | Kinematik v5. **v11 ön köşe** (GE 10 E kingpin cıvatalı) tam araçta. 12 Ara akşam B1/B2/B3 uygulandı: bump steer ≈0, ön alt salıncak Ø25×3,5 (FEA boru SF 2,29), paftalar VCN-v11-210/220 **Rev B**. Kremayer Kaz; **V12 (16 Ara): TRi (290; 86,81; ±213,68)** (7" disk–rot çakışması giderildi), R 5,88 m, bump steer ≤0,23°, rot 271,8 (VCN-v11-420 Rev C), adaptör VCN-v11-410, iç rot başı QA1 GMR4T; rot başı SIKAC 10 M, coilover DNM RCP2S 190×51 (350/475), fren PS-1 1,12" ×4 + **7" disk Ø177,8×4,76** + 260-14957 ×2 (MC2 x 3,6–250) + arka oransal valf 260-8419 (14 Ara, sipariş yok; SIKAC 13° teyidi açık) | **v5** kinematik + `src/on_kose_v11.py` |
| Göbek / teker / fren / tahrik | Bitti (CNC paketi hazır) | v2 |
| Dış kabuk | **v10** (9 Ara): v9 + yumuşak kaput–ön cam profili, kapı içe kalınlık düzeltmesi, ön/arka teker kanatçıkları, iç çamurluk R324; tam araç kontrolleri ölçüldü | **v10** (`export/vaccino_v10/`), not `DEVIR/12`, üretim değerlendirmesi `DEVIR/13` |
| Tam araç STEP | v11 (12 Ara akşam): 578 parça, 3240 × 1222 × 1210; tek zip, 10 dosya. Altı karar (A1–B3) işlenmiş; şartname kontrolleri 46h dahil ✓ | `export/vaccino_v11/Vaccino_v11_STEP.zip`, `OKU_BENI.md` |
| Elektrik mimarisi | v1 (akü 15s3p LiFePO₄, Jetson AGX Orin) | `elektrik/` |
| Robotaksi TYF + KTR | Taslak hazır (2027 şablonları) | `robotaksi/` |
| Web sitesi | PR #9 (6 Ara): yazılım bölümü + v8 tasarım galerisi; 3B araç hâlâ v3.1 mekanik | GitHub `hasanaras3416-jpg/vaccino-showcase` |

**v7 ana ölçüler:**

| Ölçü | Değer | Kural |
|---|---|---|
| Uzunluk | 3232 mm | 2200–3500 |
| Genişlik | 1222 mm | ≤1300 |
| Yükseklik (LiDAR dahil) | 1210 mm | ≤1300 |
| İz | 1080 mm | ≥1000 |
| Dingil | 2000 mm | — |
| Dönüş yarıçapı | 5,65 m | ≤6 m |

## 4. ÇOK ÖNEMLİ: dosyalar nerede?
- **Bütün çalışma, bulut oturumunun geçici konteynerinde** `/home/user/vaccino` klasöründeydi. Bu klasör bir git deposu değil, yani konteyner kapanınca kaybolur.
- Bu yüzden üç zip hazırlandı:
  - `Vaccino_Devir_Paketi.zip` (12 MB): Bu md klasörü, görseller, belgelerin md kopyaları. **Her yeni sohbete bu yeter.**
  - `Vaccino_Kod_ve_Hesaplar.zip` (22 MB): Bütün Python betikleri (`src/`, `araclar/`, eskiz/Blender, robotaksi üreticileri, elektrik hesapları), hesap çıktıları (`out/*.json`), simülasyon modeli. CAD ve hesap işine devam edecek oturuma yüklenir.
  - `Vaccino_Belgeler_Girdiler_Gorseller.zip` (184 MB): PDF raporlar, Robotaksi docx/pdf, şartname PDF'leri (`kurallar/`), ekipten gelen girdiler (SEM-G4 belgeleri, ilk kararlar, 2026 Robotaksi raporları, göbek STL), sürücü ve PFD koltuk modelleri, Blender `.blend` dosyası, render'lar, sim meshleri, minyatür STL'leri. Arşiv ve gerektiğinde yükleme için.
- **Büyük STEP dosyaları** (v7 tam araç 212 MB) bu zip'lere konmadı. Daha önce sohbette `Vaccino_v7_GT_STEP.zip` olarak gönderildi.
- **Öneri:** Bu zip dosyalarını Google Drive'a ya da özel bir GitHub deposuna (ör. `vaccino-muhendislik`, private) koyun. Yeni bir Claude Code oturumu bu depoyla açılırsa bütün betikler doğrudan çalışır. Sohbet tabanlı (claude.ai) çalışmada ise ilgili md dosyasını ve gereken birkaç dosyayı yüklemek yeterli.

## 5. Yeni sohbette nasıl başlanır
1. `10_YENI_SOHBET_BASLANGIC_METINLERI.md` içinden konuya uygun metni kopyalayın.
2. Sohbete şunları ekleyin: bu metin, `00_BASLA_BURADAN.md`, `09_CALISMA_TERCIHLERI.md` ve konunun md dosyası (ör. kabuk için `04_DIS_KABUK_TASARIM.md`).
3. CAD/kod gerekiyorsa `Vaccino_Kod_ve_Hesaplar.zip` dosyasını yükleyin, ya da depoyla oturum açın.
4. Önerilen sohbet bölümlemesi (her biri ayrı sohbet):
   - **A. Dış kabuk ve görsel tasarım:** kabuk detayları, Konya için yüzey ve kalıp hazırlığı, render.
   - **B. Mekanik üretim:** kesim listesi, kaynak, CNC, satın alma, yay seçimi.
   - **C. Elektrik/elektronik:** kablo demeti, BMS, kontaktör, STM32 ve Jetson, PCB'ler.
   - **D. Robotaksi raporları ve yazılım:** KTR/TYF güncelleme, simülasyon, ROS2.
   - **E. Web sitesi:** GT kabuğu siteye taşıma vb.
   - **F. Motor sürücü (SEM-G4):** zaten ayrı bir sohbette yürüyor.
