# 21 — V13: 30×50 alüminyum alt iskelet ve üretime geçiş (26 Ara 2026)

## 0. Kaptanın notları (26 Ara, `girdiler/alt_iskelet_30x50_26Ara/`)
- Alt iskelet 30×50 alüminyum profile geçti. Üst taraf Ø30 boru. **İki ayrı aşama:**
  - **Aşama 1:** alt şase + salıncak + göbek, araç tekerleri üstüne oturur.
  - **Aşama 2:** üst taraf.
- Kaynak okul atölyesinde, TIG ile, ekip yapacak. Destekler azaltılacak, kaynak üretimi göz önünde tutulacak.
- Parçalar Yep Metal'de kesilecek. Her parçanın net ölçüsü ve STEP'i olacak, üretime hazır.
- Alt takım CNC'de **tek atımlık hak var**:
  - Göbek orta kısmı frezede işlenip kolları kaynaklanacak.
  - Göbek 7000 serisi alüminyum ya da çelik olacak.
  - Flanş alüminyum olacak, kaması tam seçilecek, bütün delikler birbirini karşılayacak, mm'ine kadar oturacak.
  - İçeride flanş kesinlikle oynamayacak. Disk taşıyıcı ile flanş tam oturacak, somun çıkmayacak.
- Salıncak kulakları tam kurtağzı yerlerinde ve dayanımsız. İki yol var:
  - dingil mesafesi aynı kalır, salıncak arası açılır;
  - ya da destek yerleri değişir.
- "Araçta soru işareti kalmamalı; ağırlık önemli ama üretim kolaylığı daha önemli; hata payı yok."
- İlk adımda bir kısmın bütün parçaları 3D çıkarılacak.

## 1. Dosyanın okunması [Ölçüm]
- f3d dosyaları Fusion ASM ikili B-rep (zstd zip). Okuyucu: `araclar/f3d_okuyucu/` (`sab.py` ayrıştırır, `yeniden.py` yüz döngülerini kurar, `kur.py` build123d katısı yapar, `cerceve.py` STEP üretir, `ciz.py` üstten görünüş çizer).
- `.smb` içinde Fusion'ın ara/takım gövdeleri de var. Bunlar ayıklandı: x boyu > 3000 olan kutular ve tekrar eden gövdeler atıldı.
- En son kayıt `29.f3d` (15:50) esas alındı. Ana montaj dosyası bir çapraz eksik, daha eski bir hâl gösteriyor.
- Çıktılar:
  - `out/v13/alt_iskelet_kaptan.step`: 14 katı.
  - `out/v13/alt_iskelet_kaptan.json`
  - `out/v13/cerceve_pivot_ust.png`
- **Çizim bizim araç koordinatlarında.** x = 0 ön, ön teker merkezi x 475, arka x 2475. Profil ekseni y = 0'da (üst yüz y 25, zemin −164, alt yüz yerden 139 mm).
- Geometri:
  - **Çevre halkası 30×50×2:** 30 eninde, 50 boyunda (dik). Tek gövde olarak çizilmiş, kesimde 12 parçaya bölünecek.
    - Ön dar bölüm x −15…764, dış en 530 (±265).
    - Orta bölüm x 1144…2165, dış en 1230 (±615).
    - Arka dar bölüm x 2165…2815, dış en 530.
    - Ön geçiş açılı (x 764→1144), arka geçiş basamak.
  - **30×50×2:** x 1150 enine, iki büyük çapraz (orta X).
  - **30×30×2:** ön enine x 175 / 475, arka enine x 2300 / 2600, orta enine x 1450 / 1850, ön V çaprazları, arka X çaprazları. Hacim/boy = 224 mm² = 30×30×2. ✅ **26 Ara kaptan: bilerek.** Dış çerçeve ve kabin X'i 30×50 (en dayanıklı kısım), alt şasenin geri kalanı 30×30 kare profil. Amaç: kaynak imalatını kolaylaştırmak, tekere hızlı oturmak, sağlamlık, sonra üst şaseye boru profil eklemek.
  - Toplam hacim 5101 cm³ → **≈13,8 kg** (6061, 2 mm et) [Hesap].
- `alt_iskelet_ekran.png` ekran görüntüsünde ön ve arkada dik çerçeveler (kule) görünüyor. Gönderilen f3d'lerde bunlar **yok**, yalnız taban var.

- **Tanım (26 Ara kaptan):** "alt şase" = `alt_iskelet_ekran.png`'deki bütün yapı (taban + ön/arka dik çerçeveler). "Üst şase" = sonradan eklenecek Ø30 borular.

## 2. Salıncak kulakları ↔ iskelet [Ölçüm, `cerceve_pivot_ust.png`]
- Alt iç pivotlar: z ±282, y 15. Ray dış yüzü z 265, yani pivot ekseni ray yan yüzünün 17 mm dışında, üst yüzün 10 mm altında. Ray, kulak taşımaya uygun yerde.
- Ön pivotlar x 395 / 525; enine boru x 475, ikisinin tam ortasında. Arka pivotlar x 2385 / 2565; enine borular x 2300 / 2600. **LR 2565 kulağı, 2600 kurtağzına ≈20 mm.** Kaptanın gördüğü sorun bu: kulak kaynağı ile kurtağzı kaynağının ısı etkisi bölgeleri (6061-T6'da HAZ akma ≈ %50 düşer) üst üste biniyor. Kulak da ray yan duvarını eğiyor.
- **Öneri: "destek yerlerini değiştir"** [VARSAYIM: kaptan onayı bekler]. Enine borular tam kulak eksenine alınır: ön x 395 / 525, arka x 2385 / 2565.
  - Salıncak yükü enine boruya eksenel gider, ray yan duvarı eğilmez.
  - Kulak, rayın üst ve alt yüzünü saran U-plaka (6 mm) olur. Kaynak, rayın üst ve alt yüzlerine boyuna yapılır; kurtağzı dikişinden ayrı kalır.
  - Sert noktalar, salıncaklar, paftalar, FEA ve kinematik **değişmez.**
- "Salıncak arasını aç" yolu: kol geometrisi, salıncak paftaları, FEA, mafsal açıları ve kinematiğin hepsi yeniden yapılır. Fren ve tork altında dalış/çömelme değişir. Daha çok iş ve risk demek.
- Araç tekere oturmak için üst salıncak pivotları (y 246) ve amortisör üst noktaları (y 152–189) da gerekiyor. **Bunlar Aşama 1'e girmek zorunda** (ekran görüntüsündeki kuleler).

## 3. Göbek / porya / flanş için şimdiden görülen riskler
- **Porya:** şu an 7075-T6, tek parça işleniyor. Kolları sonradan kaynaklanacaksa **7075 kaynak yapılamaz** (sıcak çatlama). Seçenekler:
  - **7020-T6:** kaynaklanabilir 7000 serisi, 5356 telle; doğal yaşlanmayla HAZ ≈ 200+ MPa'ya döner [VARSAYIM, teyit edilecek].
  - **Çelik S355J2:** okulda TIG ile en kolay, köşe başına ≈ +0,5–1 kg [VARSAYIM].
- **Flanş + kama:** 19 Ara hesabı. Ön taşıyıcıda 7075'te kama yüzey basıncı 333 MPa çıkmıştı, taşıyıcı 42CrMo4'e geçmişti; kama B 10×8×22, 152 MPa. Flanş alüminyum kalırsa, kamanın flanş tarafı bu basıncı taşımalı. 7075'te uygun; **6061'de sınırda.** Yeniden hesaplanacak.
- **"Flanş oynamasın, somun çıkmasın":**
  - Eksenel: omuz + somun sıkması.
  - Çevresel: kama + sıkı geçme (k6/H7 sınıfı).
  - Somun kilidi: taçlı somun + kopilya, ya da ikinci kontra + Loctite 270. Bunlar paftaya yazılacak.
- "Bütün delikler birbirini karşılamalı": göbek paketi için delik eşleşme ve tolerans zinciri denetimi yapılacak (tek atımlık CNC).

## 4. Plan (kaptan onayından sonra)
1. **Aşama 1a, alt iskelet V13:**
   - Kaptanın iskeleti + enine boru taşıma; gereksiz çaprazlar azaltılır.
   - Halka 12 parçaya bölünür. Yep Metal kesim listesi: her parçanın net boyu, uç açıları, parça no, tek tek STEP.
   - Kaynak sırası ve fikstür notları.
   - FEA (3 g, burulma).
2. **Aşama 1b:** salıncak kulakları (U-plaka), amortisör ve üst salıncak kuleleri, kremayer braketi.
3. **Aşama 1c:** göbek / porya / flanş / disk taşıyıcı denetimi.
   - Malzeme kararı.
   - Kama ve somun kilidi.
   - Delik eşleşme ve tolerans tablosu.
   - Tek atımlık CNC için son kontrol.
4. **Aşama 2:** üst Ø30 kafes.

## 5. Kuleli alt şase (26.12.26 f3d, arkadaşın çizimi) — `out/v13/alt_sase_v13.{step,json}`, `alt_sase_v13_sert_nokta.png`
- 32 parça, ≈19,9 kg (6061, 2 mm) [Hesap]. Okuyucu: `araclar/f3d_okuyucu/alt_sase_v13.py`.
- Fusion bileşen dönüşümleri BREP'te yok. 7 kule gövdesi z≈0'da, bir enine boru 15 mm kaçık duruyordu. Önizlemedeki simetriye göre yerlerine kondu [VARSAYIM]; arkadaş çizimi bitirince yeniden okunacak.
- **Kule dikmeleri zaten pivot eksenlerinde:** ön x 395 / 525, arka x 2385 / 2565. Üst kirişler y 246 civarında, üst pivotlarla (y 246) uyumlu.
- **Eksikler:**
  - Amortisör üst noktalarında eleman yok. Ön SH_U (483; 189; ±249), iki dikmenin arasında. Arka SH_U (2342; 152; ±250), 2385 dikmesinin önünde. Kulelere amortisör üst kirişi ya da braketi eklenecek.
  - Taban enine boruları hâlâ x 175 / 475 / 2300 / 2600'de, dikmelerin altında değil.

## 6. Salıncak kulağı karşılaştırması (26 Ara, kaptan: "kulaklar kaynak yerinden kırılır gibi; içi dolu kalın / U şeklinde bağlı değerlendirelim")
- Model `araclar/v13_kulak_fea.py`, sonuçlar `out/v13/kulak/`:
  - 360 mm 30×50×2 ray + 200 mm enine boru + bir çatal kulak (aralık 24 mm [VARSAYIM], M10).
  - Ray uçları ve enine boru ucu sabit; 6061-T6.
- Yük, pivot başına [Hesap, arka zarf 3 g + 0,8 g fren, `out/fea_v12/arka/yukler.json`, iki pivota eşit]:
  - L1 = [1260; −560; 2035] N: yanal/dikey, kulağı dışa çeker.
  - L2 = [2250; 0; 500] N: 1 g fren boyuna (`susp_yukler` ön 1 g fren pivotu 2250 N).
- **Kaynak bölgesi ölçütü:** 6061-T6 kaynak etkisi bölgesinde akma ≈105 MPa (kaynaksız 240) [VARSAYIM: Al tasarım el kitabı değeri]. Hedef ≤ 70 MPa (SF 1,5).
- Bölge en büyük gerilmesi (MPa, L1 / L2) [Hesap, `bolge_ozet.json`]:
  | Varyant | Rayda kulak çevresi | Kurtağzı (enine boru girişi) | Kulak | Ray sehimi mm |
  |---|---|---|---|---|
  | V1 ayrı 5 mm kulak, kurtağzı 35 mm ötede (şu anki gibi) | **328 / 422** | 204 / 49 | 174 / 245 | 0,38 / 0,53 |
  | V2 ayrı 6 mm kulak, enine boru eksende | **296 / 364** | 182 / 64 | 140 / 185 | 0,28 / 0,39 |
  | V3 U kelepçe 6 mm (rayı üst-yan-alt sarar, kulaklar bağlı) | 35 / 38 | **132** / 49 | 39 / 59 | 0,13 / 0,11 |
  | V4 U + dolu 10 mm kulak | 35 / 37 | **128** / 46 | 21 / 27 | 0,12 / 0,06 |
  | **V5 U kelepçe 6 mm + pivot hizasında enine boru 30×50** | **26 / 35** | **41 / 25** | 42 / 58 | 0,09 / 0,10 |
- Okuma:
  - Ayrı plaka kulak 2 mm ray etini kulak dibinden yırtar. Kaptanın korkusu doğru (V1/V2 kaynaksız akmayı bile aşıyor).
  - U kelepçe yükü rayın üst ve alt yüzlerine yayıyor: 10 kat düşüş.
  - Dolu/kalın kulak (V4) kaynak bölgelerine katkı yapmıyor, yalnız kulağın kendisini rahatlatıyor. Gerek yok.
  - Kalan sıcak nokta, 30×30 enine borunun 30×50 rayın ince yan duvarına ortadan girmesi. Pivot hizasındaki enine boru 30×50 olunca, yani duvarlar hizalanınca, 41 MPa'ya iniyor.
- **Öneri V5:**
  - Pivot istasyonları kapalı çerçeve olur: taban enine 30×50 + iki kule dikmesi + üst kiriş. Ön x 395 / 525, arka x 2385 / 2565.
  - Kulak: 6 mm U kelepçe (rayın üst, yan ve alt yüzünü sarar, kulaklar ona kaynaklı), kulak 6 mm.
  - Bütün kaynak bölgeleri ≤ 41 MPa → kaynak bölgesi akmasına SF ≥ 2,5.
  - Kurtağzı iç köşesinde tekil tepe 65 MPa (SF 1,6, tekil).
  - 4 enine boru 30×50 olur; kalan 30×30 kuralı bozulmaz.
  - Sert nokta / salıncak / pafta değişmez.
- **Salıncak arasını açmak:** kulakları kurtağzından uzaklaştırır, ama kulak tipini düzeltmez (V1 ↔ V2 farkı küçük: 328 → 296). Kol geometrisi, salıncak paftaları (210/220/230/240), FEA, mafsal açıları ve kinematik yeniden yapılır. Önerilmez.
- Açık: yorulma (kaynaklı Al) bu statik zarfla ölçülmedi; kaynak sırası ve fikstürde U kelepçenin önce puntalanması paftaya yazılacak.

## 7. V5 uygulandı + eksikler eklendi + tekerli montaj (27 Ara, kaptan: "olur, başka eksik yoksa ekleyelim; tekerlere oturmuş alt şaseyi görmek istiyorum")
- Model: `src/alt_sase_v13.py`, girdisi `out/v13/alt_sase_v13.step`.
  - Çıktı `out/v13/alt_sase_v13_V5.{step,json}`: 57 parça, ≈24,8 kg (6061) [Hesap].
  - Görüntüler `rapor/v13_alt_sase/` (6 görünüş, `araclar/v13_alt_sase_render.py`).
  - Tekerli GLB: `out/v13/alt_sase_v13_tekerli.glb` (V12 01b süspansiyon/direksiyon/teker + 01c tahrik).
- **Yapılan değişiklikler** (arkadaşın kuleli çizimine göre):
  - Taban enine x 175 / 475 / 2300 / 2600 kalktı. Yerine **30×50×2 enine** x 395, 525, 2385, 2565 (pivot istasyonları) ve **30×30×2 enine** x 290 (kremayer braketi tabanı) geldi.
  - **Dikmeler amortisörden açıklık için kaydırıldı** [Ölçüm, B-rep mesafesi]:
    - Ön arka dikme x 525 → 550: amortisöre 20,7 mm. Eskisi değiyordu.
    - Arka ön dikme + üst enine x 2385 → 2410: 16,6 mm. Eskisi alt kısımda değiyordu.
    - Ön dikmenin üst ucu, eğimli kirişe açılı kesimle oturur.
  - **Arka yan kiriş 30×50** (x 2165–2785, y 206–256, z ±250), arka üst pivotlar ve amortisör askısı için. Dikmelerde bölünür.
  - **Kulak = 6 mm U kelepçe** (16 adet, alt + üst pivot). Çatal aralığı 44 mm (V12 salıncak yuvası 36 + 2×4 ara burç [Ölçüm, 01b STEP]), kulak 6 mm, M10.
    - Yuva, ray yüzüne yalnız 2 mm uzakta. Bu yüzden yan plakanın iki kulak arası kesik; üst ve alt kanatlar tam.
    - Dikme ayağında/başında kanatlar dikmenin iki yanına bölünür.
  - **Amortisör üst askısı** (4 adet): kirişin altına sarılı 6 mm askı + iki kulak, çatal 42 (göz 36) [Ölçüm].
    - Ön askı üst kirişten (göz 46 mm aşağıda), arka askı yeni 30×50 yan kirişten (54 mm).
    - Dış yan plaka yok, çünkü üst salıncak yuvası oraya giriyor.
  - **Kremayer braketi:** x 290 enine üstünde 50×97×30 blok, Ø39 yuva (Kaz gövdesi Ø38).
- **Çakışma denetimi** [Ölçüm, B-rep, >1 mm³]: şase ↔ süspansiyon / teker / rotil / rot / kremayer / direksiyon / motor-diferansiyel / kardan / aks: **0**. Kalanlar, eski şaseye göre yerleşmiş ve yeniden bağlanacak parçalar:
  - motor asma kulakları P2 (eski enine yerlerine göre),
  - MC2 motorlu ana silindir braketi (halkayla 3600 mm³),
  - oransal valf braketi (x 525 enine),
  - akü kutusu/tepsisi (arka halka ve x 2565 enine),
  - kablo ve fren hatları, eski montaj braketleri.
  - Bunlar Aşama 1 bitmeden yeni şaseye göre yerleştirilecek.
- **Kulak FEA son hâl** (`out/v13/kulak/`, V6–V7):
  - V6 (yan plaka ve kanatlar kulak arasında kesik): kesik köşesinde 400–443 MPa tekil çentik. Reddedildi.
  - **V7 (yalnız yan plakanın ortası kesik, kanatlar tam)**, tekil köşelerden 3 mm uzakta: rayda 33 / 39, kurtağzında 46 / 23, kulak kökünde 41 / 60 MPa (L1 / L2). Kaynak bölgesi akmasına (≈105) **SF ≥ 1,75** [Hesap].
  - Kesik köşesinde tekil tepe 148–150 MPa var. **Paftaya: kesik köşeleri R3, kulak kökü ↔ kanat köşesinde dolanan a4 dikiş.**
- **Açıklar:**
  - Hareket taraması yapılmadı, yalnız statik konum. Arka amortisör ↔ dikme 16,6 mm; ön üst salıncak ↔ dikme 2 mm (yuva eş eksenli, dönmede değişmez).
  - Direksiyon kolonu yatağının (x 970, y 416) desteği yok, Aşama 2 / gösterge kemeri.
  - Ön üst kirişin kırılma noktası (x 525) UR kelepçesinin altında. Öneri: düz kiriş x ≥ 580'e uzatılsın, eğim dikmeden (x 550) sonra başlasın (arkadaşla konuşulacak).
  - Arkadaşın çizimi bittiğinde f3d yeniden okunacak (z kaçıklıkları).
  - Kesim listesi (Yep Metal): alt taraf bitince.
