# Vaccino ana şase v3.1 — üretim öncesi analiz, doğrulama ve şartname uyumu
Tarih: 30 Kasım 2026 · Malzeme: **Ø30×2 Al 6061-T6** · Başlangıç: 27 Kas STEP (Fusion) · Yöntem: CAD (build123d) + 3B kiriş FEM + bağımsız FEM doğrulaması + kritik düğüm katı FEA (CalculiX) + teker/kask/yerleşim taramaları
Etiketler: **[Ölçüm]** CAD/FEM'den hesaplandı · **[Tartı]** ekip tartısı · **[Varsayım]** doğrulanmalı

## 0. Özet
- 27 Kas çizimi Ø30×2 ile 1g yükleri taşıyor. Ama 3g çukurda kaynak bölgesi akıyor (pay 0,82), burulma çok düşük (196 N·m/°) ve arka teker kuyruk köşegenleriyle çakışıyor.
- **v3.1:** dingiller ön x=475 / arka x=2475 (**L=2000**), **iz ön ve arka 1010**. Tüm yük durumları geçiyor, burulma **669 N·m/°**.
- v3'e göre iki düzeltme var:
  - **Bölme çerçevesi (D15):** arka iz 875 → 1010. Arka salıncak 165 → ≈227 mm, ön ile aynı geometri.
  - **Çatı X'i ön yarıya alındı (D13):** tam boy X kaskın üstünden geçiyor ve Madde 26b'nin 50 mm şartını sınırlıyordu.
- **Doğrulama:** kiriş çözücüm bağımsız bir kütüphaneyle (PyNite) 10⁻¹¹ mm farkla aynı sonucu veriyor. Kritik düğümün katı FEA'sı nominal gerilmeyi doğruluyor, ama 6 borunun birleştiği köşelerde yerel yığılma gösteriyor: 3g çukurda milimetre boyutunda yerel akma var, köşebentle %67 azalıyor (bölüm 5).
- Şase 17,0 → **26,6 kg**. Bunun ≈24,6 kg'ı kural/işlev/dayanım için şart. Kalan ≈2 kg yalnız burulma hedefi için (bölüm 4).

## 1. Kabul ölçütleri
Kaynaklı 6061-T6 akması **103 MPa** (Aluminum Design Manual, welded Ftyw = 15 ksi). Kaynaksız boru gövdesi 241 MPa.
| Durum | Ölçüt | Kaynağı |
|---|---|---|
| 1g işletme (tam araç, 0,8g fren, 0,8g viraj) | SF ≥ 2,0 | mühendislik uygulaması |
| Madde 26d 700 N, 29d 200 N, 46j çeki | kalıcı şekil değişimi yok (SF ≥ 1,0); hedef ≥ 1,5 | **şartname** + benim hedefim |
| 3g çukur | SF ≥ 1,0 | mühendislik uygulaması |
| Burulma | ≥ 3 × yay roll rijitliği ≈ 600 N·m/° | öneri, **kural değil** |
| Teker–boru | ≥ 25 mm (±25 mm süspansiyon, ±24,5° direksiyon) | öneri; şartname yalnız "temas etmemeli" (48b) |
| Kask–boru | ≥ 50 mm | **şartname** (26b) |

## 2. Hesaplar ne kadar kesin?
| Kontrol | Sonuç |
|---|---|
| Konsol kiriş, analitik PL³/3EI | birebir |
| Bağımsız çözücü (PyNite), 3 yük durumu | gerilme farkı %0,000, yer değiştirme farkı 1,6×10⁻¹¹ mm |
| Kuvvet dengesi (yük = tepki) | hata 0,0000 N |
| 1 m boru kütlesi (mesh birleşimi) | 0,475 kg, analitikle aynı |

Matematik doğru. Belirsizlik **varsayımlarda**:
- **Yükler:** 3g, 0,8g, 500 N·m seçimleri literatür değerleri. Parça kütleleri ve yerleri kısmen tahmin.
- **Kaynak akması:** 103 MPa standarttaki en düşük değer. Gerçek kaynak kalitesine bağlı.
- **Mesnetler:** süspansiyon çemberi taban düğümleri. Gerçekte yükler salıncak kulaklarından gelir.
- **Kiriş modeli düğümdeki yerel gerilme yığılmasını göstermez.** Bunun için kritik düğüm katı FEA ile ayrıca çözüldü (bölüm 5).
- **Son kanıt fiziksel test** (bölüm 9).

## 3. v3.1 değişiklikleri
| Kod | Değişiklik | Neden | Ek kütle* |
|---|---|---|---|
| D1 | Kuyruk köşegenleri (2150,y400/550,z±600)→(2800,y300,z±250) kaldırıldı | Arka teker çakışması (−15 mm) | −1,4 kg |
| D2 | Kuyruk tepe düğümleri x 2600→2680 | Bagaj 500 mm boyu (460→530) | — |
| D3 | Ön süspansiyon çemberleri x=395/525 | Salıncak + amortisör bağlantısı | 0,94 |
| D4 | Arka süspansiyon çemberleri x=2385/2565 | Aynı | 1,04 |
| D5 | Kuyruk yan çaprazı (2565,0)→(2800,300) | Kaldırılan köşegenlerin yerine | 0,36 |
| ~~D6~~ | ~~Yan eşik rayı y=300 + V çapraz~~ → **v3.2: kaldırıldı** (kapıyı kapatıyordu); yerine D16 ayak yanı çaprazı | Kapı açıklığı | −2,06 / +0,46 |
| D7 | x=2150 taban enine | Bölme sacı (27) | 0,24 |
| D8 | Omuz kemeri borusu x=2150, y=550 | 29 | 0,57 |
| D10 | Burun taban X çaprazları | Burulma, pedal tabanı | 1,05 |
| D11 | Koltuk rayları x=1450/1850 | 3g dayanımı | 1,14 |
| D12 | Burun yan kafesi z=±250 | Burulma + 3g dayanımı, üst salıncak rayı | 1,40 |
| D13 | Çatı **ön yarı** X (x 1255–1702) | Burulma; kask üstü açık (26b) | 0,74 |
| D14 | Çeki kancası boyuna borusu | 46j | 0,13 |
| **D15** | **Basamak köşegeni kaldırıldı; x=2150 bölme düzleminde dikme + y=300 ray + çapraz** | **Arka iz 875→1010** (salıncak/aks boyu) | 1,20 |
| ~~D9~~ | Çatı orta enine borusu, denendi, çıkarıldı | Katkısı yok, kaynağı yük noktasına getiriyor | — |
*eksen boyu × 0,475 kg/m

## 4. Her kilo gerçekten gerekli mi? (v3.1'den tek tek çıkarma) [Ölçüm]
| Çıkarılan | Tasarruf | Burulma | 3g SF | Hüküm |
|---|---|---|---|---|
| — (v3.1 tam) | — | 669 | 1,16 | |
| D11 koltuk rayı | 1,14 | 665 | **0,69 ✗** | **Şart** (dayanım) |
| D12 burun kafesi | 1,40 | **375** | **0,98 ✗** | **Şart** (dayanım + burulma) |
| D6 yan eşik | 2,06 | **510** | 1,23 | **Şart** (yan çarpma 26a + burulma) |
| D3 / D4 çemberler | 0,94 / 1,04 | 456 / 638 | 1,17 / 1,15 | **Şart** (süspansiyon bağlantısı) |
| D7, D8, D14, D15 | 0,24 / 0,57 / 0,13 / 1,20 | 656 / 663 / 669 / 584 | ≥1,15 | **Şart** (kural 27, 29, 46j; D15 arka iz) |
| D13 çatı ön X | 0,74 | 535 | 1,16 | Burulma hedefi için |
| D10 burun taban X | 1,05 | 592 | 1,16 | Burulma hedefi için (+pedal tabanı) |
| D5 kuyruk çaprazı | 0,36 | 654 | 1,15 | Tavsiye (kuyruk yan yüzünü kapatır) |
| **Asgari (D5, D10, D13 yok)** | **2,15** | **467** | 1,15 | Tüm dayanım/kural ölçütleri geçer; burulma 2,3 × roll |

Sonuç: 26,6 kg'ın ≈24,6 kg'ı kural, işlev veya dayanım için şart. Kalan ≈2 kg (D5, D10, D13), burulmayı 467 → 669 N·m/°'ye çıkarıyor. Bu **ekibin kararı**: Mileage'da kütle önemli, ama düşük burulma rijitliği süspansiyon ayarını zorlaştırır. Benim önerim tutmak.

## 5. Kritik düğüm katı FEA (1150, 0, ±600 — kabin ön taban köşesi, 6 boru)
Kiriş modelinde en yüksek gerilmeli düğüm burası (3g'de 89–91 MPa). Altı Ø30×2 boru tek noktada birleşiyor.

**Model:**
- 150 mm saplamalı katı model, C3D10, ≈161 bin eleman, CalculiX 2.23.
- Uçlar rijit bağlantıyla referans düğümlere bağlı. Kiriş modelinden gelen 3g kuvvet ve momentleri bu düğümlere uygulandı; taban rayı ucu sabit.
- Düğüm merkezi dolu Ø30 küre (kaynak kümesi yaklaşımı). **Kaynak dikişi modellenmedi**, borular arası iç köşeler keskin.

**Alt modelin doğru yüklendiği:** saplama gövdelerinde katının %99'luk gerilmesi ≈60 MPa, kiriş modelinin aynı kesitteki nominali en çok 61,4 MPa. ✓

| | Köşebentsiz | Köşebentli (taban + yan, 3 mm) |
|---|---|---|
| Düğüm çevresi %99'luk gerilme | 92 MPa | **76 MPa** |
| Tepe (keskin iç köşe, mesh'e bağlı) | 295 MPa | 287 MPa |
| Tepeden 4–10 mm uzakta en yüksek | 222 MPa | 180 MPa |
| Akma (103 MPa) üstü hacim | 435 mm³ | **145 mm³ (−%67)** |
| Yerel akmanın başladığı yük (10 mm dışı değerle) | ≈1,4 g | ≈1,7 g |

**Yorum (dürüst):**
- Kiriş modeli bu düğüm için 3g'de SF 1,16 diyor; katı model, boruların birleştiği keskin köşelerde **yerel** gerilme yığılması gösteriyor. Akma üstü bölge 0,15–0,44 cm³, yani milimetre boyutunda.
- 1g işletmede tepe bile 95 MPa'nın altında: normal sürüşte yerel akma yok. 3g çukurda bu küçük bölgelerde yerel akma olur, ama yapı bütünüyle kalıcı şekil değiştirmez (çevre gerilmesi akmanın altında).
- Bu yığılma **yorulma** açısından önemli. Altı borunun tek noktada birleştiği düğüm, kaynak dikişinin geometrisine en duyarlı yer.
- Modelde köşebentin sivri ucu (1230, 29, 600) kendi başına 152 MPa yaptı: **köşebent uçları R≥10 mm yuvarlatılmalı**.

**Öneri:**
1. Bu düğüme (ve aynalısına) **iki düzlemde, uçları yuvarlatılmış 3 mm köşebent**.
2. Kaynakçıya: köşeleri dolduran düzgün iç köşe dikişi, uçlarda dikiş bitirmeme (krater çatlağı riski), penetrant muayenesi.
3. Sonraki adım (önerim): bu düğümde boru uçlarını 30–40 mm kaydırarak birleşen boru sayısını 6'dan 4'e indiren detayın aynı yöntemle çözülmesi.

## 6. Sonuçlar — STEP ve v3.1 (Ø30×2) [Ölçüm]
| Durum | 27 Kas STEP σ / SF | **v3.1 σ / SF** |
|---|---|---|
| Tam araç 1g | 42,0 / 2,45 | **29,7 / 3,47** ✓ |
| Tam araç 3g çukur | 125,9 / **0,82 ✗** | **89,1 / 1,16** ✓ |
| 1g + 0,8g fren | 45,6 / 2,26 | **30,1 / 3,42** ✓ |
| 1g + 0,8g viraj | 47,0 / 2,19 | **31,4 / 3,28** ✓ |
| Burulma 500 N·m | 83,1 / 1,24 | **46,0 / 2,24** ✓ |
| **Burulma rijitliği** | 196 N·m/° | **669 N·m/°** ✓ |
| Eğilme rijitliği (koltuk) | 175 N/mm | **353 N/mm** |
| 700 N arka / ön halka tepe ↓ | 3,28 / 2,83 | **2,58 / 2,58** ✓ |
| 700 N çatı X düğümü ↓ | — | **2,49** ✓ |
| 700 N çatı yan rayı ortası ↓ | 1,79 | **1,31** ⚠ (78 MPa < 103: kural geçer; hedef 1,5 için bu düğüme köşebent) |
| 700 N halka köşeleri yanal/boyuna | en düşük 1,63 | en düşük **2,76** ✓ |
| Çeki kancası 2,9 kN düz / 30° | — | 5,56 / 1,82 ✓ |
| Omuz kemeri 2×200 N | — | 2,32 ✓ |

## 7. Şartname uyumu — madde madde (2027 Bölüm I + Bölüm IV)
✓ = modelde doğrulandı · ◐ = şase hazır, parça/gövde ile tamamlanacak · ⚠ = karar/ölçü bekliyor
| Madde | Şart | Durum | Nasıl doğrulandı / not |
|---|---|---|---|
| 20 | Sürücü ≥70 kg; balast metal plaka/disk, sürücü bölmesi dışında, ≤3 yer, ≥7 mm mühür deliği | ◐ | Balast plakası burun X düğümünde (285,0,0), x=525 ön bölmesinin önünde |
| 25a-ii | Gövde önü–ayak ≥100 mm | ✓ | Ayak x≥560, burun x=0 → ≥560 mm |
| 25j | Sağlam taban | ◐ | Taban boruları + 1 mm sac. Ayak bölgesinde 1,5 mm veya takviyeli sac önerilir |
| 26a | Ön/yan çarpma, devrilme koruması | ✓/◐ | Burun kafesi (D12), iki halka + çatı, taban yan rayı. v3.2'de yan eşik yok: kapı içine yan darbe kirişi önerilir |
| **26b**| **Kask çevresinde ≥50 mm** | ✓/⚠ | **2 Ara düzeltmesi:** önceki tarama yalnız borulara bakıyordu; çatı paneli (y≈963) eklendi. Kalça 180 mm + 25–35° duruşta kask çatıya girer/50 mm altında kalır ✗. **Gerekli:** kalça ≤120 mm ve sırt ≥35° (ör. kalça 110, 35°, x=1450: çatı 120 / boru 152 / bölme 123 mm ✓). Koltuk buna göre alçak ve yatık seçilmeli |
| 26c | Koruma omuzlardan geniş | ✓ | Çatı rayları 640 mm aralık, omuz ≈450 |
| **26d** | **700 N, kalıcı şekil değişimi yok** | ✓ | 9 yük noktası/yönü, en düşük SF 1,31 (köşebentle ↑) |
| 27 | Rijit, alev geçirmez bölme | ◐ | x=2150 çerçeve (D7+D8+D15) + sac (çelik veya Al + yangın bariyeri) |
| 28 | 90° görüş, aynalar | ⚠ | A-direkleri yerinde; sürücü oturtulunca kontrol |
| 29 | 5 noktalı kemer, ana yapıya; omuz bağlantısı omuz üstünün altında; 200 N | ✓/⚠ | D8 y=550 < omuz (y≈570–700). 200 N SF 2,3 ✓. Kesin yükseklik koltuk gelince |
| 30 | İki kapıdan <10 sn çıkış | ◐ | Kapı izdüşümü ≈970×620; fiziksel test |
| 34f | Dönen parçalara (dişli, aks) muhafaza | ◐ | Diferansiyel/aks muhafazası braketleri arka çemberlerde |
| 37 | İç + dış acil durdurma | ◐ | Dış buton braketi kuyrukta |
| 45a | Yükseklik 1000–1300 | ✓ | Şase tepe y=965 → zeminden 1100 (+gövde) |
| 45b | Genişlik 1200–1300 (ayna hariç) | ✓/◐ | Şase 1230, teker dışı 1100; gövde 1230–1300 arası tutulmalı |
| 45c | Boy 2200–3500 | ✓ | Şase 2830 (+gövde) |
| 45d | İz ön ≥1000, arka ≥800 | ✓ | **1010 / 1010** |
| 45e | Dingil mesafesi ≥1200 | ✓ | 2000 |
| 45f | Bölme yüksekliği ≥880, omuz genişliği ≥700 | ✓ | İç yükseklik ≈916; omuz hizasında iç genişlik ≥960 |
| 45g | Yer yüksekliği ≥100 (sürücü + balast ile) | ✓/◐ | Tasarım 120 mm (teker merkezi y=115); süspansiyon ayarıyla korunmalı |
| 45h | ≤225 kg (sürücü hariç) | ✓ | ≈147 kg tahmin |
| 46b | Gövde tekerleri üstten tamamen örter | ◐ | Gövde tasarımı |
| 46d | İki kapı, ≥500×800 şablon | ✓ | v3.2: kapı tabandan çatıya, açıklık ≈970 × 920 |
| 46f | Sabit tavan | ◐ | Çatı rayları + ön X taşıyıcı |
| **46h** | **Bagaj 500×400×200 (U×Y×G), rijit, dışarıdan erişim, tabanlı ve yan duvarlı** | ✓ | x2167–2667, y316–716, z±100; borulara en yakın 1 mm (tabanı y=300 rayına oturuyor). **ADC için şart değil (Bölüm IV 402b-v), Mileage için şart** |
| 46j | Ön çekme kancası, araç ağırlığı, ≥30 mm ağız, rijitse gövde altında | ✓ | D14, 2,9 kN SF 5,6 |
| 47 | Dönüş yarıçapı ≤6 m (dış teker) | ✓/⚠ | L=2000: dış 19,8°/iç 23,8°, stoper 24,5°. Ölçüm noktası Shell'e sorulacak |
| 48a | Jant 14–18" | ◐ | 16" hedef |
| 48b | Teker sürücüden bölmeyle ayrılır, şasiye/gövdeye değmez | ✓/◐ | Teker–boru ön 38,8 / arka 60 mm. Burun yan kafesi (z=±250) bölme sacını taşır |
| 49 | Lastik genişliği ≥80 | ◐ | Lastik seçimi |
| 51 | 4 diskli hidrolik, tek pedal, ana silindir rijit bağlantı, park freni | ◐ | Pedal/ana silindir braketi burun taban X'inde |
| 52 | Silecek, havalandırma | ◐ | Gövde |
| 56 | Enerji ölçer erişilebilir | ◐ | Kuyruk servis kapağı |
| **57** | **Batarya bölmenin arkasında, sürücü bölmesi dışında; altında kesintisiz metal tepsi (hafif Al kabul değil)** | ✓ | Akü x2575–2795; çelik tepsi x=2600/2800 borularında, yalıtımlı cıvata |
| IV-412 | Turuncu ADC lambası (araç üstü, 50 m'den her yönden görünür) | ◐ | Çatı X düğümü (1479, 946, 0) |
| IV-412f | İki el güvenlik cihazı (simitten bağımsız) | ◐ | Kabin braketleri |
| IV-402b | ADC istisnaları: korna, dead-man, bagaj, amaca özel kontrolcü şart değil | — | Mileage'a girilecekse yine gerekli |

## 8. Dingil, iz ve arka salıncak
- **Önceki arka iz 875 neden kötüydü?** Teker merkezi z=437; şase kuyruğu z=±250 → alt salıncak ≈165 mm. Kısa kolda kamber kazancı hedef dışı (−0,82°/25 mm). Aks mili çok kısa ve teker kabin basamağındaki köşegene sıkışık (36 mm).
- **v3.1 çözümü (D15):** basamak köşegeni kaldırıldı, bölme düzlemine çerçeve kondu. Arka teker x=2475'te iz 875–1010 aralığında her değerde **60 mm** boşlukta.
- **Öneri: arka iz 1010, ön ile aynı.**
  - Arka alt salıncak (250,15)→(≈477,15): **≈227 mm**. Üst salıncak (250,246)→(≈445,270): ≈195 mm. Bölüm 19.2'deki ön geometrinin aynısı: roll merkezi ≈36 mm, kamber kazancı ≈−0,7°/25 mm.
  - **Ön ve arka köşe parçaları (salıncak, porya, rotil) aynı olabilir**: imalat ve yedek parça yarıya iner.
  - Aks mili, diferansiyel çıkış flanşı ±120 mm kabulüyle ≈320 mm. ±25 mm harekette mafsal açısı ≈4,5°: sabit/kayar CV mafsallar için rahat. **Gerçek diferansiyel ölçüsü gerekli.**
  - Yanal devrilme eşiği 1,20 g → 1,28 g.
  - Toplam genişlik teker dışı 1100 mm (≤1300 ✓).

## 9. Üretim öncesi kararlar
1. **L=2000 (ön 475 / arka 2475), iz 1010/1010** onayı. Madde 47 sorusu Shell'e.
2. **Koltuk:** kask taraması 50 mm şartını her koltuk tipinde sağlıyor, ama D8 omuz borusunun yüksekliği ve koltuk rayları koltuğa göre kesinleşir. **Koltuğu kaynaktan önce almak en güvenlisi.**
3. **Motor + diferansiyel ölçüleri:** çember aralığı 180 mm, aks mili boyu.
4. **Direksiyon simidi / mil hattı:** tahmini hat, ön panel borusuna (x=960, y=453) 6 mm çakışıyor; mil bu boruya braketle bağlanabilir.
5. **Ön amortisör üst bağlantısı:** (z=230) D12 düğümüne çok yakın; z=200 önerisi.
6. **Burulma için +2 kg (D5, D10, D13):** tutulsun mu?

## 10. Kaynaktan önce eklenecek braketler, üretim sonrası testler
**Köşebentler (3 mm Al):** (1150,0,±600) kabin ön taban köşesi, (2150,0,±600) bölme köşesi, (770,0,±250) burun–kabin geçişi, (525,246,±250) burun üst rayı, **(1702,947,±318) çatı yan rayı–X düğümü**.

**Braketler:** salıncak kulakları (çift kesme) ön/arka çemberlerde, amortisör üst kulakları, kremayer, pedal kutusu + ana silindir, direksiyon mili, 5 kemer noktası, çeki kancası, balast plakası, kaldırma noktaları, kapı menteşe/kilit, bölme sacı çerçevesi, çelik akü tepsisi, motor/dif. bağlantıları + muhafaza, bagaj tabanı, dış acil durdurma, joulemetre, ADC lambası, iki el cihazı, sensörler, korna.

**Fiziksel testler:**
| Test | Beklenen (model) | Geçme ölçütü |
|---|---|---|
| Ölçü kontrolü (hardpoint, köşegen) | CAD | ±1,5 mm, köşegen farkı ≤3 mm |
| Burulma 500 N·m (arka çemberler sabit, ön çembere kol) | 0,75° | ≥ 535 N·m/° (model −%20) |
| 700 N devrilme (Madde 26d) | ≤4,3 mm | Kalıcı iz < 0,5 mm |
| Koltuk 2×850 N | ≈6 mm | Kalıcı iz yok |
| Çeki kancası 2,9 kN | — | Hasar yok |
| Kaynak (gözle + penetrant) | — | Çatlak yok |

## 11. Dosyalar
- `export/sase_v31_boru_d30x2.step`: her boru ayrı gövde (Fusion)
- `export/sase_v31_yerlesim.step`: tekerler, akü, bagaj dahil
- `export/kesim_listesi_v31.csv`: 109 boru, eksen boyları, uç açıları, ≈12 adet 6 m stok
- Kodlar `src/`:
  - `sase_v3_graf.py --v31`: değişiklikler
  - `fem_v3.py`: kiriş FEM
  - `dogrulama_pynite.py`: bağımsız çözücü
  - `dugum*.py`: düğüm FEA
  - `teker_tarama.py`, `surucu_kask.py`, `yerlesim_kontrol.py`, `kutle_v3.py`, `v3_ablation.py`
