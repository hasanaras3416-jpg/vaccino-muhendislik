# 14 — v11: kaptan kararları ve temsili parçalar için ürün adayları (12 Ara 2026, Hesap A)

> **12 Ara akşam: kaptan altı önerinin tamamını onayladı (A1–A3, B1–B3, önerilen seçenekler) ve CAD'e uygulandı → §F.** Ürün seçimi yapılmadı: karşılaştırmalı adaylar `DEVIR/15_URUN_ADAYLARI_v11.md`.
> Aşağıdaki A–E bölümleri karar öncesi seçenek notudur (kayıt için duruyor).
> Etiketler: [Ölçüm] CAD veya kinematikten ölçülen · [Hesap] el ya da betik hesabı · [VARSAYIM] · [Beyan] ekipten · [Ürün] katalog/dağıtıcı verisi.

## A. Onay bekleyen üç öneri (dış göz 12 Ara)

### A1. Madde 46h bagaj (500 × 400 × 200 mm, dışarıdan erişim, taban ve yan duvar)
**Durum [Ölçüm, v10]:** Kutu bu şasede yerine konup çıkarılamıyor. Arka cam açıklığı x 2259–2665 = 406 mm, yani 500 mm'den kısa. x≈2680, y≈722'deki üst arka çapraz boru (düğüm 33–35) yolu kesiyor. Bagaj tabanı ve yan duvarları modelde yok.

| Seçenek | Ne yapılır | Etki | Risk |
|---|---|---|---|
| **1. Sökülebilir boru (önerilen)** | Düğüm 33–35 borusu iki uçta cıvatalı flanşla sökülebilir olur. Flanş çifti 6061 6 mm, 2×M8 10.9 her uçta, boru uçlarında kaynaklı manşon. Bagaj tabanı 1 mm Al sac (taban borularına perçin), yan duvarlar 1 mm Al ya da 3 mm PP, bagaj camı (sökülebilir) erişim kapağı olur. | Şase geometrisi değişmez, kafes yük yolu boru takılıyken aynı kalır. +≈0,35 kg (flanşlar ve cıvatalar) [Hesap]. FEM yeniden koşulmalı: 3 g ve burulma senaryosu boru takılı, 1 g senaryosu boru takılı ve sökülü. | Cıvatalı bağlantıda burulma rijitliği düşer (≈%2–5 [VARSAYIM]). Teknik kontrolde borunun takılı olduğu gösterilmeli. Yarış öncesi tork kontrol listesine girer. |
| 2. Boruyu geri/aşağı taşı | Boru x≈2800'e ya da y≈600'e kaydırılır, düğümler yeniden kurulur. | Kalıcı çözüm, sökülebilir parça yok. | Arka kafes ve kabuk bağlantıları (Dzus) değişir. Arka clamshell ayakları ve FEM yeniden yapılır. Kaynak fikstürü değişir. Takvim riski yüksek. |
| 3. Bagajı başka yere al | Bagaj sürücü arkasına (bölme sacının önüne) ya da burun bölmesine taşınır. | Şase değişmez. | Burunda kremayer, MC2 ve mekik valf var, hacim yok [Ölçüm, v10 yerleşimi]. Sürücü arkası akü ve BMS bölgesi. "Dışarıdan kolay erişim" şartı zorlaşır. Önerilmez. |

**Öneri:** Seçenek 1. **Şase kaynağından önce** karar verilmeli, çünkü manşonlar kaynakta konuyor. Onay gelince yapılacaklar: CAD (flanş, manşon, taban, yan duvar), FEM'i (1 g, 3 g, burulma, 700 N çatı) boru takılı ve sökülü iki hâlde koşmak, v4 ile karşılaştırmak, 46h'yi kutu modeliyle ölçmek.

### A2. Kemer kulakları
**Durum [Hesap, `out/baglanti_hesap_v10.json`]:** 29d şartı (her yönde 200 N) için SF 30 ✓. Kural dışı mühendislik yükü olarak 10 kN alınırsa (motor sporlarındaki mertebe) tek 5 mm 6061 kulakta SF 0,6.

| Seçenek | Kütle (4 kulak) | SF @10 kN [Hesap, aynı kesit varsayımı] | Not |
|---|---|---|---|
| **a. 6 mm 6061-T6 kulak + 3 mm takviye levhası (önerilen)** | ≈+0,12 kg | ≈1,1–1,3 | Mevcut kaynak yöntemi ve malzeme aynı kalır. Takviye levhası boruyu sarar, kaynak dikişi uzar. Kaynak sonrası T6 kaybı (HAZ ≈%40 dayanım düşüşü) hesaba katıldı. |
| b. Çelik kulak (S355, 4 mm), boruya cıvatalı kelepçe | ≈+0,25 kg | ≈2 | Al boruya çelik kaynak yapılamaz, kelepçe gerekir. Kelepçe kayması ayrıca kontrol edilmeli. |
| c. Olduğu gibi bırak | 0 | 0,6 | Kural sağlanıyor ama çarpışma senaryosunda kulak kopar. Önerilmez. |

**Öneri:** a. Hesaptaki kulak ölçüleri [VARSAYIM]. Onaydan sonra kulak CAD'i ve kesin hesap yapılacak.

### A3. Kabuk laminatı ve kütle
**Durum [Ölçüm alan 8,9 m², `out/kabuk_kutle_v9.json`]:** 3 mm monolitik 46,2 kg, sandviç ≈33,0 kg. Kütle tablosundaki 20 kg geçersiz.

| Seçenek | Kabuk kütlesi | Araç (sürücüsüz) [Hesap, `out/kutle_v11.json`] | Not |
|---|---|---|---|
| **Sandviç: büyük paneller 2×0,6 mm karbon + 4 mm köpük, diğerleri 3 mm (önerilen)** | ≈33 kg | bkz. §C | Kalıp sayısı aynı. Köpük kesimi ve vakum torbası ek iş. Panel rijitliği monolitikten yüksek. |
| 3 mm monolitik | 46,2 kg | bkz. §C | Basit üretim, ağır. Mileage puanını doğrudan düşürür. |
| 2 mm monolitik + kaburga | ≈32 kg [VARSAYIM] | — | Kaburgalar ayrı kalıp ister. Konya ile konuşulmalı. |

**Öneri:** Sandviç. Kesin değer Konya'nın laminat planıyla belirlenir. 18–20 kg hedefi bu yüzey alanıyla gerçekçi değil (alt sınır ≈22 kg).

## B. v11 turunda bulunan yeni kararlar (kaptan)

### B1. Rot gözü konumu: bump steer ve rot başı açısı [Ölçüm, `out/mafsal_aci_v11.json`, `out/kose_tarama_v11.json`]
- v5 kinematiğinde rot noktası TRo (y 100) alınmış, bump steer ≈0,001°. CAD'de ise rot başı gözü TRo'nun **13 mm altında** (y 87). Gerçek geometride ±25 mm yaylanmada toe **±0,6°** değişiyor (ön ve arka). Hedef ≤0,15° [VARSAYIM].
- Ön köşede rot başı gövdesi porya koluna yaslı modellenmiş. Tam dönüşte ve +25 mm yaylanmada 10,4° eğimle gövde kenarı kola değiyor (80 mm³). SIKAC 10 M iç bileziği gövdeden yan başına yalnız 1,25 mm taşar.

| Seçenek | Bump steer ±25 mm [Hesap] | Etki |
|---|---|---|
| **a. Rot gözünü TRo'ya taşı, kol altında ve üstünde yüksek açılı ara burç (çift kesme) (önerilen)** | ±0,001° | Porya direksiyon kolu ve arka porya toe kolu yeniden şekillenir (CNC programı değişir). Ara burç ≥2,5 mm. |
| b. İç noktayı (kremayer / arka toe kulağı) 13 mm indir | ±0,07° | Kremayer braketi ve arka toe kulağı değişir, porya değişmez. Ara burç gene gerekli. |
| c. Olduğu gibi | ±0,6° | Önerilmez: ADC'de düz gidiş ve otonom kontrol için sapma kaynağı. |

### B2. Coilover gözü eğimi [Ölçüm, `out/mafsal_aci_v11.json`]
Coilover yan görünüşte eğik, göz cıvataları ise x ekseninde. Bu yüzden göz yatağında **statik** eğim var: önde 6°, arkada **17°**. Coilover ürünü seçilmedi. Yaygın küresel gözlü amortisörlerin buna izin verdiği doğrulanmadı.
- **Öneri:** Üst braket ve alt kulak cıvatalarını coilover eksenine dik yap. Gereken eğim önde 0,5°, arkada 1,4°'ye iner. Değişiklik yalnız braket ve kulak plakalarında, kinematik değişmez.
- Alternatif: Ürün seçerken göz eğim şartı ≥17° (arka). Bu, rod-end üst gözlü amortisör demek.


### B3. Ön alt salıncak boru kesiti [Ölçüm FEA, `out/fea_v11/ozet.json`]
3 g çukur + 0,8 g fren birlikte (monolitik kabuklu kütle) yükünde ön alt salıncakta Ø25×2,5 E355 boru ve amortisör kulağı çevresi
SF 1,4–1,8. Hedef 2. Sorun v11 yuvasında değil (yuva SF 4,4), v10'dan gelen boru kesiti ve kulak taban plakasının keskin köşesinde.
(Not: v8–v10 CAD'inde bu salıncak modelden düşmüştü, ayrıntı `DEVIR/13_URETIM_HAZIRLIK_v11.md` §1. Bu yüzden ilk kez katı FEA ile görüldü.)

| Seçenek | Etki | Kütle |
|---|---|---|
| **a. Alt salıncak boruları Ø25×3 + kulak taban plakası köşelerine R5, sürekli dikiş (önerilen)** | SF ≈1,9–2,1 [Hesap: kesit modülü ×1,15; köşe tekilliği kalkar] → onaydan sonra FEA ile doğrulanacak | +≈0,15 kg/salıncak |
| b. Kulak bölgesine 3 mm takviye sargı levhası | Kulak çevresi düzelir, boru gövdesi (SF 1,58) aynı kalır | +≈0,05 kg |
| c. Olduğu gibi | 3 g + 0,8 g aşırı yükte akma riski (kalıcı şekil değişimi, kırılma değil) | 0 |

## C. Kütle ve ağırlık merkezi (v11) → `out/kutle_v11.json`, ayrıntı §C tablo `DEVIR/13_URETIM_HAZIRLIK_v11.md`

## D. Temsili parçalar: ürün adayları ve ölçüm talimatları
> **Ürün seçilmeden kesin çizim yok.** Model ölçüleri [VARSAYIM] kalır. Fiyat ve stok bu turda doğrulanmadı.

| Parça | Model şimdi | Aday 1 | Aday 2 | Aday 3 / ölçüm | Karar için gereken |
|---|---|---|---|---|---|
| **Fren kaliperi** (×4) | `kaliper_zarfi` kutu | Wilwood PS-1 (2 pistonlu, 1,00" ya da 1,12", disk 0,19" ≈4,8 mm, 10×1,25 bağlantı) [Ürün: katalog] | Wilwood billet go-kart kaliperi (2 piston, 1,00", disk 0,18–0,19") [Ürün] | Ticari kart kaliperleri (CRG / OTK) | Bizim disk Ø160×3,5. Adayların hepsi ≈4,8 mm disk istiyor, disk 4,8 mm'ye çıkarılabilir (51c ≥3 mm). Kaliperin min. disk çapı Ø160 ile uyumlu olmalı. Porya kaliper kulağı delikleri ürüne göre çizilecek. |
| **Fren diski** (×4) | Ø160×3,5, 4×M5 r30 | Ticari kart diski (Ø160–180, 4,8 mm) | — | — | 51c ticari disk zorunlu. Delik çemberi ürüne göre: disk taşıyıcı CNC'den önce. |
| **Ana silindir MC1** (pedal, tandem) | `fren_ana_silindir_1_pedal` | Wilwood tandem compact, 7/8" (en küçük tandem çap) [Ürün: katalog] | Tilton / AP Racing tandem (CP2623 tipi) | — | 51e: en fazla 2 ana silindir, bu yüzden MC1 ve MC2 tandem olmalı (iki tek silindir + balans çubuğu + MC2 = 3, kural dışı). Pedal oranı 7/8" çapa göre yeniden hesaplanmalı (≈53 bar ön). |
| **Motorlu ana silindir MC2** | `motorlu_MC2` kutu | MC1 ile aynı tandem + bilyeli vidalı lineer aktüatör (≥1,5 kN, ≤0,2 s strok) | Ticari elektro-hidrolik fren aktüatörü (otonom kart / FSD setleri) | — | Organizatör cevabı (§E) gelmeden satın alınmamalı. |
| **Mekik valf** (×2, ön/arka devre) | `fren_mekik_valf_blogu` | Endüstriyel hidrolik mekik valf kartuşu, EPDM conta (DOT 4 uyumu) | Tarım/iş makinesi çift pedal fren eşitleme valfi | — | Şartlar: DOT 4 uyumlu conta (EPDM; NBR olmaz), ≥100 bar, düşük açma basıncı, sıfır iç kaçak. 51c'nin bunu "piyasada satılan fren parçası" sayıp saymadığı organizatöre soruluyor (§E). |
| **Elektronik kutuları** (BMS, kontaktör, ADC, ışık/korna) | Temsili kutular + braket | BMS: JK BMS (LFP, 16S'e kadar, aktif dengeleme) | BMS: Daly Smart LFP 16S | Orion BMS Jr (pahalı, otomotiv) | Hücre kimyası ve S sayısı teyidi (`08` madde 5). Kutu ölçüleri ürün gelince kumpasla alınıp braket yeniden çizilir. Joulemetre organizatörce verilir (Bölüm I, 379), yeri ve kablo boyu onların ölçüsüne göre. |
| **Direksiyon kremayeri** | Ø44 gövde, ±47 mm strok | Kart/FSAE kremayeri (≈±50 mm strok, merkezden çıkışlı) | Kendi üretim (pinyon + kremayer dişli, ticari dişli seti) | — | Strok ≥±54 mm gerekli (ön sol için iç teker 23,6° yön, `out/mafsal_aci_v11.json`: −54,2…+47,6 mm). İç rot mafsalı eksenel bilyeli: ≥11,2° sapma. |
| **Menteşe / kilit / Dzus** | Kutular | Menteşe: paslanmaz piyano menteşesi ya da gizli yarış menteşesi | Kilit: Southco itme-çevir mandal (30c tek hareketle iç/dış) | Dzus: ¼-tur yarış bağlantı elemanları (Ø11 başlı) | Ürün kataloğu ölçüsüyle ayak/ped yeniden çizilir. 30c iç ve dış tek hareket şartını sağlayan kilit seçilmeli. |
| **Motor asma delik çemberi (PCD62)** | 4×M8, PCD62 [VARSAYIM] | — | — | **Ölçüm talimatı:** (1) Motor flanşındaki 4 deliğin karşılıklı iki çifti arasındaki merkez uzaklığını kumpasla ölç (delik kenarından kenara + bir delik çapı). (2) Diyagonal ölçüm = PCD. (3) Delik çapı ve diş (M8 mi M6 mı) kontrol. (4) Merkezleme çapı (pilot) ölç. (5) Fotoğraf ve ölçüleri `girdiler/motor_olcu/` klasörüne koy. | **Asma plakası PCD ölçülmeden kesilmeyecek** (`cizim/asma_plaka_*.dxf` taslaktır). |

## E. Organizatöre soru (taslak, GÖNDERİLMEDİ) → `pr/organizator_soru_mekik_valf_TASLAK.md`


## F. Kaptan onayı (12 Ara akşam) ve uygulama sonuçları
| Karar | Uygulama (dosya) | Sonuç |
|---|---|---|
| **A1** 46h sökülebilir boru | `src/bagaj_46h.py`, `src/arac_v11.py`: B066 (düğüm 33–35, **devrilme barı değil**, o x 2150'de) iki uçta kaynaklı manşon + Ø64×6 flanş, 2×M8 10.9/uç; sökülür boru + flanşlar. Bagaj kabı 1 mm Al (taban + 4 duvar, y 695'e kadar), ayaklar B074/B088'e. | Madde 46h metni **500 uzunluk × 400 yükseklik × 200 genişlik**. Voksel araması (`araclar/bagaj_46h_ara.py`) [Ölçüm, mesh 5 mm]: boru takılıyken içeride yer yok; sökülünce x 2265–2765, y 320–720, z ±100 boş ve yukarı yol açık. FEM (`src/fem_46h.py`, `out/fem_46h.json`) [Hesap]: sökülü hâlde burulma 706 → 667 N·m/° (−%5,5), 3 g SF 1,31 → 1,32, çatı 700 N SF 1,70 → 1,68; takılı hâl v4 ile aynı (flanş rijit kabul). Kural kontrolü: zincir sonucu `out/mesh_kural_v11.json`. |
| **A2** kemer kulakları | `src/kemer.py`: 6 mm 6061-T6, üstü R20, Ø11 delik, 3 mm takviye levhası (boruyu saran yarım kabuk, 60 mm). | Eski bel kulağında delik plaka kenarını taşıyordu (merkez y 21, plaka y 26), düzeltildi; kemer ankrajı yeni deliğe taşındı. El hesabı `out/kemer_kulagi_v11.json` [Hesap, HAZ akma 103 / kopma 165 MPa]: 10 kN'de SF akma 1,02, kopma 1,63 (eski 0,6); kural 200 N SF 51. Omuz kemerleri D8'e sarılı (kulak yok). |
| **A3** sandviç kabuk | Kütle tablosunda sandviç senaryosu esas alınır (`out/kutle_v11.json`): sürücüsüz 165,2 kg, 45h ✓. | Kabuk CAD'i değişmedi (laminat planı Konya'nın). Kesin kütle laminat planından sonra. |
| **B1** rot başı çift kesme | `src/gobek.py` (`ROT_CATAL`, `y_levha`), `src/suspansiyon_cad.py` (`rot_basi`, `rot_burc_civata`), `src/on_kose_v11.py`: rot gözü TRo'da, porya kolunda 8 mm iki plaka / 28 mm aralık, konik yüksek açılı ara burçlar, küresel iç bilezik; ön ve arka. | Bump steer ±0,6° → **±0,001°** (ön ve arka). Rot dış eğim ön 10,6°, arka 8,1° (SIKAC 13° [VARSAYIM]). Kremayer stroku ihtiyacı −55…+48 mm, iç rot mafsalı ≥13,2°. Köşe taraması (110 poz): porya–rot teması (80 mm³) kalktı; tek iz: tam dönüş + −25 mm'de burç–rot 1,1 mm³ (ağ düzeyi). |
| **B2** coilover cıvatası coilover'a dik | `src/suspansiyon_cad.py` (`goz_ekseni`, `x_den_e`): coilover gözleri, salıncak alt kulakları, üst braket kulakları ve cıvatalar ön ve arkada döndürüldü. | Statik göz eğimi ön 6,1° → 0,4–0,5°, arka 17,1° → 1,2–1,4°. Kinematik değişmedi. |
| **B3** ön alt salıncak Ø25×3 + R5 → **Ø25×3,5** (kaptan, 12 Ara akşam: seçenek a) | `src/suspansiyon_cad.py`: ön alt bacaklar Ø25×3,5, kulak taban plakası köşeleri R5. | FEA (`out/fea_v11/ozet.json`, aynı yük, ağ ≈4 mm): Ø25×3'te boru SF 1,84 (hedef 2 tutmadı) → **Ø25×3,5'te boru SF 2,29 ✓**, kulak çevresi 1,8–2,0. Taban plakası–boru birleşimi SF ≈1,6 (düz plaka yuvarlak boruda çizgi teması; kaynak dikişi modelde yok) → paftada a4 sürekli köşe dikişi, uç taşlama, penetrant. Tepe 645 MPa keskin kenarda (tekillik). Kütle +0,43 kg (iki salıncak). |
