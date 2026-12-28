# 07 — Kod, klasör haritası, iş akışı, öğrenilen dersler

## Klasör haritası (`vaccino/`)
| Klasör | İçerik |
|---|---|
| `src/` | **Bütün CAD/FEM/kinematik betikleri** (≈110 dosya) |
| `out/` | Hesap çıktıları (json/txt): graf, FEM, kinematik, kütle tablosu, çakışma, boşluk |
| `export/` | STEP/GLB çıktıları. `vaccino_v4…v7/` sürüm klasörleri, `site/`, `STEP_SETI/`, `minyatur/` (3B baskı STL) |
| `tasarim/` | 2B eskiz betikleri (`gt_eskiz*.py`, `gt_arka_eskiz_v4.py`) ve `cikti/`. Blender: `gt3d/gt_kabuk_v6.py` (güncel), `sase_uyum.py`, `xray_sase.py`, `render/` |
| `robotaksi/` | TYF/KTR üreticileri ve çıktılar |
| `elektrik/` | Mimari ve fren şemaları, hesaplar, Nextion arayüzü |
| `rapor/` | PDF raporlar, şekiller, kabuk/koltuk görselleri, plan B, sunum görselleri |
| `cizim/` | Üretim çizimleri: göbek CNC, malzeme şartnamesi, DXF asma plakalar |
| `fea/` | Katı FEA çalışmaları (CalculiX): düğüm, göbek, porya, tahrik |
| `sim/` | URDF, MJCF, parametreler |
| `araclar/` | Rapor ve site üreticileri |
| `input/` | Ekipten gelen modeller: koltuk (PFD/Sparco), sürücü, göbek, ilk şase STEP |
| `teslim/` | Parça kütüphanesi zip (alt sistem klasörleri) |

## Önemli betikler
| Betik | Ne yapar |
|---|---|
| `src/sase_v3.py` | Şase düğüm (`X`) ve boru (`BORULAR`, `MEM`) tanımı. v4 düğümleri montajda bunun üstüne yazılıyor |
| `src/sase_v4_graf.py` | v4 düğüm taşımaları → `out/v4_graph.json` |
| `src/fem_v3.py`, `src/fem_v4.py` | Kiriş FEM (Timoshenko), bütün yük durumları |
| `src/sase_konfig.py` | `kur(b_paketi)`: Boru katıları, ağız kesimleri |
| `src/saclar.py` | Taban sacı, bölme sacı (`TABAN_HAT`, `HALKA_HAT`; v4'te montajda güncelleniyor) |
| `src/suspansiyon.py` | Kinematik çözücü (`Kose`, `analiz`, `mr`, `kingpin`) |
| `src/suspansiyon_tasarim_v5.py` | Hardpoint seçimi + bump steer optimizasyonu → `out/susp_kinematik_v5.json` (ortam değişkeni `VACCINO_IZ`) |
| `src/suspansiyon_cad.py` | Salıncak/coilover/rot CAD; `D` = kinematik json |
| `src/gobek.py`, `tahrik_detay.py`, `fren.py`, `aku.py`, `direksiyon.py`, `on_yapi.py`, `kemer.py`, `ic_donanim.py`, `surucu_model.py`, `gosterge_paneli.py`, `surucu_karti.py` | Alt sistem CAD modülleri |
| `src/arac_tam.py` | v3.x tam araç montajı ve malzeme ataması (`malzeme.py`) |
| `src/gt_kabuk_cad.py` | **GT kabuk B-rep** (v7). `parcalar_ham()` bütün kabuk parçalarını döndürür |
| `src/arac_v7.py` | **GÜNCEL tam araç:** v4 şase + v5 süspansiyon + PFD koltuk + kabuk + bağlantılar + sensörler. Modeller: `vaccino_v7`, `gorsel_vaccino_v7` |
| `src/kabuk_bosluk.py` | Şase boruları ↔ kabuk hava boşluğu → `out/kabuk_bosluk_v5.json` |
| `tasarim/gt3d/gt_kabuk_v6.py` | **Blender stil modeli** (onaylı v6b): Render'lar `render/v6/` |

## Araçlar ve çalıştırma
- **CAD:** `cad` (text-to-cad aracı, 0.11.x), build123d tabanlı.
  - Sunucu: `cad server start`. Uzun işlerden sonra kapanabiliyor; betiklerin başına ekleyin.
  - Model derleme: `cad run src/arac_v7.py`. Çıktıda model kimliği yazılıyor.
  - Çakışma: `cad model interference <id> --json`.
  - STEP: `cad model export <id> dosya.step`.
  - Görüntü: `cad model snapshot <id> out.png --camera=az:el --size-profile presentation`.
  - Görsel modeller (`gorsel_*`) Z-yukarı çevrilmiş kopyadır; ekran görüntüsünü onlardan alın.
- **Blender:** Python betiği `cad run` ile çalışıyor (bpy).
  - Hızlı deneme: `cad run tasarim/gt3d/gt_kabuk_v6.py hizli gt_ref_34 gt_arka gt_yan` (960×540, ~1 dk).
  - Son kalite: `hizli` parametresi olmadan (1600×900, görüntü başına ~1 dk).
- **Süreler (yaklaşık):**

| İş | Süre |
|---|---|
| Kabuk B-rep derlemesi | 15–20 dk |
| Tam araç derlemesi | ~4–5 dk |
| Çakışma kontrolü | ~7–10 dk |
| Boşluk kontrolü | ~3,5 dk |

## Öğrenilen dersler (tekrar yaşamamak için)
1. **Kabuğu katı loft farkıyla yapmayın.** Dış loft − iç loft geçersiz ya da çok yavaş oluyor. Doğrusu: bölge bölge yüzey loft'u → yüz düzeyinde kesimler → `Solid.thicken(yüz, ±3)`.
2. **Kalınlık yönü:** Yüz normaline güvenmeyin. `_kalin_yon()` gövde katısına göre içi sınayıp kalınlığı **içe** veriyor. Dışa kalınlaştırma genişliği artırır ve çakışma üretir.
3. **Loft uç taşması:** Bölüm sınırında başlayan loft ilk kesitte "boynuz" yapıyordu (x=1000'de 250 mm taşma). Çözüm: Komşu istasyonlara bir istasyon taşarak örüp sınırda kırpmak (`yuzey(... uzat=True)`).
4. **Kesimden sonra bütün yüzleri tutun** (`yuz_kes`). Yalnız en büyüğünü tutmak A direği ve cowl şeritlerini kaybettiriyordu.
5. **Kesitin tabanı dalgalanıyor** (periyodik spline). Taban açıklığı y<+6 kesilmezse zemin borularının altında ince şerit kalıyor ve sahte temas üretiyor.
6. **Kuyruğu küçülen halkalarla kapatmak** göbek gibi büzüşme yapıyor. CAD'de N-kenar doldurma yüzeyi (`Face.make_surface`) kullanın.
7. **Yan yüzü seçerken:** Kısa bölgelerde düzlem uç kapağı yan yüzden büyük çıkabilir. `yuzey()` yan (NURBS) yüzü önce sıralıyor.
8. **Çıkarma işleminde bozuk sonuç:** Boolean bazen sonsuz kutulu katı döndürüyor. Sonucun hacmini ve kutusunu orijinalle karşılaştırın (difüzör kanatçığında yaşandı).
9. **Genişlik ölçümünde** aynaları, aks saplamalarını ve jant kapaklarını unutmayın. v4'te jant kapakları 1339 mm'ye çıkarmıştı.
10. **Tasarım iterasyonu Blender'da yapılmalı:** Render başına ~1 dk ve az token. Onaydan sonra tek seferde CAD (kaptanın kararı).
11. **Arka plan işlerinde** `pkill` cad sunucusunu da düşürebiliyor; tekrar `cad server start`.
12. **STEP yazımı (v8, 6 Ara):** `thicken` OFFSET_SURFACE üretiyor, birçok CAD programı bu parçaları sessizce göstermiyor (v7 "kaput görünmüyor"). B-spline'a çevirmek (`nurbsla`) parça başına 1,4 GB'a varan STEP ve 16 GB'ı aşan bellek demek; `BSplineRestriction` geometriyi bozuyor. Çözüm: mekanik ayrı model (`cad run src/arac_v8.py --mekanik`) + kabuk `VACCINO_KABUK_YUZEY=1` ile dış yüzey + kenar şeridi. İki dosyada OFFSET_SURFACE = 0.
13. **MuJoCo mesh sınırı:** 200k üçgen. `govde.stl` 339k idi → `araclar/stl_seyrelt.py` ile seyreltildi.
14. **(12 Ara) Eksik parçayı çakışma kontrolü bulmaz.** v8–v10'da ön alt salıncak boolean'da düşmüş, yalnız çatal kalmıştı. Ne çakışma ne boşta parça kontrolü yakaladı (çatal poryaya değiyordu). Ön köşe v11 açıklama görselinde ve VCN-v8-210 paftasında görünüyordu, ama fark edilmedi. Kural: zincire parça başına **hacim + katı sayısı** karşılaştırması koy, paftayı ve görseli üretince parçanın gerçekten orada olduğuna bak. build123d'de Compound (birden çok katı) ya da kapalı iç kabuklu katı ile `+` sessizce parça kaybettirebiliyor: önce dolu kaynaştır, iç boşluğu en sonda çıkar, `len(x.solids()) == 1` kontrol et.
15. **(12 Ara) Mafsal içi kontrolü:** "direksiyon aralığında çakışma yok" demek mafsalın açısının yettiği anlamına gelmez. `araclar/mafsal_aci.py` her yatakta gereken eğimi ürün sınırıyla karşılaştırır, zincirin 0. adımıdır.
16. **(12 Ara) GLB eksenleri:** `cad model export` GLB'yi Z-yukarı yazar. CAD noktası (X, Y, Z) GLB'de (X, Z, −Y) olur. Kinematikle birleştirirken dönüştür (`araclar/kose_tarama_v11.py` GLB_CAD).
17. **(12 Ara) FEA ağı:** küçük kesişim yüzleri (<0,1 mm²) olan kaynaklı salıncakta netgen 2,5 mm ağda başarısız, 4 mm ağda (otomatik inceltme 3,6 mm) çalışıyor. Malzeme anahtarı `density_t_per_mm3`.
- **`cad step snapshot` aynı yoldaki dosyayı önbellekten çizebiliyor (28 Ara):** STEP yeniden yazıldıysa görüntüyü yeni dosya adıyla al, eski parçayı gösterebilir.
