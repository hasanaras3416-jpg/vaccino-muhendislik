# 13 — Üretime hazırlık değerlendirmesi (v10, 8–9 Aralık 2026)

> **12 Ara: Bu belgenin yerine `13_URETIM_HAZIRLIK_v11.md` geçti.** Buradaki "Süspansiyon salıncakları, rotlar: Hazır" kararı yanlıştı (ön rotil açısı, ön alt salıncak CAD hatası).

> Kaptanın sorusu: "STEP ile ilgili hiç soru işareti kalmamalı; tamam dersen üretim proseslerine geçeceğiz."
> Bu belge v10 tam aracının **ölçülen** kontrol sonuçlarını, açık kalanları ve alt sistem bazında **üretime hazır mı** kararını verir.
> Etiketler: [Ölçüm, CAD] B-rep geometriden · [Ölçüm, mesh] GLB üçgen ağından (sapma <1 mm) · [Hesap] el hesabı · [VARSAYIM].

## 1. v10'da ne değişti
| Konu | Değişiklik | Neden |
|---|---|---|
| Kabuk profili | Kaput (x 700) → x 1450 tek kübik Hermite eğri, v9 tavanına teğet (ön cam hiçbir yerde v9’dan alçak değil, kaput–cam birleşimi ≈39 mm yükseldi); her 100 mm istasyon (`src/kabuk_profil.py`) | Kaptan: kaput–ön cam birleşimindeki çukur ve ön camdaki keskin iniş. Kök neden: x 900–1000'de eğim 0,17→0,60 kırılması ve x=1000'de iki ayrı loft'un buluşması |
| Bağlantılar | Ayak boruya eyer kaynaklı, ped kabuk iç yüzüne, Dzus başı dış yüze, menteşe/kilit iç yüze oturur | v9'da yaklaşık iç gövdeye ışın atıldığı için 5–9 mm boşluk (21 parça "havada") |
| Montaj braketleri | ADC bilgisayarı, BMS/kontaktör, joulemetre, ışık/korna kutusu, SEM-G4, kablo demeti (3 kelepçe) | Hiçbir yere bağlı değildi |
| Uydurma | Trim/cam/iç çamurluk/ped/silecek/sinyal/sensör tacı/gösterge kirişi (Ø+2 mm kolon deliği) kesişmeleri giderildi | v9 tam mesh kontrolünde 75 çakışan çift |
| İç çamurluk | R 312 → 324 | Madde 48b: v9'da tam dönüş + 25 mm yaylanmada lastiğe 3,9 mm |
| Kanatçıklar | Ön tampona teker önü kanatçığı; arka kanatçığın alt ucu tam genişlik | Madde 46b: önden bakınca lastik omzu dingil ortasından 70 mm yukarı görünüyordu |
| Elektronik yerleşimi | BMS/kontaktör z +40, joulemetre z −25 | Madde 46h: bagaj hacmine giriyorlardı |

## 2. Kontrol sonuçları (v10, tam araç 539 parça)
Araçlar: `araclar/mesh_kural.py` (şartname), `araclar/mesh_kontrol.py` (tam araç çakışma + boşta parça), `src/cakisma_dogrula.py`
(mesh'in bulduğu çiftleri gerçek B-rep geometride doğrular). Zincir: `bash araclar/v10_zincir.sh`.

| Madde | Ölçüt | v10 sonucu | |
|---|---|---|---|
| 45a–c boyut | L 2200–3500, G 1200–1300 (ayna hariç), H 1000–1300 | 3240 × 1222 × 1210 | ✓ |
| 45d–e | ön iz ≥1000, dingil ≥1200 | 1080 / 2000 | ✓ |
| 45f sürücü bölmesi | yükseklik ≥880, omuz genişliği ≥700 | 927 / 1179 | ✓ |
| 45g yerden yükseklik | ≥100 (tekerlekler hariç) | 114 mm (v8–v9 başı 97 mm idi) | ✓ |
| 26b kask boşluğu | her boru/panel ≥50 | en yakın bölme sacı 96 mm | ✓ |
| 28a görüş | ±90° doğrudan | A direkleri her yanda ~12–15° gölge (tek göz noktası; kural baş hareketine izin verir) | ✓ (not) |
| 46b örtme | üstten teker+süspansiyon, önden/arkadan dingil ortasına kadar | açık nokta 0 (ön+arka kanatçıklarla) | ✓ |
| 46d kapı | 500×800 R50 şablon | yatay, merkez (1635, 355); şase borularına 73 mm pay | ✓ |
| 46h bagaj | 500×400×200, dışarıdan kolay erişim, taban+duvar | **✗ — şase kararı gerekiyor (§4)** | ✗ |
| 46j çeki kancası | gövde altında | ✓ | ✓ |
| 48b teker açıklığı | tekerlek hiçbir şeye değmez (ölçüt ≥10 mm, ±25° × ±25 mm) | en kötü 14,5 mm (v9: 3,9) | ✓ |
| 50g lambalar | dış kenar araç kenarından ≤300 | 7–143 mm | ✓ |
| Boşta parça | her parça yapıya bağlı | v10d: tek parça (difüzör kanatçığı 2) → v10e'de düzeltildi | bkz. §2.1 |
| Çakışma | 0 (bilinçli temaslar hariç) | bkz. §2.1 | |

### 2.1 Çakışma ve boşta parça (son tur v10e + v10f düzeltmesi)
| Tur | Mesh çakışan çift | B-rep **gerçek** çakışma | B-rep çözülemeyen | Boşta parça |
|---|---|---|---|---|
| v9 | 75 | (ölçülmedi) | — | 21 |
| v10 ilk | 87 | 14 (kapı dışa kalınlık, iç çamurluk–boru, valans, ayaklar…) | 57 | 1 |
| v10c | 78 | 5 | 57 | 1 |
| v10d | 82 | 7 | 59 | 1 |
| **v10e** | 80 | **4**: kemer omuz ×2 – D8 (bilinçli sarma), difüzör kanatçığı 1/3 – arka panel 48/26 mm³ | 60 | 1 (difüzör kanatçığı 2) |
| **v10f** | — | difüzör kanatçıkları gerçek panel kabuğuna oturtuldu (yalnız kabuk kodu değişti; mekanik etkilenmez) | — | — |

- **Bilinçli temaslar (çakışma sayılmaz):** kemer omuz kayışları D8 borusunu sarar; jant–lastik oturma; porya–rulman sıkı geçme; kemerlerin koltuktan geçişi; PFD koltuğun kendi alt gövdeleri; motor kelepçesi.
- **B-rep'te çözülemeyen ~60 çift:** ofset yüzlü kabukla boolean kesişim OCCT'de hata veriyor. Bunlar yapıştırma pedleri, Dzus başları, menteşe/kilit gövdeleri, trim–kabuk temasları. Hepsi tasarım gereği **yüzeye değen** parçalar; mesh hacimleri (50–900 mm³) 3 mm kabuktaki ~1 mm üçgenleme sapmasıyla açıklanır. [VARSAYIM: gerçek iç içe geçme yok] — kesinleştirmek için Konya A-yüzeyi (ofsetsiz katı kabuk) üzerinde yeniden koşulmalı.
- **STEP notu:** Mekanik ve trim parçaları STEP'e yazılırken kabuğun ofsetsiz yaklaşık hacmiyle kırpılır (ofset yüzlerin B-spline dönüşümü dosyayı yazılamaz büyüklüğe çıkarıyordu). STEP'teki ped/trim–kabuk temasında ≤~1,3 mm fark olabilir (yapıştırıcı katmanı içinde).

## 3. Hesaplar
| Kontrol | Sonuç | Kaynak |
|---|---|---|
| Madde 29d kemer bağlantısı (her yönde 200 N) | SF 30 ✓ | [Hesap] `out/baglanti_hesap_v10.json` |
| Kemer kulağı, 10 kN (motor sporları mertebesi, kural değil) | SF 0,6 ✗ → **öneri:** kemer kulakları 6 mm + takviye levhası ya da çelik kulak | [Hesap, VARSAYIM ölçü] |
| Salıncak kulakları, 3 g çukur + 0,8 g fren (çift plaka) | SF 2,7 ✓ | [Hesap, VARSAYIM kaldıraç 2,0] |
| Şase FEM (v4) | 1 g SF 3,93; 3 g SF 1,31; burulma 706 N·m/°; 700 N çatı SF 1,70 | `RAPOR_sase_analiz.md` |
| Göbek/porya FEA | SF ≥ 2,2 | `RAPOR_gobek.md` |

## 4. Üretime hazır mı? (dürüst karar)
**Kısa cevap: Hayır, aracın tamamı için değil. Alt sistem bazında:**

| Alt sistem | Karar | Koşul / neden |
|---|---|---|
| **Şase (6061 Ø30×2 kafes, v4)** | **Bekle (tek karar)** | Geometri, FEM ve kaynak planı hazır; ama **46h bagaj** için x=2680, y=722'deki üst arka çapraz boru (düğüm 33–35) taşınacak ya da sökülebilir yapılacaksa bu **kaynaktan önce** karara bağlanmalı. Ayrıca katı FEA'nın önerdiği düğüm köşebentleri kesim listesine eklenmeli (`08` madde 11). Karar sonrası üretime hazır. |
| **Süspansiyon salıncakları, rotlar** | **Hazır** (yay hariç) | Kinematik v5, kulak hesabı SF 2,7. **Yay/coilover ürünü seçilmedi** (öneri 350/475 lb/in, `sim_v7/README.md`). |
| **Göbek, porya, jant merkezi, fren diski** | **Hazır** | CNC sipariş paketi (`cizim/`), FEA SF ≥2,2. Porya kaliper kulağı delikleri kaliper ürünü seçilince teyit edilmeli. |
| **Tahrik (motor asma, aks milleri)** | **Ürün ölçüsü bekliyor** | Motor gövde delik çemberi PCD62 ve kardan ölçüleri [VARSAYIM] (`src/tahrik_detay.py`). Motor üzerinde ölçülmeden asma plakası kesilmemeli. |
| **Fren hidroliği** | **Hayır** | Kaliper, ana silindirler, MC2 motoru, mekik valf temsili [VARSAYIM] (`src/fren.py`); mekik valf için organizatör onayı yok (`11` Y4). |
| **Kabuk (karbon)** | **Konya'ya referans olarak hazır, kalıp için değil** | STEP stil yüzeyidir; A-sınıfı (G2) yeniden örme, flanşlar, iç takviyeler, laminat (kütle 33–46 kg; tablo 20 kg) Konya işidir. Profil (v10), A direği, derzler, açıklıklar, kanatçıklar, bağlantı noktaları bu STEP'te kesin. |
| **Camlar** | **Ölçü referansı** | PC 4–5 mm; ısıl şekillendirme kalıbı kabuk A-yüzeyinden türetilmeli. |
| **Bağlantı elemanları (ayak, ped, Dzus, menteşe, kilit)** | **Yerleşim hazır, ürün seçimi gerek** | Konumlar ve yüzeye oturma doğrulandı; menteşe/kilit/Dzus ürünleri seçilmedi; Ø16×2 ayakların dayanım hesabı yapılmadı. |
| **Elektronik kutuları ve braketler** | **Hayır** | BMS, joulemetre, ADC bilgisayarı, ışık/korna kutusu temsili hacimlerdir; braketler bu kutulara göre. Ürünler seçilince braketler yeniden çizilmeli. |
| **Kemer kulakları** | **Kurala uygun, güçlendirme önerisi** | 29d (200 N) SF 30 ✓; 10 kN mühendislik yükünde tek 5 mm Al kulak SF 0,6 → 6 mm + takviye levhası ya da çelik kulak önerilir. |

**Kaptanın kararını bekleyenler:** (1) 46h bagaj — çapraz boru taşınsın mı / sökülebilir mi / bagaj başka yere mi? (2) Kabuk laminatı ve kütle hedefi. (3) Coilover ürünü. (4) Fren mekik valfi organizatör sorusu.
