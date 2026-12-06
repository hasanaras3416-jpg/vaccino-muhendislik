# Vaccino 26/27: dışarıdan mühendis ve tasarımcı incelemesi (Rev C, 2 Aralık 2026)

Bu incelemede araca, projeyi ilk kez gören biri gibi baktım. Amaç "kusursuz" demek değil; teknik muayeneden, imalattan ve yönetim sunumundan önce açık kalan noktaları önem sırasıyla listelemek.

## 0. Yeniden koşulan testler (hepsi geçti)

| Test | Sonuç |
|---|---|
| Çakışma (mekanik montaj, 276 parça) | 0 ortak hacim |
| Boşta parça taraması (272 parça, yaylar hariç) | Tek bağlı yapı, boşta parça yok |
| Direksiyon × süspansiyon (9 durum) | En küçük açıklık 32,9 mm; bump steer 0,002° |
| Animasyon: anahtar kareler | Bütün eklem noktalarında 0,0000 mm |
| Animasyon: ara kareler (oynatıcının gördüğü) | ≤ 0,29 mm |
| MuJoCo: oturma, hızlanma, dönüş, fren | Ön aks %42,8 · 1,03 m/s² · R 10,15 m · 0,85 g |
| MuJoCo sürüş turu / RViz çekirdeği | v_max 26,8 / 26,1 km/sa, iki ortam tutarlı |
| Sürüş çekirdeği birim testleri | 3/3 |
| Göbek FEA (Rev B, en küçük garanti akma) | Hepsinde SF ≥ 2,2 |

## 1. Mühendis gözüyle: muayeneden ve imalattan önce kapanmalı

**A. Henüz tasarlanmamış ya da yer tutucu olanlar**

1. **Fren sistemi (Madde 51).** Kaliper seçilmedi (zarf model), ana silindir ve pedal kutusu yer tutucu, fren hatları çizilmedi. Hidrolik çift devre, park freni ve %20 rampada durma testi bekliyor.
   - Poryadaki kaliper kulağı delikleri (2× M8) kalipere göre teyit edilmeli.
   - *Önerim: sıradaki mekanik iş bu olsun.*
2. **Motor ve diferansiyel.** Datasheet yok. Ölçülmesi gerekenler:
   - motor ekseninin aks eksenine göre konumu (110 mm önde, aynı yükseklikte varsaydım),
   - gövdedeki dişli deliklerin konumu (PCD 62 varsaydım),
   - boşta devir ve kama diş sayısı.

   Bunlar asma plakasının, aks boyunun ve dişli oranının girdisi.
3. **Coilover modeli.** DNM RCP2S 190×51 varsayıldı (göz 22 mm, M10). Başka ürün seçilirse göz genişliği ve braketler değişir.
4. **Dış kabuk yok.** Doğrudan kabuğa bağlı maddeler:
   - 46b: tekerler üstten örtülmeli,
   - 46f: sabit tavan,
   - 28: 90° görüş ve aynalar,
   - 52: silecek ve havalandırma,
   - çekme kancası gövde altında kalmalı (burun x ≤ −70 mm'ye uzanmalı).

**B. Hesabı yapılmamış bağlantılar (el hesabı yeter, yarım gün)**

5. **Kemer bağlantı kulakları ve D8 omuz borusu.** Madde 29 kemerin ana yapıya bağlanmasını istiyor. Kulakların dayanımı hesaplanmadı. Kemer yükleri FIA uygulamasında ~10–15 kN mertebesinde; 5 mm 6061 tek kulak bu yük için ince kalabilir. Bel kulaklarına çelik takviye ya da çift kulak gerekebilir.
6. **Kremayer ayakları ve kolon yatağı askısı.** Statik olarak yeterli görünüyor; simit torku ve rot kuvvetleri için hesap yok.
7. **Salıncak şase kulakları.** Gövde kulakları ve cıvatalar için ayrı bir FEA yok.
   - 5 mm 6061 kaynaklı kulakta kaynak bölgesi dayanımı 103 MPa.
   - 3g çukur yükünde çift kesme ve kulak ezilmesi kontrol edilmeli.

**C. Yorulma ve kaynak**

8. **Kaynak bölgesi.** 6061-T6 kaynaklı şasede ısıdan etkilenen bölge dayanımın ~%40'ına düşüyor; şase analizinde bu kullanıldı. Ancak süspansiyon kulaklarının boruya kaynak dikişi için yorulma değerlendirmesi yok.
9. **Arka flanş rulman omzu.** Kötümser mesnet modelinde SF 1,94. Malzeme sertifikasında Rp ≥ 650 MPa şartı yazıldı; sipariş bu şartla verilmeli.

**D. Dinamik ve sürüş**

10. **Direksiyon oranı.** Kilitten kilide 1 tur varsayımı çok çabuk; sürücüye 25 km/sa'te hassas gelebilir. Kremayer seçilince oran netleşmeli (1,5–2 tur önerilir).
11. **Dönüş yarıçapı.** Dış teker için kinematik ölçümde 5,43 m, basit Ackermann modelinde 5,76 m; Madde 47 sınırı 6 m, pay az. Ölçüm noktası Shell'e sorulmalı.
12. **Lastik viraj rijitliği.** Bilinmiyor; simülasyonda varsayım. Michelin'den Fz–Cα verisi istenmeli.
13. **Motor devir sınırı.** Simülasyonda yok. Kontrolcü 450 dev/dk'da torku kesmeli.

**E. İmalat ve test**

14. **Şase fikstürü.** 105 boru, kesim listesi ve balık ağzı geometrisi hazır, ama kaynak fikstürü çizilmedi. Hardpoint toleransı (±0,5 mm) için şart.
15. **Göbek imalat maliyeti.** Ön porya için 120 mm blok, kollu merkez için 65 mm levha gerekiyor. Pahalı ve ağır ham malzeme; v3 düz porya ve ayrık kollu merkez önerisi duruyor (yaklaşık %60 daha az ham malzeme).
16. **Fiziksel testler.** Sürücü 10 sn tahliye (Madde 30), 700 N çatı yükü (26d), kemer ve kanca çekme testleri. Muayene öncesi prova yapılmalı.

## 2. Tasarımcı gözüyle

1. **Oranlar.** Kabin kutu formunda, burun alçak ve uzun. Kabuk tasarımında şase tepe hattı (y 965) ile burun kafesi (y 250) arasında kademeli bir geçiş görsel olarak "kamyonet" etkisi yaratabilir. Kabuk, çatı rayından buruna tek bir yayla inmeli.
2. **Görüş.** A-direkleri ve çatı X'i sürücünün üst görüş alanında. Kabuk ve cam çizilirken sürücü göz noktasından (KASK) görüş konisi kontrol edilmeli (Madde 28).
3. **Kapı.** Çizimden çıkarıldı ama açıklık 970×920 mm ve şablonu rahat geçiyor. Kabukla birlikte kapı çizgisi şasedeki dikmelere (x 1150 / 1985) hizalanmalı.
4. **Sunum dili.** Görsellerde renk yerine malzemeye göre gri tonlar kullanıldı. Kabuk gelince tek bir marka rengi ve alt takım için koyu gri önerilir.
5. **Koltuk ve kemer.** Kontur koltuk ve 5 noktalı kemer profesyonel görünüyor. Kemer renginde marka ya da FIA standardı (kırmızı/siyah) seçilebilir.

## 3. Elektronik aşamasına geçmeden gerekenler

- **Bileşen listesi:**
  - SEM-G4 motor sürücü (yeri ve ölçüsü belli),
  - BMS,
  - Shell joulemetresi,
  - acil durdurma butonları (iç ve dış, Madde 37),
  - ADC sensör paketi,
  - farlar, stop ve sinyal lambaları,
  - korna,
  - ADC lambası (IV-412).
- **Akü:** 48 V paketin hücre dizilimi, kapasitesi ve ölçüleri (akü kutusu yeri x 2575–2795).
- **Ekibin hazır şemaları:** varsa onların üzerine kurarız.
- **Plan:** önce blok diyagram (güç / sinyal / iletişim), sonra şaseye ölçülü yerleşim, en son kablo güzergâhları ve demet çizimi (kesit, uzunluk, konnektör).
