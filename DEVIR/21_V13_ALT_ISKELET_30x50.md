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
