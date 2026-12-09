# 04 — Dış kabuk: tasarım geçmişi, kararlar, güncel tanım (v7)

## Hedef (kaptanın sözleriyle özet)
- "Bu araba çok güzel olmak zorunda." Projeye büyük yatırım yapılacak, görsellik mühendislik kadar önemli.
- Çoğu Shell Eco aracı damla formunda. **Biz gerçek bir araba yapmak istiyoruz:** GT tarzı, uzun kaputlu, hırçın ve sportif.
- Kabuk **tek parça değil, birden çok kalıp** (gerçek araba gibi). Nihai tasarım ve üretim **Konya'da, tamamen karbon fiber**. Bizim işimiz ilk tasarım ve mühendislik altyapısı.
- Ön farlar ve stoplar **karakter** taşımalı; çizgiden ibaret olmamalı.
- **İş akışı kararı (5 Aralık):** Fikirler önce **2B eskiz ya da Blender 3B eskizde** olgunlaştırılır, onaydan sonra **tek seferde CAD'e** aktarılır. Her fikri doğrudan CAD'e geçirmek çok zaman ve token yakıyor.

## Kronolojik tasarım geçmişi
| Aşama | Ne yapıldı | Kaptanın tepkisi |
|---|---|---|
| K1 (4 Ara) | İlk karbon kabuk konsepti | "Oyuncak gibi", ön çok keskin, ilk bakışta çirkin |
| K2 | Yumuşatılmış damla | Hâlâ istenen değil |
| Referanslar | Kaptan örnek Shell araçları ve bir AI Vaccino görseli attı | "Damla değil GT; hırçın ve sportif" |
| 2B eskiz v1–v3 | `tasarim/gt_eskiz*.py` → `tasarim/cikti/` | **Ön A seçildi:** Daha keskin ve yakışıklı; farlar daha dışa alınacak. **Jaguar XE tarzı ızgara** istendi. Kabin "fazla bombeli, ufo gibi", kaputtan birden dikleşiyor → düzeltildi. Arka: CR-Z benzeri kesik kuyruk düşünüldü. **Çift arka cam reddedildi** ("gerçekçi değil") |
| Blender 3B v1–v4 | `tasarim/gt3d/gt_kabuk.py` | "Yan çok hoş" ama tekerler çok içeride → minibüs/yükseltilmiş araba görüntüsü. Çözüm: iz büyütüldü, gövde 20 mm alçaltıldı, davlumbaz R312 |
| Şase v4 | Kabin kafesi kabuğa uyduruldu (`02_MEKANIK.md`) | Onaylandı |
| CAD v4 (4 Ara) | İlk çok parçalı B-rep kabuk + bağlantılar + STEP | "Tasarım çok kötü değil, arka üzerine düşünmeli". **Genişlik 1295 (5 mm pay) çok kötü** |
| CAD v5 (5 Ara) | İz 1080, genişlik 1242, şase–kabuk boşlukları ≥10 mm, CR-Z tarzı düz Kamm arka + spoiler dudağı | "CR-Z'den çık, spoiler şişkin ve çirkin, arka dümdüz bittiği için farlar çıkartma gibi duruyor." **Alfa Romeo 147'den esinlen** önerisi |
| CAD v6 | 147 esinli bombeli yuvarlak kuyruk, yandan dolanan kama stoplar, genişlik 1222 | Ara sürüm |
| 2B arka varyantlar A/B/C | `tasarim/gt_arka_eskiz_v4.py` → `gorseller/gt_arka_v4_varyantlar.png` | Kaptan 911 tarzı ducktail + ışık bandı referans görseli attı. "B güzel ama yine minibüs gibi" |
| Blender 3B v5 | B arkası: uzun fastback, ducktail, pençe uçlu bant | Kaptan ikinci referans görseli attı: "**Bu tasarımdan kopmayalım, direkt bizim araca uygulayalım, gerekirse üstte inceltelim**" (`gorseller/referans_arka_2.webp`; ilk ducktail referansı `referans_arka_1.jpg`) |
| Blender 3B v6 | Referans uygulandı: daralan cam evi, alçak güverte, ducktail, oyuk içinde bant, plaka, acil durdurma butonu, 4 kanatçıklı difüzör, mat karbon, 5 kollu jant | "**Arka kalçadaki genişleme çirkin**", basamak oluşmuş. "Ön kısım gayet güzel, kalsın" |
| **Blender v6b (onaylı)** | Basamak kaldırıldı, tavandan kuyruğa tek sürekli yüzey; bant gövde siluetinin içine çekildi | **"Hadi CAD'e aktaralım"** → onaylandı |
| **CAD v7 (5 Ara, GÜNCEL)** | v6b birebir CAD'e aktarıldı | "Eline sağlık, gayet güzel" |

## v10 (9 Ara, GÜNCEL; Hesap B) — v9'dan farkları
- **Profil** (`src/kabuk_profil.py`, kaptan isteği): kaput (x 700) → x 1450 tek kübik Hermite, v9 tavanına teğet; kaput–ön cam birleşimindeki çukur ve keskin cam inişi kalktı; ön cam hiçbir yerde v9'dan alçak değil (gösterge muhafazası), kaput arkası/cowl ≈39 mm yükseldi. Her 100 mm istasyon. Blender: `tasarim/gt3d/gt_kabuk_v10.py`.
- **Kalınlık yönü düzeltmesi:** `_kalin_yon` yüz içinden 9 nokta oylar; v9'da kapı paneli dışa 3 mm kalınlaşıyordu (derzde basamak).
- **Ön teker kanatçığı** (ön tamponda, x 94–126) + arka kanatçık y 98–420 (Madde 46b tam örtme).
- **İç çamurluk R 324** (Madde 48b ≥10 mm; ölçülen 14,5), kabuk iç yüzünden 3 mm içeride, şase borularına çentikli; arka ön kenar x≥2170.
- Kapı kolları kapının kendi yüzeyine oturur; valans gövde dışında; difüzör kanatçıkları arka panele oturur; ön sinyal far camının önünde; acil durdurma tampona oturur; silecek kolu camın bombesini izler, motoru kaput dışında.
- Montaj (`src/arac_v10.py`): bağlantılar gerçek kabuk/şase yüzeyine; montaj braketleri; uydurma kuralları. Kontrol sonuçları: `DEVIR/13`.

## v9 (7 Ara; Hesap B) — v8'den farkları
Kapsam ve kararlar: `DEVIR/12_V9_KABUK_TASARIM_NOTU.md`. Blender: `tasarim/gt3d/gt_kabuk_v9.py` (render `render/v9/`). CAD: `src/gt_kabuk_cad.py` (v8 yedeği `gt_kabuk_cad_v8_yedek.py`), montaj `src/arac_v9.py`, STEP `src/step_v9.py`, tam zincir `araclar/v9_zincir.sh`.
- **A direği** (gövde rengi mat karbon): ön cam önden `ON_CAM_ON` çokgeniyle sınırlı (taban ±497 → tepe ±345), x 1000–1040 sabit **cowl şeridi**; kapı üst ön kenarı direğe oturur. v7/v8'de cam tam genişlikteydi (kapı sabit camla çakışıyordu).
- **Derz** 2,5 mm: kalıp bölümleri arası ve kapı çevresi.
- **Silecek** (46g/52b): tek kol, mil cowl'da (x 1020, z −150), motor + braket cowl altında.
- **Sinyaller** (50b–c, 50h): ön amber şerit far yuvasının dış ucunda; arka 8 pençe bıçağı amber (sıralı sinyal + dörtlü ikaz); ışık bandı kırmızı konum + fren.
- **Kapı kolu** (30c): gömme cep + altın kol dışta, çekme kolu içte.
- **İç çamurluk ×4**: r 312–314,5, kabuk iç yüzünde biter.
- **Arka teker kanatçığı** (46b): davlumbaz arkasında, gövde dışında ±597'ye uzanan ince dikey kanat (y 95–395).
- **Kapı eşiği** 150 → 100 (46d şablonu), **kabuk alt sınırı** y −50 (45g: yerden 114 mm), valans 3 mm kabuk.
- **Bagaj paneli** (46h): arka cam aletsiz sökülür; 4 çeyrek tur kelebek mandal, yuvaları şasenin üst arka borularına kelepçeli.
- Tavan ön Dzus bağlantısı ön camdan A direğine alındı.

## v8 (6 Ara; Hesap A) — v7'den farkları
- Blender **v8b** onaylı ("şuana kadarki en oturaklısı"). CAD: `src/gt_kabuk_cad.py` (arka blok yeniden yazıldı), montaj `src/arac_v8.py`, STEP `export/vaccino_v8/` (iki dosya: mekanik + kabuk). v7 kabuk yedeği: `src/gt_kabuk_cad_v7_yedek.py`.
- Ölçü: 3250 × 1232 × 1210 (aynalar dahil); kabuk genişliği 1219.
- **Ön ve yan v7 ile aynı.** Arka değişti:
  - Ducktail altında **oval koyu maske**; maskenin üst kenarında tam genişlik **ışık bandı** (köşelerden yana döner).
  - Bandın iki ucunda **4'er bıçaklı "aslan pençesi" stop** (toplam 8).
  - Maskenin alt kenarında **altın çizgi**, ortada 1 mm kabartma **VACCINO** yazısı (altın).
  - Maskenin altında dışarı taşan **ayrı arka tampon** (3 mm karbon, kuyruğa cıvatalı): gömme plaka (≈540×113), sağ omuzda acil durdurma butonu.
  - Valans ve **4 kanatçıklı difüzör içeri çekildi** (v8a'da fazla dışarıdaydı).
- STEP'te ofset yüzlü kabuk parçaları **dış yüzey + kenar şeridi** (3 mm et yok); et kalınlığı Konya'da verilecek.
- v8 açıkları: tam montaj çakışma kontrolü yapılmadı; `sim_v7/meshes/kabuk.stl` hâlâ v7; Madde 50 işlev ataması (aşağıda) yok.
- **Madde 50 önerisi (6 Ara, Hesap B, kaptan onayı bekliyor):** Işık bandı = arka konum + fren lambası (50i bütün yüzeyi kaplayan aydınlatmaya izin veriyor); pençe bıçakları = sıralı (kayan) arka yön göstergesi + dörtlü ikaz (50c, 50h). Önde pençe farların içine yön göstergesi segmenti (50b). Bütün lamba dış kenarları araç kenarından ≤300 mm (50g) ✓ görünüyor, CAD'de ölçülmeli.

## Onaylı tasarım dili (değiştirmeden önce kaptana sorun)
- **Ön (A):**
  - Keskin uzun kaput.
  - Dışa alınmış **"pençe" farlar**.
  - **Jaguar XE esinli geniş ızgara:** Siyah gömme panel ve **5 yatay altın çıta**.
  - Köşelerde hava girişleri, alt splitter.
- **Yan:**
  - Uzun kaput ve geride oturan kabin, fastback çatı çizgisi.
  - Kapı derzleri; aynalar kamera (A direği dibinde).
  - Altın "kılıç" çizgisi: Blender v6 eskizinde kapalı (referans sadeliği için), CAD'de yok. İstenirse geri eklenecek.
- **Arka (v6b/v7, referans görselden; v8'de yukarıdaki gibi güncellendi):**
  - Cam evi B direğinden geriye doğru daralıyor (tumblehome). Kalçalar geniş ama **basamak yok**.
  - Fastback camı alçak, yatay bir **arka güverteye** (≈605 mm) iniyor; güverte **ducktail dudağıyla** bitiyor (≈620 mm).
  - Dudağın altında **koyu oyuk içinde tam genişlik kırmızı ışık bandı**. Uçları sivriliyor, köşelerden yana dönüyor. Bant gövde siluetinin dışına taşmıyor.
  - Gömme plaka (520×110). Plakanın sağ üstünde **kırmızı acil durdurma butonu** (Robotaksi).
  - Koyu alt valans, **4 kanatçıklı difüzör**.
- **Malzeme görünümü:** Mat karbon gövde (≈#1e2023), füme yarı saydam camlar, altın detaylar (#cbb98b).
- **Tavan:** Sensör tacı, Hesai JT128 LiDAR, turuncu otonom lamba bandı, ZED 2i.

### Reddedilenler (tekrar önermeyin)
- Damla/eco formu.
- Ufo gibi bombeli kabin.
- Kaputtan birden dikleşen cam.
- Çift arka cam.
- CR-Z düz Kamm arka ve şişkin spoiler.
- Çizgi şeklinde ya da "çıkartma gibi" duran stoplar.
- Kalçada basamak/kulak.
- Tekerleri içeride, yükseltilmiş/minibüs duruşu.
- Genişliği sınıra (≤5 mm pay) dayamak.

## Fiziksel sınırlar (tasarımı bunlar kısıtlıyor)
- **Genişlik ≤1300:** v7'de 1222. Kalçaları ~1280'e taşırmak mümkün ama payı 20 mm'ye indirir; kaptan genişlik payı istiyor.
- **Tavan yüksekliği:** Zeminden ~1116 mm. Sürücünün kaskı ve takla çemberi nedeniyle bundan alçağı şase değişikliği ister: daha yatık sürücü, alçak çember.
- **Şase düğümleri kabuğun içinde kalmalı** (≥5 mm hava; v7'de en az 10,2):
  - Arka üst düğüm (2680, 722, ±225).
  - Ana çember (2150, 885, ±250) ve (±505, 540).
  - Çatı (1560, 850, ±300), (1800, 892, ±300).
  - Yan borular z=±505.
- **Lastik dışı** z≈587, arka aks saplaması ≈611 (kırpıldı). Kabuk dış yüzü ±608–613.

## Güncel kabuğun tanımı (v7 = Blender v6b)
- **CAD:** `src/gt_kabuk_cad.py` (build123d). **Stil modeli:** `tasarim/gt3d/gt_kabuk_v6.py` (Blender). İkisi **aynı istasyon tablosunu** kullanıyor.
- **İstasyon tablosu** (mm; sütunlar: X, zb, Wsill, Wmax, zsh, Wbelt, zbelt, Wre, zre, ztop).
  - W = yarı genişlik. zb = alt, zsh = omuz, zbelt = bel, zre = tavan kenarı, ztop = tavan ortası yüksekliği.
  - Tablo okunduktan sonra şu düzeltmeler uygulanıyor:
    - Wbelt ve Wre ×0,973.
    - Wsill = min(×0,973, 560).
    - Wmax = min(×0,973, 600).
    - x 1300–2800 arasında Wbelt = min(·, 530).

```
[-110,55,380,470,250,440,272,340,288,302], [-82,-5,500,560,282,520,306,420,326,342], [0,-30,560,615,312,580,342,470,362,377],
[150,-45,585,643,362,612,386,498,400,410], [475,-45,590,648,440,622,456,505,441,446], [700,-45,585,646,450,608,470,480,460,468],
[900,-45,575,640,456,590,492,455,492,502], [1000,-45,570,635,460,576,522,470,562,562], [1200,-45,565,628,470,562,560,468,702,714],
[1450,-45,565,625,480,556,576,455,842,866], [1700,-45,565,625,490,556,590,445,902,932], [1900,-45,565,628,505,556,606,425,917,952],
[2150,-45,570,635,530,560,626,395,897,935], [2475,-45,585,640,575,560,652,385,832,858], [2750,-45,575,625,575,545,660,350,722,748],
[2900,-35,560,610,555,530,622,335,640,655], [2990,0,545,595,535,515,598,400,605,612], [3050,20,530,580,500,495,598,410,618,622],
[3090,80,500,550,450,470,560,340,575,582]
```

- **Kesit:** 13 noktalı yarım kesit (`kesit()`), periyodik spline (`tel()`), istasyonlar arası loft.
- **Kuyruk kapanışı:** CAD'de N-kenar doldurma yüzeyi (`kuyruk_yama`, 14 mm bombe), Blender'da küçülen halkalar.
- **Teker yuvaları:** x=475 ve 2475, y=115, R312; z ±430'dan dışarı kesilir. Taban açıklığı |z|<470, y<+6.
- **Kalıp parçaları:**
  - `kabuk_on_tampon` (x −200…130)
  - `kabuk_on_clamshell` (130…1000; kaput + çamurluklar)
  - `kabuk_kabin_ust` (1000…2250; A/B direkleri, cowl dahil)
  - `kabuk_kapi_sol/sag`
  - `kabuk_marspiyel_sol/sag`
  - `kabuk_arka_clamshell` (2250…2960; fastback camıyla)
  - `kabuk_arka_tampon` (2960 ve sonrası)
  - `arka_valans`
- **Takma parçalar:**
  - Camlar: `cam_on`, `cam_kapi_*`, `cam_arka_yan_*`, `cam_arka`
  - Ön: `izgara_insert` + `izgara_citasi_1..5` (altın), `far_*_insert`, `hava_girisi_*_insert`, `*_yuva_ceperi`, `burun_kapagi`
  - Arka: `isik_bandi_oyugu`, `isik_bandi`, `plaka_nisi_*`, `plaka`, `acil_durdurma_*`, `difuzor`, `difuzor_kanatcigi_1..4`
- **Et kalınlığı:** 3 mm karbon, her zaman **içe**. Camlar 4–5 mm.
- **Bağlantılar** (`src/arac_v7.py → baglantilar()`):
  - Şase düğümlerinden kabuk iç yüzüne Ø16×2 alüminyum destek ayağı + Ø24 ped (5 mm yapıştırma payı).
  - Dzus başları; tamponlarda **gizli** bağlantı (dışarıdan baş görünmüyor).
  - Ön clamshell 2 menteşe + 2 kilit, kapılar 2 menteşe + 1 kilit. Arka clamshell sökülebilir, 4 Dzus.

## Konya'ya devirde söylenecekler (kalıp öncesi)
- Bizim yüzeyimiz bir **stil loft'u**. Kalıp için **A-sınıfı (G2) yüzey** olarak yeniden örülmeli. STEP ölçülü referans olarak kullanılmalı.
- Ayrım çizgilerine 2–3 mm derz boşluğu ve flanş eklenmeli; kapı ve kaput iç takviyeleri tasarlanmalı.
- Silecek, kapı kolu, kilit mekanizması, far ve stop iç gövdeleri (LED modülleri) tasarlanmadı.
- v7'deki küçük temaslar giderilmeli: sensör tacı–tavan ≈8,6 cm³, valans–difüzör ≈4,3 cm³, tavan dzus pedleri ≈1,1 cm³, ışık bandı kenarı ≈0,9 cm³.

## Dosyalar
- **Güncel görseller:** `gorseller/v6b_*.png` (Blender, onaylı), `gorseller/v7_cad_*.png` (CAD), `gorseller/referans_arka_1.jpg` ve `referans_arka_2.webp`.
- **Eskizler:** `gorseller/eskiz_*.png`, `gorseller/gt_arka_v4_varyantlar.png`.
- **Blender dosyası:** `tasarim/gt3d/render/v6/vaccino_gt_v6.blend` (`Vaccino_Belgeler_Girdiler_Gorseller.zip`).
- **Yedekler:** `src/gt_kabuk_cad_v4_yedek.py`, `_v5kamm_yedek`, `_v6_147_yedek` (eski arka tasarımlar).
