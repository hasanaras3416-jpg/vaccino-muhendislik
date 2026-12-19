# KRONOLOJİ — ana oturumda neler oldu (30 Kas – 5 Ara 2026)

**30 Kasım:**
- Proje bu oturuma taşındı. Girdiler:
  - `Vaccino_TUM_Mekanik_Kararlar.md`
  - İlk şase STEP'i
  - Shell Eco-marathon 2027 Bölüm I ve IV şartnameleri (Türkçe)
- **Profil düzeltmesi:** Ø30×2 boru, 6061-T6 (kare değil). Taban sacı 1 mm alüminyum. Koltuk alttan alüminyum desteklerle bağlanacak.
- **Kaptanın isteği:** Bütün testler kesin olsun, şartname kesin uygulansın, bagaj hacmi ve arka dingil doğrulansın.
- Şase analizi v3.1 yapıldı (FEM, PyNite doğrulaması, katı FEA ile düğüm kontrolü).

**1 Aralık:**
- Dingil (2000) ve iz (1010) onaylandı.
- B paketi (+2 kg) "B planı" olarak tutuldu; TEMEL ve B karşılaştırma dokümanı hazırlandı.
- **Süspansiyon v1:** Çift salıncak, kamber/kaster, coilover seçimi (DNM).
- **Tahrik:** Motor alındı (48 V, 1 kW, Ø20 aks ağzı); ölçüler bekleniyor.
- **Göbek öne alındı.** 16" teker, hafif jant istendi; lastik Michelin SEM. Önce telli jant düşünüldü; Ackermann sorunu yüzünden 5 kollu CNC merkeze geçildi. Göbek CNC'de işlenecek.

**2 Aralık:**
- **Motor ölçüleri** (a=12,2, b=6,8, c=12,5, e=9,8, f=11,4 cm) ve tahrik planı.
- **SEM-G4 mekanik verisi** (MECHANICAL.md) geldi.
- **Kapı:** Kabin yan destekleri kapıyı engelliyordu → D6 kaldırıldı, D16 eklendi, menteşe x=1150.
- Alt takım animasyonu.
- **Simülasyon modeli:** URDF ve MuJoCo.
- Ekibin 174 cm sürücü modeli eklendi; oturma basıncı hesaplandı.
- PDF mekanik rapor hazırlandı.
- Koltuk modeli istendi; çakışmalar temizlendi; malzemeler netleştirildi.
- Parça kütüphanesi zip (her parça ayrı).
- Göbek CNC paketi.
- Renksiz profesyonel STEP. Yönetim sunumu için "profesyonel otomotiv ekibi" kalitesi istendi.
- **Diğer düzeltmeler:**
  - Çeki kancası (46j).
  - Ön darbe emici incelendi ve kaldırıldı (gerekmiyor).
  - Direksiyon milinin boşta kalan ucu bağlandı; boşta parça taraması yapıldı.
  - 5 noktalı kemer ve yarış koltuğu.
- **Kinematik:** Direksiyon × süspansiyon kontrolü, dönüş animasyonu. RViz/ROS2 ve MuJoCo sürüş paketi. Arka aksın "titreme" sorunu düzeltildi.
- Gece: Dış gözle (tasarımcı + mühendis) bütün mimari incelendi (`Dis_Goz_Inceleme.md`).

**3 Aralık:**
- **Fren:** Kaptanın "ABS pompası" fikri kurala aykırı bulundu. Pedal MC1 + motorlu MC2 + mekik valf mimarisine geçildi; kaptan beğendi.
- **Akü:** 15s3p HDA 32700 (önce 60 V sınırı tartışıldı, LFP varsayımıyla uygun bulundu).
- Elektrik mimarisi v0 → v1.
- **Elektronik rapor:** Cilt 2, ekipten bilgi talebi.
- **Yönetim yorumu:** "Şase köşeleri sert" → Plan B yuvarlatılmış şase alternatifi çizildi; mühendislik önceliği korundu.
- **Şase üretimi:** Malzeme miktarı ve kaynak (MIG/TIG ya da dış atölye) değerlendirildi.
- **Web sitesi yenilendi** (vaccino-showcase):
  - Gerçek CAD aracı eklendi.
  - Teker ekseni düzeltildi, hub motor kaldırıldı, Sürücü Stüdyosu yenilendi.
  - Fren hattı taban altına alındı.
  - Ekipman önerileri, elektrik akışı, kinematik animasyonlar.
  - Wrapped tarzı yarışma kartları.
- **3B baskı:** Şase minyatürü basıldı (ince borular koptu). Süspansiyon, teker, taban ve sürücülü yeni minyatür STL'leri hazırlandı.
- SEM-G4 belgeleri, takım logosu geldi; kaptan adı rapora eklendi.

**4 Aralık:**
- **Site:** Direksiyon yönü düzeltildi; logolar kartı kaplıyor (PR #8).
- **Robotaksi 2027 TYF + KTR**, yarışma şablonları ve takımın 2026 raporlarına dayanarak yazıldı.
- **Görsellik gecesi:**
  - Taban tam sac kaplandı.
  - Bölme sacı boru çakışması giderildi.
  - Gerçekçi koltuk arandı; kaptanın Drive'ındaki iki model incelendi, **PFD seçildi**.
- **Dış kabuk:**
  - K1/K2 "oyuncak, ön çirkin" bulundu.
  - Referanslarla GT yönüne geçildi; çok kalıplı karbon kabuk hedefi konuldu.
  - 2B eskizler: ön A + Jaguar XE ızgara, pençe farlar.
  - Blender 3B v1–v4: Tekerler dışa alındı (minibüs görüntüsü kalktı).
  - Şase v4: Kabin kafesi kabuğa uyduruldu, FEM geçti.
- **Gece:** "Bütünleşik, bağlantı noktalı, çok parçalı kabuklu araç STEP'i tek seferde" istendi → **v4 STEP**.

**5 Aralık:**
- **"Arka düşünülmeli, genişlik sınırına çok yakınız"** → v5:
  - İz 1080, salıncaklar yeniden çözüldü.
  - Genişlik 1242.
  - Şase–kabuk boşlukları ≥10 mm.
  - Kalınlık yönü hatası ve taban şeridi hatası düzeltildi.
  - CR-Z Kamm arka denendi.
- **"CR-Z'den çık, spoiler çirkin, 147'den esinlen"** → v6 yuvarlak arka, genişlik 1222.
- **Kaptanın kararı:** "Önce çizim, en son CAD" (token ve zaman).
  - 2B arka varyantlar A/B/C.
  - Blender v5 (B).
  - Kaptanın referans görseli → Blender v6.
  - Kalça basamağı düzeltildi → **v6b onaylandı**.
- **"Hadi CAD'e aktaralım"** → **v7 STEP** (478 parça, 3232×1222×1210). "Eline sağlık, gayet güzel."
- Kaptan görevleri ayrı sohbetlere bölmeye ve ikinci Pro hesap almaya karar verdi → bu devir paketi hazırlandı.

## 6 Aralık 2026
- `vaccino-muhendislik` private GitHub deposu kuruldu. Üç devir zip'inin tamamı (devir paketi, kod ve hesaplar, belgeler/girdiler/görseller) depoya kondu. Çakışan dosya yoktu.
- `CLAUDE.md` eklendi. İki Claude hesabı artık bu depo üzerinden dönüşümlü çalışacak.
- Depoda olmayanlar: v7 tam STEP (212 MB), `fea/`, `teslim/`.
- (Hesap B, ikinci oturum) Kaptan yeni ortak sohbeti başlattı: depoyu ve showcase'i baştan incele, dış gözle analiz yap. Bütün DEVIR belgeleri, şartname (Bölüm I ve IV metin taraması) ve showcase PR #9 incelendi.
- **Bulgu:** Showcase'te kabuk **v8**, **sim v7** paketi ve yazılım ekibinin durumu var; bu depoda yok. Her Claude oturumu ayrı `claude/...` dalına yazdığı için iki hesabın birbirini görmesi için main'e birleştirme kuralı gerekiyor (kaptan kararı bekliyor).
- `11_DIS_GOZ_ANALIZ.md` yazıldı; `08`, `00`, `06` güncellendi (`08`'deki silecek maddesi 46 → 52 düzeltildi).
- Kaptan kararları: (1) İki hesap doğrudan `main`'e push eder. (2) Tek kaynak bu depo; sitedeki eski kararlar esas alınmaz. (3) v8 kabuk diğer hesapta CAD'de, teslimden sonra depoya eklenip analiz edilecek. (4) Yazılım ekibi 2 günde bir rapor veriyor; anlık durum için ayrı repo önerilecek. (5) Mekanikte kalan testler ve kararlar birlikte incelenecek.

## 6 Aralık 2026 (Hesap A, ana oturum: "6 Aralık görevleri")
- **v8 tasarım** (Blender v8b, kaptan: "şuana kadarki en oturaklısı"; yalnız difüzör fazla dışarıdaydı → içeri çekildi, maske oval) CAD'e aktarıldı: `src/gt_kabuk_cad.py` arka blok yeniden yazıldı, `src/arac_v8.py`. Ölçü 3250 × 1232 × 1210 mm (aynalar dahil; kabuk 1219).
- **STEP dersi:** B-spline dönüşümü (`nurbsla`) motor önbelleğine alınamıyor → `cad model export` reddediyor; build123d `export_step` ise 16 GB'ı aşıyor, dönüştürülmüş bazı parçalar 1,4 GB tutuyor; `BSplineRestriction` geometriyi bozuyor. Çözüm: mekanik ayrı model (`--mekanik`, 105 MB) + kabuk `VACCINO_KABUK_YUZEY=1` ile (ofset yüzlü parçalar dış yüzey olarak, 74 MB). İkisinde de OFFSET_SURFACE = 0. `export/vaccino_v8/Vaccino_v8_STEP.zip`.
- **Minyatür:** `src/minyatur_v8.py` → `export/minyatur_v8/` (1:13 tek parça, 1:10 bölünmüş; kabuk–şase–teker çakışması 0).
- **Sezon durum raporu** (idareye): `araclar/rapor_sezon.py` → `rapor/sezon/` (18 sayfa).
- **PR/sponsorluk** taslakları + firma araştırması: `pr/` (gönderilmedi).
- **sim_v7:** `govde.stl` 339k üçgen MuJoCo'nun 200k sınırını aşıyordu → seyreltildi; `sim_v7/test_mujoco.py` geçti (R≈5,45 m, 15 km/sa'dan 3,04 m'de duruş).
- **Showcase PR #9:** yazılım bölümü (6 sekme + yol haritası), v8 galerisi, ölçüler. Birleştirme kaptanda (oturum izni yok).
- Kalan: v8 çakışma kontrolü, sim kabuk meshi v8, kabuk kütle/laminat analizi.
- (Hesap B, akşam) Hesap A'nın v8 teslimi incelendi (`d3c34f8`). Belgelerde eksik kalanlar tamamlandı: `04`'e v8 bölümü ve Madde 50 lamba işlev önerisi (band = konum+fren, pençeler = sıralı sinyal + dörtlü ikaz, önde farda sinyal; kaptan onayı bekliyor), `07`'ye STEP ve MuJoCo dersleri, `11`'de K1/K2 kapandı. Sıradaki: kabuk analizi (gerçek alan/kütle, laminat önerisi, Madde 50/30/52).
- (7 Ara, Hesap B) Kaptan v8 CAD görsellerinde A direği olmadığını fark etti. Neden: ön cam bölgesi tam genişlikte tanımlı (Blender ve CAD), v7'den beri. `08`'e yazıldı; Blender'da A direği denemesi önerildi, kaptan onayı bekleniyor.

## 7 Aralık 2026
- (Hesap B) Kaptan: "kabuk tasarımı hakkında not çıkar, Blender'da yeni kabuk, sonra CAD; v9 çok daha kapsamlı olsun."
- `DEVIR/12_V9_KABUK_TASARIM_NOTU.md` yazıldı (T1–T5 tasarım değişiklikleri; kural: 28a, 30c, 45, 46b/d/h/i/j, 50, 52, IV-412d; üretim: derz/flanş, iç takviye, liner, LED cepleri; kütle hedefi kabuk+cam ≤18 kg; kabul ölçütleri).
- Bu oturumda `cad` kurulu değildi → `uv tool install --force cad` (0.11.23). Blender render ~20 s (hızlı) / ~1 dk (tam).
- Blender v9 eskizi: `tasarim/gt3d/gt_kabuk_v9.py`. A direği yan + ön izdüşüm çıkartmasıyla yapıldı (ders: yan izdüşümün üst sınırı x<1660'ta tavan kenarının altında kalmalı, yoksa ön camın tepesini kaplıyor). Argümanlar: `siyahdirek`, `sinyal`. Render'lar `render/v9/`. Kaptan onayı bekleniyor.
- (7 Ara, Hesap A) **Sezon Planlama Raporu** (kaptan: "Alman strateji planı gibi, her başlıkta özet + detaylı, çok fotoğraf"): `araclar/rapor_plan.py` + `araclar/rapor_plan_sekil.py` → `rapor/plan/Vaccino_Sezon_Planlama_Raporu.pdf` (33 sayfa). İçerik: 7 kalite kapısı (G1 21 Ara … G7 10 May, [Plan]), Gantt, RACI, V-modeli, mekanik hesap özetleri (şase, süspansiyon v5 yay/frekans, direksiyon, göbek, fren, tahrik, sürücü bölmesi, kabuk v9), elektronik (akü, güç bütçesi, menzil, SEM-G4 bring-up), yazılım (modüller, 9 sprint, video planı), test matrisi, tedarik/bütçe, risk matrisi, muayene listesi. Yeni hesap: köşe yaylanan kütlesi ön ≈39,8 / arka ≈53,2 kg → f ≈2,3 Hz; menzil Mileage ≈88 / ADC ≈70 km [VARSAYIM seyir gücü].
- Aynı gün: `elektrik/arduino_gaz_testi/` (analog gazlı sürücü içindir). Not: SEM-G4 gazı UART DRIVE paketiyle alıyor; telemetri için `sem_proto.h` gerekli (paketteki kaynak kod zip'i boş) → kaptandan istenecek.
- (7 Ara, Hesap B, öğleden sonra) **CAD v9 ilk tur:** kabuk 70 parça, tam montaj 511 parça (3250 × 1210 × 1232) derlendi; görüntüler `export/vaccino_v9/goruntu/`.
  - Bu konteyner 16 GB ve sık yeniden başlıyor; `cad` sunucusu varsayılan 4 GB sınırla geliyor. Başlatırken: `CAD_ENGINE_MEMORY_MB=13000 CAD_ENGINE_WORKER_RSS_MB=12000 CAD_ENGINE_WORKER_CEILING_MB=12500 CAD_ENGINE_CHECK_RSS_MB=12000 CAD_ENGINE_WORKERS=1 cad server start`.
  - Tam montaj `cad model interference` 16 GB'a sığmıyor (işletim sistemi öldürdü) → hedefli çakışma betiği `src/cakisma_v9.py` (yeniden başlamada yarıda kaldı, tekrar koşulacak).
  - `src/kontrol_v9.py` ilk koşu bulguları (`out/kural_kontrol_v9.json`; 45 genişlik ve yerden yükseklik değerleri betik hatasıyla yanlıştı — PFD koltuk alt gövdeleri yerel koordinatta okundu; düzeltildi, tekrar koşulacak):
    - **45g ihlali (v8'den):** kabuk en alt noktası y −67 → yerden 97 mm (<100). Neden: kesit spline'ının taban dalgası.
    - **46b ihlali (v7'den):** arkadan bakınca arka lastik dış omzu (z ±582) dingilden ~200 mm yukarı görünüyor; önde yalnız dingil hizasında 1 nokta.
    - **46d ihlali:** kapı çizgisi 500×800 R50 şablonunu almıyor (önceki "✓" gerçek şablonla doğrulanmamıştı).
    - 50g ✓ (lambalar kenara 9–139 mm), 46j ✓, 28a: A direkleri göz noktasından her yanda ~12° gölge (36°–48°), ön ±34° ve yanlar açık.
    - Kabuk kütlesi [Ölçüm alan, VARSAYIM laminat]: 3 mm monolitik 47,0 kg; sandviç senaryosu 33,9 kg. Toplam alan ≈8,9 m² → 18 kg hedefi bu yüzeyle gerçekçi değil (~22 kg alt sınır). `arka_valans` dolu kutu (1,4 kg, düzeltilecek).
  - **Kaptan kararları:** 46b → arka teker arkasına gövde rengi kanatçık (önce Blender); 46d → kapı eşiği y 150 → 100.
- (7 Ara akşam, Hesap B) **v9 tamamlandı.** Kaptan: "bu gece bitmeli, sabah çizimi alacağım". Kanatçık onaylı kabul edildi.
  - CAD düzeltmeleri: arka teker kanatçığı (46b), kapı eşiği 150→100 (46d), kabuk alt sınırı y −50 (45g → 114 mm), valans 3 mm kabuk.
  - Tam zincir `araclar/v9_zincir.sh` (adım işaretli, yeniden başlamaya dayanıklı; her adım kendi commit'ini atar). Bellek: tavan 14,5 GB, tek işçi; çakışma ölçümü işçinin içinde (`src/cakisma_v9.py` → model `cakisma_v9_hesap`).
  - Teslim: `export/vaccino_v9/Vaccino_v9_STEP.zip` (48 MB; 01 mekanik 110 MB + 02 kabuk 98 MB, OFFSET_SURFACE 0), `export/vaccino_v9/goruntu/` (6 açı), `export/vaccino_v9/OKU_BENI.md`.
  - Kural sonuçları (`out/kural_kontrol_v9.json`): 45 ✓ (3252 × 1222 × 1210), 45g 114 mm ✓, 46b arka ✓ / ön yalnız dingil hizasında 1 örnek nokta (sınırda), 46d yatay ✓, 46j ✓, 50g ✓, 28a A direği gölgesi ~12°/yan.
  - Kütle (`out/kabuk_kutle_v9.json`): 3 mm monolitik 46,2 kg, sandviç ≈33 kg → kütle tablosunun 20 kg'ı geçersiz; laminat kararı kaptanla konuşulacak.
- (7 Ara, Hesap A, akşam) Kaptan: "fotoğraflar güncel değil (göbek eski taslak, eski koltuk), en son STEP'ten al; takım yapısını çıkar; teknik çizim koy; 1 sayfa web sitesi". Yapılan: `araclar/step_parcala.py` (v8 mekanik STEP → 433 parça STL; **ders:** koltuk_pfd alt düğümlerine üst konum işlenmiyor, `moved(parent.location)` gerekli), `araclar/mekanik_render.py` (15 Blender sahnesi → `rapor/plan/foto/`), `araclar/cizim_gorunus.py` + `araclar/cizim_pafta.py` (Freestyle ortografik görünüş + ölçülendirilmiş A3 pafta: VCN-v8-000 genel, VCN-v8-100 şase; **ders:** `cad.eng_drawing` boru montajlarında sıfır uzunluklu kenar yüzünden reddediyor, EEVEE bu sunucuda EGL istiyor → Cycles), `araclar/teknik_resim_v8.py` (eng_drawing: 210/220 salıncak, 510 asma plaka). Rapor 42 sayfa: takım yapısı çıktı, Bölüm 6 Teknik resimler, Bölüm 7 Web sitesi.

## 8–9 Aralık 2026 (Hesap B)
- Kaptan: "kaput–ön cam bağlantısındaki çukur çirkin, ön cam inişi yuvarlak olsun; STEP'te hiç soru işareti kalmasın, tüm testleri yap, tamam dersen üretime geçiyoruz."
- **v10 profil:** `src/kabuk_profil.py` (Hermite, v9 tavanına teğet; ilk deneme ön camı alçaltıp gösterge muhafazasına çarptırdı → düzeltildi). Blender v10 karşılaştırma: `tasarim/gt3d/render/v10/`.
- **Yeni kontrol araçları:** `araclar/mesh_kontrol.py` (tam araç mesh çakışma + boşta parça, saniyeler), `araclar/mesh_kural.py` (45a–g, 26b, 28a, 46b/d/h/j, 48b dönüş+yaylanma süpürmesi, 50g), `src/cakisma_dogrula.py` (mesh çiftlerini B-rep'te doğrular; ince kabukta mesh ~1 mm sapma sahte hacim üretiyor), `src/hesap_baglanti_v10.py`, zincir `araclar/v10_zincir.sh` (adım işaretli; STEP iki ayrı süreçte).
- **v9'da bulunan gerçek hatalar** (v10'da giderildi): 21 boşta parça (bağlantılar yaklaşık iç gövdeye ışın attığı için 5–9 mm açıkta; elektronik kutuları braketsiz), silecek kolu camdan geçiyordu, arka iç çamurluk şase borularına giriyordu, **kapı paneli dışa 3 mm kalınlaşıyordu** (`_kalin_yon`), trim gömülmeleri, 48b lastik–iç çamurluk 3,9 mm, 46b önden lastik omzu görünüyordu, BMS/joulemetre bagaj hacmindeydi.
- **Bulunan, kaptan kararı gereken:** 46h bagaj şaseden geçirilemiyor (bkz. `08`).
- Bellek dersleri: montajda B-spline dönüşümü (nurbsla) yapılmaz, yalnız STEP'te; tam araç `cad model interference` 16 GB'a sığmaz → mesh + B-rep doğrulama; konteyner sık yeniden başlıyor → zincir işaretli.
- Son tur v10e/v10f: B-rep gerçek çakışma = yalnız bilinçli kemer–D8 sarması (+ difüzör kanatçıkları, v10f'de düzeltildi); boşta parça yok (v10f kanatçık); şartname 46h dışında hepsi ✓. Üretim kararı: `DEVIR/13` §4.
- (9 Ara sabah) **v10 STEP tamamlandı:** `export/vaccino_v10/Vaccino_v10_STEP_1_mekanik.zip` (7 dosya, 51 MB) + `Vaccino_v10_STEP_2_kabuk.zip` (3 dosya, 37 MB); 10 dosyanın hepsinde OFFSET_SURFACE = 0. Tek dosya ve tek zip bu makinede yazılamadı (bellek / GitHub 100 MB), alt sistemlere bölündü. Trimler ve bağlantılar STEP'te ofsetsiz yaklaşık kabukla kırpıldı (≤~1,3 mm). Görüntüler `export/vaccino_v10/goruntu/` (v10e).
- (9 Ara) Kaptan isteği: tek STEP. 10 dosya `araclar/step_birlestir.py` ile metin düzeyinde birleştirildi → `export/vaccino_v10/Vaccino_v10_TAM_STEP.zip` (88,6 MB; STEP 397 MB, 543 ürün, 10 kök, OFFSET_SURFACE 0; OCC okuyucusuyla doğrulandı). Kaptan: fren ve coilover seçimi birlikte araştırılacak; planlama eksiksiz kabul edildi.
- (9 Ara) **Sponsorluk iş dosyası** başladı: `araclar/is_dosyasi.py` → `pr/is_dosyasi/Vaccino_Is_Dosyasi_2027.pdf` (13 sayfa, A4; koyu kapak için Blender v10 `koyu` seçeneği). Doldurulacaklar sarı: iletişim, şehir, üye sayısı, kuruluş yılı, paket tutarları, sezon bütçesi; takım fotoğrafı istenecek. Dış kaynaklı sayılar: SEM 2026 (120+ takım, 25+ ülke), TEKNOFEST İstanbul 2025 (1,032 M ziyaretçi).
- (9 Ara akşam) **İş dosyası v2** (kaptan geri bildirimi): tutarlar ve paket tablosu kaldırıldı (para görüşmede, sözlü); iletişim dolduruldu (takım e-postası, telefon; Instagram/LinkedIn yok), Bursa · 2026 · 10 üye. s2 yeni slogan "Bir lise takımından beklenmeyeni yaptık." + kartlar (543 parça, SEM-G4, 154 kg, 4×2 salıncak) + eski Canva dosyasından atölye fotoğrafları (`pr/is_dosyasi/gorsel/`); s3 logolu "wrapped" yarışma kartları + ödül fotoğrafı; ödül adı düzeltildi: **En İyi Takım Ruhu Ödülü** (Robotaksi Binek Otonom Araç, Hazır Araç, TEKNOFEST 2025; `robotaksi/ktr_icerik.py` de düzeltildi); s5 "Tasarım dili" yerine kabuksuz lansman görseli (`tasarim/gt3d/kabuksuz_lansman.py`, v10 GLB, koyu stüdyo); s6 "12 kontrolün 12'si" (kaptan: 46h bagajı ekip çözecek; teknik olarak 46h hâlâ açık, `08`); s7 yalnız SEM-G4 (kart ön yüzü + simülasyon değerleri), yazılım içeriği çıkarıldı (yazılım için ayrı çalışma yapılacak); s11 altı adımlı iş birliği süreci kartları; s12 ihtiyaç kartları (destek türü yok) + slogan "SİZİNLE BİRLİKTE, BEKLENENİN ÖTESİNE GEÇECEĞİZ." Eski dosyadaki "KTR 83/100" doğrulanmadığı için kullanılmadı.
- (9 Ara gece) Kaptan: s5 kabuksuz görselde havada parçalar. Kabuğa ait bağlantı ayakları/pedleri, teker spoyleri ve bagaj mandalları gizlendi (kabuksuz görünümde boşta kalıyorlardı); kamera araç tam görünecek şekilde ayarlandı.

## 10 Aralık 2026 (Hesap B)
- Kaptan: bütün mekanik ve elektronik sistemleri animasyonlu şemalar hâline getir (ör. fren mekik valfi), sonra web sitesinin alt kısımlarına taşınacak, anlatımda kullanılacak.
- **`sema/vaccino_sistemler.html`** (tek dosya, kütüphanesiz SVG + JS): 6 sistem, mod düğmeli. Fren (pedal / otonom / sürücü müdahalesi, mekik valf bilyesi, 412c), güç ve acil durdurma (tıklanabilir seri bobin döngüsü, NA kontaktör, korna kontaktör öncesi), tahrik (3 faz, diferansiyel virajda, rejeneratif %59 sim.), direksiyon (kremayer ±48, Ackermann 23,6°/20,7°, otonom kavrama), süspansiyon (çift salıncak, MR 0,37, tümsek/çukur/bozuk yol), kontrol ağı (Jetson–CAN–3 STM32, ESTOP donanım hattı). Kaynak: elektrik/fren_v1, mimari_v1, DEVIR/02–03. Siteye taşıma: her `<section>` bağımsız; CSS ve JS bölümleri ortak.
- (10 Ara) Kaptan: alt takımı (salıncaklar, göbek, flanş, aks) 3B yazıcıdan gerçek oranla maket olarak basmak istiyor; CNC görüşmesinde gösterilecek. Karar: ön sol + arka sol, **1:4** (kaptan: 1:4 ya da 1:5, az filament; tabla 256 mm).
- **`src/kose_maketi.py`** + `araclar/kose_maketi_disa.py` → `export/kose_maketi/` (köşe başına 16 parça, 2 tabla 3MF, parça STL, montaj STEP/GLB, `BASKI_NOTU.md`). Porya, göbek flanşı, kollu merkez gobek.py'den gerçek geometri; salıncak/coilover/rot/stand v5 hardpointleriyle baskıya uygun. Pim: 1,75 filament (delik Ø2,0), hareketli boşluk 0,35 mm, disk 1,5 mm, plakalar 2 mm (kalınlaştırma notu dosyada). Kontroller: çakışma 0 (iki köşe), DFM FDM 4 tablada OK (uyarılar: destek/köprü). Tahmin ≈130 g PLA/köşe. Ön direksiyon maket üzerinde sabit.
- (11 Ara) Kaptan: atölyede Arduino Uno ile gaz kontrolü, arada "MCP" → MCP4725 I2C DAC varsayıldı. **`elektrik/arduino_gaz_mcp4725/`** (.ino + BAGLANTI.md): pedal (A0) → rampalı gaz → DAC → analog gazlı BLDC sürücü; seri modlar (p / s N / t / 0 / x / k / ?). Güvenlik: DAC beslemesi D7'den (reset = DAC söner, 10 kΩ ile 0 V), açılışta EEPROM'a rölanti yazılır (fabrika = yarım skala ≈2,5 V!), pedal kablo kopuk algılama, açılış/STOP kilidi, watchdog 250 ms, I2C zaman aşımı. avr-gcc + ArduinoCore-avr ile derlendi (11,4 KB / 537 B, uyarı yok); donanımda denenmedi. Kalibrasyon değerleri [VARSAYIM].
- (11 Ara) Kaptan: Uno yerine **ESP32**. `elektrik/esp32_gaz_mcp4725/` (.ino + BAGLANTI.md): aynı mantık; MCP4725 5 V + BSS138 I2C seviye dönüştürücü, pedal 10k/15k bölücü → GPIO34 (analogReadMilliVolts), gaz kelepçesi N-MOSFET (GPIO27, kapı 10k → 3V3: reset/açılışta hat 0 V), STOP GPIO32, task WDT (2.x/3.x). ESP32 araç zinciri indirilemedi (ağ); yalnızca stub başlıklarla g++ sözdizim kontrolü. Donanımda denenmedi.
- (11 Ara) Kaptan: Google Flow (Veo) ile showroom'da gerçekçi video. `pr/flow_video/` (PROMPTLAR.md + 9 referans görsel, v10 render'ları) ve `pr/Vaccino_Flow_Paketi.zip`. Yol: önce render → fotoğraf (görsel üretim), sonra Frames to Video; araç tanımı bloğu, ortak stil/kaçın satırı, 7 çekim (açılış, tur, yan profil, arka ışıklar, makro, insanla ölçek, dış mekân). Not: paylaşımda "yapay zekâ görselleştirmesi" etiketi.

## 12 Aralık 2026 (Hesap B)
- Kaptan sordu: ön coilover neden alt salıncağın ortasında değil; direksiyon dönerken üst rotil nasıl oynayacak? Cevap: MR pivot ekseni boyunca (x) konumdan etkilenmez; alt göz arka bacak–ara bağ düğümünde (x 502,8; yük eksenel), üst braket şase dikmesine (x 525) kaynaklı, yan görünüş eğimi 7,5°; bedeli iç pivot yük payı (amortisör kuvveti arka %83 / ön %17).
- **Bulgu:** ön GE 10 E rotiller x cıvatalı çatalda → tam dönüşte 23,5° eğim gerekir, yatak 12°, çatal ≈1,9°'de değer. `08` yüksek öncelik madde 5. Öneri: ön rotil cıvatasını kingpin yönüne çevir. CAD için kaptan onayı bekleniyor.
- (12 Ara) Kaptan onayı: ön rotil GE 10 E kalıyor, cıvata kingpin yönünde. **`src/on_kose_v11.py`**: salıncak ucunda Ø27×20 yuva (GE 10 E preslenir), poryada K'ya dik iki plakalı C çatal (aralık 28, plaka 6, dış köprü, somunun üstünden porya koluna bağlantı), M10 + Ø14 ara burçlar; rot başı poryayla döner, kremayer mili stroklu. Modeller düz / sol 23,6° / sağ 20,7°: çakışma 0 (36 parça), kremayer ±47 mm. Açıklama sayfası `rapor/on_rotil_v11/on_rotil_v11.png/.pdf` (`sayfa.py`). Kalan işler `08` madde 5'te.

## 12 Aralık 2026 (Hesap A) — v11 üretime hazırlık turu
- İstek (oturumlar arası mesaj, kaptan onaylı): 12 Ara dış göz bulgularını doğrula; v11 ön köşeyi tam araca al ve birleşik tara; mafsal açısı kontrolünü kalıcı yap; çatal/yuva FEA; v11 zinciri ve STEP; gerçek kabukla kütle; onay bekleyen üç öneri için yalnız seçenek/etki/öneri; temsili parçalara ürün adayı; mekik valf sorusu taslağı (gönderme); ESP32 güvenlik düzeltmeleri; belgeler. Render/video/sunum/site yok.
- **ESP32 gaz:** `x` her modda kalıcı kilit + seri mod; `s`/`t` kilidi açamıyor; tek kilit açma koşulu. Ek bulgu: seri modda 1 s koşulu hiç sağlanamıyordu (sayaç her döngüde sıfırlanıyordu). esp32:esp32 4.0.0 ile derlendi, uyarı yok. Donanımda denenmedi. Seri direnç notu (≈%9).
- **Mafsal açısı** (`araclar/mafsal_aci.py`, zincirin 0. adımı): ön rotil v11 5,8/6,8° (GE 10 E 12°) ✓; v10 düzeni 24,5° (Hesap B'nin 23,5° bulgusu doğrulandı). Yeni bulgular: CAD'de rot gözü TRo'nun 13 mm altında → bump steer ±0,6° (v5 hesabı ≈0); coilover gözlerinde statik eğim ön 6°, arka 17°.
- **Ön köşe birleşik tarama** (`araclar/kose_tarama_v11.py`, 110 poz): rot başı gövdesi porya koluna yaslı → +25 mm ve tam dönüşte 80 mm³. Porya rot cebi gerçek rot doğrultularıyla genişletildi.
- **Ciddi CAD hatası bulundu ve düzeltildi:** ön alt salıncak v8–v10'da yalnız çataldan ibaretti, borular boolean'da düşmüştü; arka çatallar salıncağa bağlı değildi (`07` ders 14). 7 Ara'da benim ürettiğim VCN-v8-210 paftası da yalnız çatalı gösteriyordu, o gün fark etmemiştim. Paftası geçersiz işaretlendi (`cizim/GUNCEL_CIZIMLER.md`).
- **FEA** (3 g + 0,8 g, monolitik kütle): porya çatal plakaları SF ≈4,2 ✓; alt salıncak yuvası SF 4,4 ✓; alt salıncak boru/amortisör kulağı SF 1,4–1,8 ✗ (hedef 2) → B3.
- **Kütle v11:** sürücüsüz 165 kg (sandviç) / 176 kg (monolitik), 45h ✓. Kabuk AM GLB'den. Yay sürüş frekansı ≈2,1 Hz.
- **Belgeler:** `DEVIR/13_URETIM_HAZIRLIK_v11.md` (v10 "Süspansiyon hazır" kararı düzeltildi), `DEVIR/14_V11_KARARLAR_VE_URUNLER.md`, `pr/organizator_soru_mekik_valf_TASLAK.md` (gönderilmedi), `cizim/GUNCEL_CIZIMLER.md` (kaptan isteği: güncel çizimler kısa açıklamalarla). İş dosyası "11/12 · 46h üzerinde çalışılıyor".
- **Kaptan kararı bekleyenler:** A1–A3, B1–B3 (`DEVIR/14`). Üretim çizimi B1/B3 sonrasına kaldı.
- (12 Ara) Kaptan sordu: coilover yükü ve aracın genel dayanımı. `out/kutle_v11.json` (sandviç kabuk; 235,2 kg sürücülü, yaylanan 196,8) ile [hesap]: coilover statik ön 1106 N (113 kgf) / arka 1507 N (154 kgf); 3 g çukur ön 3319 N / arka 4521 N; +25 mm tümsekte yay kuvveti ≈1,5× statik (fazlası dip lastiğine). Salıncak SF eski tablodan yük oranıyla ölçeklendi: en düşük arka alt salıncak 3 g'de 1,86. Şase FEM gövdeyi 20 kg almıştı (kabuk şimdi 30,5): 3 g SF 1,31 → ≈1,26 [ölçekli tahmin]; FEM v11 kütleleriyle yeniden koşulmalı.
- (12 Ara, Hesap A, akşam) v11 zinciri bitti (15:59): boşta 0, B-rep'te 2 gerçek çakışma (omuz kemeri ↔ D8, bilinçli sarma, v10'dan beri), 46h ✗ (A1 bekliyor). STEP: `export/vaccino_v11/Vaccino_v11_STEP.zip` (88,5 MB, 10 dosya) + `OKU_BENI.md`. Kaptan: "paftaları yeniden üret". Yapılan: `VCN-v11-000_genel` (v11 GLB → `araclar/glb_parcala.py` → Blender Freestyle → `araclar/cizim_pafta_v11.py`), `VCN-v11-210/220` ön alt/üst salıncak (`araclar/teknik_resim_v11.py`, eng_drawing, hardpoint ölçüleri ±0,5; ön yayın, B3 öncesi imalata verilmez). **Ders:** `cad model export` GLB'si metre ve Z-yukarı; üst salıncakta boru kesişim kenarları gizli çizgide sıfır uzunluklu çizgi üretiyor → gizli çizgi kapalı. Dizin: `cizim/GUNCEL_CIZIMLER.md`. Zincire `5b_parca_hacim` adımı eklendi.
- (12 Ara akşam, Hesap A) **Altı kararın uygulanması** (oturumlar arası mesaj, kaptan onaylı: A1–A3, B1–B3 hepsi; B3 için kaptan seçimi "Ø25×3,5 boru"). Yapılan: A1 B066 sökülebilir boru (manşon + flanş, 4×M8) + 1 mm bagaj kabı, 46h ✓, şase FEM takılı/sökülü (`src/fem_46h.py`: sökülü 3 g SF 1,32, burulma −%5,5); A2 6 mm kemer kulakları + takviye (10 kN kopma SF 1,63); A3 sandviç kütle esas (sürücüsüz 167,9 kg); B1 rot gözü TRo'ya + konik ara burç + küresel yuvalı rot başı (bump steer ±0,6° → ≈0); B2 coilover göz cıvataları coilover eksenine dik (arka 17° → 1,4°); B3 ön alt salıncak Ø25×3,5 + R5 (FEA boru SF 2,29, kulak 1,8–2,0, taban–boru geçişi ≈1,6). Salıncak paftaları **Rev B (imalat)**. Ürün aday listesi `DEVIR/15` (rot başı, fren, kremayer; seçim kaptanda). **Bulgular:** hazır kremayerlerin stroku R47 için yetmiyor (R ≈ 7,5 m); seçilecek kalipere göre disk ≈4,8 mm olabilir; kemer bacak kulağı koltuk alt çerçevesiyle mesh'te çakışıyor (koltuk montajı belli olunca); difüzör kanatçığı 2 arka panele 3,2 mm yetişmiyordu (B-rep), x 3070'e uzatılıp kırpıldı. Organizatör sorusu taslak kaldı. Kalan: göbek CNC porya sayfaları, şase paftası 46h, ürün seçimleri (`08` v11.1).

## 13 Aralık 2026 (Hesap A)
- İstek (oturumlar arası mesaj, kaptan onaylı): kremayer için `DEVIR/15` §3 ikinci yol. Hazır kremayer kullanılacak, porya direksiyon kolu kısaltılacak. Kol, Kaz (82,6 mm) ve Pegasus (≈76 mm) için ayrı ayrı boyutlandırılacak; bump steer, mafsal açıları, kremayer/simit kuvveti, porya FEA ve köşe taraması tekrarlanacak; karşılaştırmalı rapor; seçim kaptanda.
- Yapılan: `araclar/kol_kisalt_v11.py` (kol kingpin'e doğru kol vektörü boyunca kısaltılıyor, dış teker 20,7° hedefi), `src/hp_yama.py` (VACCINO_HP_YAMA ile analiz varyantı; tasarım json'ları değişmedi), `araclar/kol_varyant_cad.py` (varyant porya + köşe), mafsal açısı ve köşe taraması gerçek strok aralığında, porya kolu FEA (3 varyant). Rapor: `DEVIR/16_KREMAYER_KISA_KOL_v11.md`.
- Sonuç: Kaz kol 140 → 113,9 mm, Pegasus → 103,5 mm, ikisi de R 5,66 m ✓. Kayıplar: Ackermann %61 → %41 / %33, rot iç mafsalı 13,2° → 16,7° / 18,3°, kremayer kuvveti +%19 / +%27, bump steer 0,05 / 0,08° (hedef altında). Kaz'da tarama temiz; Pegasus'ta rot ↔ fren diski 11,5 mm³ ve çatal kökü yuvaya dayanıyor (keskin köşe). Kötüye kullanım FEA (simite 250 N): Kaz SF 4,1, Pegasus SF 2,9. Kaz çok hızlı (5,7 : 1), Pegasus sakin (9,8 : 1).
- **Düzeltme:** `DEVIR/15`'teki "≥103 mm strok" yanlıştı (iki yön de iç teker açısıyla taranmıştı); gerçek ihtiyaç 96 mm.
- Elenen: kremayeri geri almak (Ackermann'ı geri getirir) ön dikme borularına (x 395) çarpıyor.
- Nerede kalındı: kremayer seçimi kaptanda; seçimden sonra sert noktalar, porya ve zincir güncellenecek. Tasarım dosyaları değişmedi.
- (13 Ara akşam, Hesap A) **Kaz uygulandı** (oturumlar arası mesaj, kaptan onaylı: "DEVIR/16'dan Kaz (82,6 mm) seçildi"). Yapılan: sert noktalar `out/susp_kinematik_v5.json` / `susp_kinematik.json` TRo (373,81; 100; 551,75 / 516,75), `kremayer` bloğu (eski TRo saklı); porya kolu 113,9 mm; `mafsal_aci` ve köşe taraması sabit Kaz strokuyla (±40,27); ön köşe modelleri 22,6° / 20,7°. Göbek CNC paketi porya sayfası **Rev C** (v11 porya, kol 113,9 ±0,1, stok 110×230×315); çizim fontundaki ± → "+" hatası düzeltildi. Ürün notu `DEVIR/15` §3: uç mafsal ≥16,7°, kullanılabilir strok ≥80,5, 1/4-28 adaptör, kötüye kullanım 2,1 kN. Zincir 7 (Kaz): boşta 0 (578 parça), B-rep'te yine yalnız 2 bilinen kemer–D8 çakışması, şartname kontrolleri ✓, köşe taraması 0 çakışma, STEP zip güncellendi (85 MB, 10 dosya).
- Kalan: şase paftası VCN-v8-100 (46h), 1/4-28 adaptör tasarımı, porya kol köşe radyüsü CAD'de yok (yalnız pafta notu R ≥ 2), VCN-v11-000 genel pafta yeniden üretilmedi (salıncak paftaları 210/220 kol değişiminden etkilenmiyor).

## 14 Aralık 2026 (Hesap A)
- İstek (oturumlar arası mesaj, kaptan onaylı: "Bu dört ürünle başla"): SKF SIKAC 10 M, Wilwood PS-1 ×4, disk Ø160×4,8, Wilwood 260-14957 7/8" tandem ×2. Temsili CAD parçaları katalog ölçülerine, disk taşıyıcı ve kaliper kulağı, pedal oranı ve fren basıncı, tam araç zinciri. SIKAC 13° açık madde; sipariş yok, organizatör sorusu taslak.
- Yapılan: PS-1 (FL40) ve 260-14957 (FL467) katalog PDF'lerinden ölçüler okundu; SIKAC kataloğu alınamadı (model [VARSAYIM]). `src/gobek.py` disk 4,8, PS-1 kaliper modeli, porya kulağı (2×Ø8,4, aralık 63,5, D1 49,1, yüzey 21,1). `src/fren.py` MC1/MC2 katalog boyu, pedal 5,5:1, MC2 öne alındı, hatlar porttan. Göbek CNC paketi porya **Rev D**. Hesap `elektrik/hesap_fren_v11.py` → `out/fren_v11.json`.
- Sonuç [Hesap]: öneri ön 1,12" / arka 1,00" piston (ön pay %55,6; ideal %60,2), 0,8 g'de hat 41,6 bar, ayak 293 N (0,3 g'de 110 N), ilk kilitlenme arka 0,806 g (μ lastik 0,9 [VARSAYIM]); hepsi aynı pistonla arka 0,74 g'de kilitlenir. MC stroku ≈8/27,9 mm, pedal yolu ≈44 mm. Park %20: 10,2 bar, 72 N. MC2 itmesi 1,6 kN (0,8 g).
- Zincir 8: ilk geçişte MC1 ↔ park mandalı, arka hat ↔ PS-1, MC ↔ hat çakışmaları bulundu, `fren.py`'de düzeltildi. Son: 578 parça, boşta 0; B-rep'te yine yalnız 2 bilinen kemer–D8; şartname ✓; köşe taraması 0; STEP zip 89 MB, 10 dosya.
- Açık: SIKAC 13° teyidi, ticari disk delik çemberi, MC gövde/rezervuar/port dişi [VARSAYIM], piston seçimi kaptanda, MC2 aktüatörü + mekik valf (organizatör cevabı), 1/4-28 adaptör, VCN-v8-100, VCN-v11-000.
- (14 Ara öğleden sonra, Hesap A) **Piston kararı** (oturumlar arası mesaj, kaptan: "Dördü aynı çapta"). Seçilen: **1,12" ×4 (120-8373/8374)**. Gerekçe [Hesap]: kilitlenme iki çapta da aynı (arka 0,74 g, eşit dağılımdan); 1,12" aynı yavaşlamayı daha düşük basınçla verir: MC itmesi 1450 N (1,00" ile 1819), hat 37,4 bar (46,9), MC2 aktüatörü %20 hafif; metrik M10×1,25 giriş + M8 dişli kulak (NPT adaptörü, somun yok). Pedal 5,5:1 korundu (en az 5,0): ayak 264 N @0,8 g, 99 N @0,3 g, park %20 65 N, pedal yolu ≈47 mm. Bedeli: arka 0,74 g'de kilitlenir (karışık düzende 0,81); gerekirse arka hatta oransal valf. CAD: arka kaliper kulak deliği dişli (kod), CNC PO-R notu; porya geometrisi aynı. STEP bir sonraki zincirde güncellenecek.
- (14 Ara akşam, Hesap A) **Arka devre oransal valf** (oturumlar arası mesaj, kaptan: "Valfi ekle"). Ürün: **Wilwood 260-8419** ayarlı oransal valf [Ürün: DS-488B]: en çok %57 düşürme, 150–1200 psi, 1/8-27 NPT, 2 × Ø0,250" delik aralık 1,00", 147 g; gövde ölçüleri ve valf eğrisi [VARSAYIM]. 51c: ticari ürün, kuralda yasak yok. CAD `src/fren.py` `oransal_valf()`: mekik valften sonra arka ana hatta, burunda x 530–581 (sürücü ayağının önünde), 6 mm Al braket mekik braketine bitişik; arka hat ikiye bölündü. Hesap: 175 psi başlangıç ayarı → **ilk kilit ön aks 0,867 g** (valfsiz arka 0,74 g); μ 0,7–1,0'da hep ön önce; 0,8 g'de ön 47,5 / arka 27,3 bar, MC itmesi 1841 N, ayak 335 N (pedal 5,5:1 korundu; 300 N için 6,5:1 gerekirdi), park 9,2 bar dizin altında (65 N), MC2 1,84 kN. Zincir 9: 581 parça, boşta 0; 81 mesh çifti (yeni: sağ kapı menteşesi–kabuk 77,8 mm³, sol eşi gibi kabuk yüzeyi mesh çifti; fren/valf çakışması yok), B-rep'te yine yalnız 2 bilinen kemer–D8; şartname ✓; STEP zip 89 MB, 10 dosya (arka kaliper dişli kulak dahil).
- Açık: valf eğrisinin ürünle ölçülmesi ve pist ayarı (sonra topuz telle kilitlenir), SIKAC 13°, ticari disk delik çemberi, MC gövde ölçüleri, MC2 aktüatörü (≈1,84 kN) + mekik valf (organizatör cevabı), 1/4-28 adaptör, VCN-v8-100, VCN-v11-000.

## 15 Aralık 2026 (Hesap A)
- İstek (oturumlar arası mesaj, kaptan: "Geçilsin"): VCN-v8-100 şase paftasına 46h sökülebilir boru (manşon, Ø64×6 flanş, M8, kaynak notları, revizyon); Kaz kremayeri için 1/4-28 adaptörü ve torna paftası; tam araç zinciri.
- Yapılan: **VCN-v8-100 Rev B** (3 sayfa): v11 GLB'den Blender görünüşleri (`cizim_gorunus.py`, `CIZIM_SET=sase`, 46h parçaları dahil) + `cizim_pafta_v11.py` (rev/tarih parametresi, Detay A işareti, Rev B notları) + `araclar/sase_46h_cizim.py` (sökülebilir boru 396/408, sabit manşon+flanş; kaynak sırası, eşleşmeli Ø8,5, düzlemsellik 0,1, M8×30 10.9 25 N·m [VARSAYIM]). Konteyner yeniden başlamıştı, `pip install bpy` gerekti.
- **Adaptör VCN-v11-410** (`src/rot_adaptor.py`): Kaz ürün sayfası ve ETG-0215/0234 resimleri okundu: kremayer uçları dişi 1/4-28, çatal + top hat kremayerle gelir. Düzen: çatal (pim dikey) + 1/4" rot başı (erkek sap) + adaptör (42CrMo4 SW17×44, 1/4-28 sağ | M10×1,25 sol) + rot (M10 sol | sağ) + SIKAC 10 M. Rot başına kalan düşey sapma 10,05° [Hesap].
- **Bulgu (kaptan kararı):** Kaz uç yüzleri arası 386,7 mm → iç mafsal z ±213,7; tasarım TRi ±333, her yanda 119 mm eksik. 13 Ara karşılaştırmasında kremayer boyu kontrol edilmemişti. Doğal konumda bump steer ±0,24° (hedef 0,15), vidalı uzatma yapısal olarak olmaz (`out/kaz_tri_uyum.json`). Bu yüzden adaptör ön köşe CAD'ine işlenmedi, araç geometrisi değişmedi.
- Zincir: araç geometrisi değişmediği için yeniden koşulmadı; son zincir 9 (7c02588) geçerli.
- Açık: kremayer/TRi kararı, rot başı ürünü (1/4", ≥ ±10,1° düşey), rot çubuğu paftası, VCN-v11-000.
- (15 Ara öğleden sonra, Hesap A) **İç mafsal Kaz'a göre taşındı** (oturumlar arası mesaj, kaptan: "Mafsalı Kaz'a göre taşı"). Yapılan: `araclar/kaz_tri_v11.py` → TRi (330,0; 86,81; ±213,68), sert nokta json'ları (`kremayer` bloğunda eski TRi saklı). x 350,4 → 330 çünkü x 350'de Ø14 rot −25 mm + tam iç kilitte diske değiyordu (13,9 mm³; strok sınırıyla çözülmüyor, R > 6 m olur). Porya kolu 113,9 korundu; CNC porya **Rev E** (yalnız rot cebi). Kaz kremayeri gerçek ölçüyle (`suspansiyon_cad.KAZ`), ön köşeye çatal + 1/4" cıvata/top hat + rot başı + 1/4-28 kontra + adaptör + M10 sol kontra (`on_kose_v11.ic_mafsal`). Rot paftası **VCN-v11-420** (Ø14 × 269,3, M10 sol | sağ, burkulma SF ≈16).
- Sonuç [Hesap]: dış/iç 20,52° / 22,62°, R 5,706 m ✓ (47), Ackermann %45,4, bump steer ±0,239° (hedef 0,15 [VARSAYIM], kaptan kararıyla ≤0,25 kabul), SIKAC 8,08° (11,0'dan), rot iç 14,13°, kremayer kuvveti 103 N park / 125 N 0,5 g. Köşe taraması 110 poz 0 çakışma. Zincir 10: 595 parça, boşta 0, 81 mesh çifti (aynı küme), B-rep'te yine yalnız 2 bilinen kemer–D8, şartname ✓, rot hacmi 32,6 → 42,4 cm³, STEP zip 89,6 MB / 10 dosya.
- **VCN-v8-100 Rev B etkilenmedi:** şase boruları, sert noktalar ve 46h aynı; kremayer braketleri (x 330, z ±118) ayrı parça, paftası yok (açık). VCN-v11-000 hâlâ eski.
- Açık: rot başı ürünü (1/4", ≥ ±10,1° düşey), SIKAC gövde ölçüsü (rot boyu), çatal düzlükleri / Kaz gövde çapı [VARSAYIM], kremayer braketi paftası, VCN-v11-000, SIKAC 13° teyidi, disk delik çemberi, MC2 aktüatörü + mekik valf, valf eğrisi. Sipariş yok, organizatör sorusu taslak.
- (16 Ara öğleden sonra, Hesap A) Kaptan (oturumlar arası): "Coilover, iç rot başı, fren diski onaylıyorum; BMS akünün içinde gelecek; koltuk belli değil; MC2 aktüatörü için mail hazırla". Yapılan: DNM RCP2S 190×51 (yay 350/475), QA1 GMR4T iç rot başı, 7" disk Ø177,8×4,76 PCD 76,2 (disk taşıyıcı Rev C) CAD'e işlendi; fren hesabı [Hesap] 0,8 g'de ayak 292 N, ilk kilit ön 0,881 g; zincir 11 (a05ac1f) temiz. **Bulgu:** 7" disk tam iç kilitte Ø14 ön rota değiyor (216 mm³). Mail taslağı diğer oturuma bırakıldı.
- (16 Ara akşam, Hesap A) Kaptan: "bitmiş VACCİNO V12: son araç çizimleri + değişen her parçanın teknik resmi; koltuk bekletmesin; önerdiğin düzeltmeyi uygula". Yapılan: **Düzeltme A** `araclar/kaz_tri_v11.py --uygula` (X_TRI=290): TRi (290; 86,81; ±213,68), iki kinematik json'da (v5 ve eski `susp_kinematik.json`, göbek/porya eskisini okuyor, ders). [Hesap] 19,87°/20,81°, R 5,884 m ✓ (47), bump ≤0,227°, Ackermann %21,9, rot pim–göz 348,5 → boy 271,8 (VCN-v11-420 Rev C), kremayer 96/118 N. MC2 x1 300 → 250; pinyon ekseni kardana (tek kardan ≈18°). Porya ön Rev G. Köşe taraması 110 poz 0 çakışma (`out/kose_tarama_v12.json`). V12 zinciri (`araclar/v12_zincir.sh`): 595 parça, mesh 81 çift (yeni olan menteşe–kapı sağ 78 mm³, sol eşiyle aynı, gürültü), B-rep yalnız bilinen 2 kemer omuz–B102, boşta 0, kurallar ✓, mafsal açıları ✓, STEP zip `export/vaccino_v12/`. Paftalar: VCN-v12-000 genel (kabuksuz), 430 kremayer braketi, 440 MC2 beşiği, 450/451 kemer kulakları, 460 rot ara burcu; toplu PDF `cizim/VACCINO_V12_Cizim_Paketi.pdf` (21 sayfa, `araclar/v12_cizim_paketi.py`). Açık: koltuk/kemer kulağı, motor PCD, MC2 aktüatörü, DNM göz/yay ölçüleri, SIKAC 13° + 23 mm, Kaz Ø38, BMS 8S/15s teyidi, valf eğrisi. Sipariş yok.
- (17 Ara sabah, Hesap A) Kaptan (oturumlar arası): "dış tasarımda yenilik yoksa testleri tekrar yapalım; bana 'bu parça neden böyle' diye bir PDF yapar mısın". Dış tasarım değişmemiş (kabuk 12 Ara'dan beri aynı). Testler V12 ile yeniden koşuldu → `DEVIR/17_V12_TEST_RAPORU.md`: şase FEM ve 46h aynı (3 g SF 1,31 bilinen), porya Rev G FEA çatal SF ≈4,6 (önce 4,2), rot kuvveti 141 → 158 N, kütle aynı, fren hatları ✓. **Yeni bulgu:** MC2 beşik braketi FEA SF 4,7 (HAZ ile ≈1,9) ama silindir flanşı hiçbir plakaya cıvatalı değil, eksenel itme için flanş plakası gerekli (08'e eklendi). PDF: `rapor/Vaccino_V12_Neden_Boyle.pdf` (20 sayfa, `araclar/neden_boyle_pdf.py`): 16 parça grubu, her biri "ne iş yapar → neden böyle → sayılar → neden başka türlü değil → açık", sözlük.
- (19 Ara, Hesap A) Kaptan (oturumlar arası): "550 lb ile devam". Coilover DNM RCP2S 190×51, dört köşe ürünle gelen 550 lb/in yay (350/475 Türkiye'de bulunamadı, `DEVIR/18`). [Hesap] sürüş frekansı ön 2,61 / arka 2,18 Hz (monolitik kabuk; sandviç 2,66 / 2,25), statik çökme ön 12,5 mm (%24) / arka 15,8 mm (%31). Yay notu kutle_v11, malzeme, çizim paketi kapağı, VCN-v12-000 notu, OKU_BENI, 02/08/17, Neden Böyle PDF'inde güncellendi; başka değişiklik yok. (Not: DEVIR/18'deki 2,62/2,23 Hz ölçekleme tahminiydi; `araclar/kutle_v11.py` ile hesap ön 2,61 / arka 2,18 Hz monolitik, 2,66 / 2,25 sandviç.)
- (19 Ara öğlen, Hesap A) Kaptan (oturumlar arası): "tahrikte kullanacağımız mafsalı göster, tahrikin tam çizimi lazım". **Bulgu:** modeldeki mafsal (Ø40×104) gerçek DIN 808 iğneli 20 delik ölçüsüne uymuyordu; gerçek 20/42/82 (norelem 23406-20082, norelem Türkiye, ≈115,71 € [Ürün, arama sonucu, doğrulanmadı]; 450 dev/dk'da ≈117 N·m [Hesap, Mädler eğrisinden ara değer] → motor tepe 32 N·m'de SF ≈3,7). `src/tahrik_detay.py`, `src/aks_mili_v2.py` güncellendi; araç çerçevesinde kinematik `araclar/aks_mili_v12.py` → mafsal merkezleri 306 mm, açı ≤4,46°, dalma −1,63…+0,69. Paftalar: VCN-v12-500 montaj (A0 1:2, balonlu), VCN-v12-505 mafsal, `cizim/tahrik_parcalari.pdf` Rev C (ayrıca eski hata düzeltildi: P6 paftası araç izine göre 35 mm kısaydı, P8 ucu). Toplu PDF'e eklendi. Açık: motor PCD [VARSAYIM 62], V12 zinciri yeni mafsalla koşulmadı.
- (19 Ara öğleden sonra, Hesap A) Kaptan: "motordan milin çıktıktan sonra flanşa girişinin CAD çizimi lazım; disk flanşa bağlı olması gerekmiyor mu, çizimlerde göbeğin arkasında yanlış yerlerde". Yapılan: `araclar/tahrik_hat_model.py` + `araclar/tahrik_hat_render.py` → `rapor/tahrik_hat/tahrik_hat_{1_izometrik,2_arkadan,3_ustten,4_kesit_ustten,5_kesit_kose}.png` (etiketli, teker/kabuk gizli). **Disk denetimi:** disk tasarım gereği rulmanın iç tarafında (z 454,5–459,3, rulman 475,5–508,5, flanş 543–552; gobek çerçevesi), dönen disk taşıyıcıda; eksen kaçıklığı 0,0 mm, ön/arka köşede disk–porya–kaliper–flanş–rulman çakışması yok [Ölçüm, B-rep] → model hatası değil. Tork yolu arka: disk → 4×5/16 cıvata → taşıyıcı → 3×Ø6 pim (r 23) → P8 yaka → kama 6×23×28 → flanş → teker; 149 N·m'de pim τ 76 MPa, pim yüzey basıncı 45 MPa ✓ [Hesap]. Ön: disk → taşıyıcı → kama → flanş; **bulgu:** DIN 6885 A 10×8×20 (etkin boy 10) 7075 taşıyıcıda ön kilit torku 175 N·m'de yüzey basıncı ≈333 MPa (fazla) → **düzeltme:** ön taşıyıcı 42CrMo4 +QT (VAC-GBK-DT-F Rev D), kama B 10×8×22 düz uçlu (flanş FL-F Rev C) → 152 MPa [Hesap]. Kütle +≈0,16 kg/ön köşe. Diski flanşa doğrudan bağlamak: flanş–porya arası 29 mm, kaliper ve kollu merkez yeniden tasarım ister; mevcut iç yerleşim korunur (öneri).
- (19 Ara akşam, Hesap A) Kaptan doğrudan yazdı: şaft paketi, Bursa küçük sanayi, coilover araştırması, MC2 aktüatörü. Yapılan (ayrıntı `DEVIR/19_SAFT_COILOVER_AKTUATOR.md`): `cizim/Aks_Mili_Siparis_Paketi.pdf` (10 sayfa, STEP ekli; `araclar/saft_paketi_pdf.py`, `araclar/saft_step.py`), Bursa atölye aday listesi; coilover seçenekleri — **öneri A:** alt kulak ön 22 / arka 12 mm pivota → MR 0,297/0,341, 550 lb ile ≈2,1 Hz (`araclar/coilover_mr_v12.py`); MC2 aktüatörü: hazır kit yok, hazır 1500 N aktüatörler yavaş (≤25 mm/s) → SFU1605 + BK12 + 57BLDC 200 W kendin-kur ünite (1,45 kN, 125 mm/s [Hesap]), kap kavram paftası VCN-v12-445 (`araclar/mc2_aktuator_v12.py`), MC flanş sorununu da çözer; yerleşimde kremayerle çakışıyor (karar gerekli). Sipariş yok.
