# Vaccino 26/27 — TÜM MEKANİK KARARLAR (birleşik kayıt)
Birleştirme: 28 Kasım 2026, 13:50. İçerik: Devir Kaydı (bölüm 0–12) + Devir Kaydı 2 (13–17) + Süspansiyon (18) + Bölüm 19 (L=1900/2000, çift salıncak, coilover, direksiyon). Bölümler tarih sırasındadır; **eski bölümlerde sonradan değişen değerler vardır** (ör. L=2275, ön x≈1150, iz/arka dingil konumları). Çelişkide **en alttaki / en yeni bölüm geçerlidir**; aşağıdaki özet bu çelişkileri güncel haliyle verir.

## GÜNCEL DURUM ÖZETİ (28 Kasım 2026 itibarıyla)
- **Görev:** Shell Eco-marathon Polonya 2027, Urban Concept, Battery Electric. ADC öncelikli; Mileage kurallarına da uygun tasarlanıyor. TEKNOFEST Robotaksi de hedef.
- **Şasi:** Ø30×2 Al 6061-T6 boru kafesi; imalatçı Şahinler Metal [Beyan]. Eksenler: X boyuna (0 burun), Y dikey, Z yanal. Teker R=250, genişlik 90, teker merkezi y=115 (zemin y=−135, en alçak boru yer yüksekliği ≈120 mm; kural ≥100).
- **Tahrik (27 Kas kararı):** hub motor/zincir terk edildi; tek orta motor + yarım diferansiyel + mafsallı aks [Beyan]. Batarya arkada, bulkhead arkasında (diferansiyel arkası x≈2600–2820).
- **Yerleşim:** arka dingil x=2450 (kuyruk köşegenleri kaldırılarak mümkün). Ön dingil: L=1900 (x=550) kabul edilmişti; **L=2000 (x=450) önerisi sitede görsel olarak denenecek** [karar henüz kesin değil]. İz ön 1010, arka 875. Sürücü x≈1500.
- **Dönüş kuralı (Art 47):** ≤6 m, dış tekerlek; ölçüm noktası (temas/lastik kenarı) yazılı değil → Shell'e soru hazır (bölüm 19.9). L=2000'de 5.9 m hedefi: dış 19.8°, iç 23.8°; mekanik stoper 24.5°. Eski "orta yarıçap 5.1 m" ifadesi yanlıştı.
- **Süspansiyon:** ön/arka çift salıncak. Roll center ≈36/37 mm, kamber kazancı ≈−0.7…−0.8°/25 mm. Coilover üst bağlantısı (z=230,y=246) çember enine borusunda; MR ön 0.57, arka 0.63; strok ≥35 mm; çemberler L=2000'de x=370/500. Yay/damper (ön %42): ön 23.6 N/mm, arka 34.3 N/mm (bölüm 19.9).
- **Direksiyon:** merkez girişli kremayer, rot kolu çember dikmesinin ≥40 mm önünde; NEMA 43 (etiket teyitsiz) torku yeterli görünüyor, kodlayıcı ve güvenli duruma geçiş şart (Art 32d).
- **Açık/doğrulanmadı:** Shell Art 47 cevabı; ağırlık dağılımı (tartı); hCG; lastik/jant seçimi (Kt, ofset, basınç); motor+diferansiyel ölçüleri ve çıkış flanşı; koltuk modeli; kremayer/pinyon ölçüleri; fren; Ackermann kol açısı; arka coilover braket yükü; ön 200 mm burun için aerodinamik/bulkhead; tüm hesaplar CAD/FEM ile doğrulanmadı.

---

# Vaccino 26/27 — Mekanik Sohbet Devir Kaydı

Oluşturulma: 27 Kasım 2026. Kaynaklar: ATLAS devir promptu (16 Kasım 2026 özeti), Aras'ın 27 Kasım'da gönderdiği 3 ekran fotoğrafı (arkadaşıyla yapılan son şasi çizimi), showcase sitesi, projedeki "VACCİNO 2.pdf" (Şubat 2026 simülasyon raporu).

## 0. Bu sohbetin görevi ve çalışma kuralları
- Rol: aracın **mekanik modeli**. Mekanik aksam kararları, çizim değerlendirme, çizim yaptırma (CAD/AI için talimat) ve prompt hazırlama.
- Dil: Türkçe, doğrudan, teknik. Parça önerisinde tam model + gerekçe; hesapta birim + varsayım; testte başarı ölçütü.
- Bilgi düzeyleri ayrı yazılır: **[Gözlem]** (görsel/dosyadan görülen), **[Beyan]** (ekip dedi), **[Aday]** (seçenek), **[Varsayım]** (doğrulanmadı), **[Resmî-kontrol]** (kuraldan teyit edilecek).
- Yeni bilgi gelince tarih + gerekçe ile kayda geçirilir (bkz. bölüm 8).
- Eksik bilgiden sonuç uydurulmaz.

## 1. Proje ve yarış (mekanikle ilgili özet)
- Takım: OİB Vaccino, Bursa OİB Lisesi. Kaptan: Aras. Çekirdek kadro **7 kişi [Beyan, teyit bekliyor]**; eski materyallerde 9.
- Ana hedef: Shell Eco-marathon Polonya 2027 (8–12 Haziran), **Urban Concept / Battery Electric**; Mileage + ADC olasılığı. Ayrıca TEKNOFEST Robotaksi.
- Teknik başvuru kapanışı 1 Mart 2027 görünüyordu, iç hazırlık 22 Şubat, araç/test hedefi 15 Nisan. **[Resmî-kontrol]**
- Ocak ortası hedefi: araç tekerlekleri üzerinde gösterim (imalata bağlı, Şubat'a sarkabilir).
- Mekanik tasarım girdileri (devir dosyasındaki, incelenen Chapter I/IV sürümüne göre — **[Resmî-kontrol]**):
  - Araç üstü tasarım gereği en fazla **60 V**; lityum batarya azami **1.000 Wh**.
  - Urban Concept toplam genişlik **1.200–1.300 mm** (aynalar hariç).
  - Sürücü hariç araç kütlesi üst sınırı **225 kg**.
  - Gerçek jant çapı **14–18 inç**; takılı lastikte en az **80 mm** genişlik.
  - Fren: Madde 51 (ticari bileşen, en az 3 mm disk, çift hidrolik devre).
  - Mileage için Shell'e özel geliştirilmiş sürücü (Madde 66(a)); ADC'de Madde 402(b)(vi) bu şartı kaldırır.
  - Madde 403: aynı araçla iki ayrı başvuru ve iki ayrı teknik/güvenlik kontrolü.
- Sürücü/koltuk, görüş, yuvarlanma koruması, kabuk ve güvenlik şartları Chapter I/IV'ten **bu sohbette ayrıca okunacak** (devir dosyasında ayrıntı yok).

## 2. Platformlar
- **PC-2**: geliştirme/test platformu (eski tarım aracı şasisi). Curtis **1232SE** sürücü arızalı (akü göstergesi hattında kısa devre sonrası), MOSFET arızası tahmin. Servis epoksi dolgu nedeniyle işlem yapmadı.
- **Yeni araç**: hafif alüminyum şasili, 4 tekerli yarış platformu adayı. Profesyonel şasi imalat desteği hedefleniyor; **firma ve takvim açık**.

## 3. V2 eskiz yerleşimi (devir dosyasından) [Aday/Taslak]
- Taban referansı ~**2.675 × 1.183 mm** (çıplak geometri, kabuk hariç). Eski kaba ölçü ~1,10 × 2,68 m.
- Ø40 × 2 boru ve R50/R60 değerleri **CAD modelleme varsayımı**; taşıyıcı hesap/imalat için ayrı doğrulama gerekir. **→ 27 Kas güncellemesi: son çizimde boru Ø30×2 mm alüminyum 6061-T6 [Beyan], bkz. bölüm 10.**
- Yerleşim: iki arka hub motor; arkada batarya; iki yanında sürücüler; PC koltuk yanında; tüp ve DC-DC koltuk arkası; önde Nextion, direksiyon motoru + sürücüsü, fren aktüatörü; burunda kamera.
- Koordinat: X önden arkaya artar, Z=0 tabanın alt yüzü (yol seviyesi değil). STEP'teki hacimler montaj rezervi.
- Süspansiyon: çift salıncak taslağı; 30×30×3 çelikle puntalı deneme yapıldığı **bildirildi [Beyan]**. Göbek adayı DAC35680037 (35×68×37), dört bijon. Golf tipi direksiyon kutusu, rot, disk fren değerlendirildi. Kinematik, taşıma kapasitesi, bağlantı ve fren testleri açık.
- (ESKİ PLAN — 27 Kas'ta tahrik mimarisi değişti, bkz. bölüm 10) Motor: eldeki **Arora 48 V 500 W** birincil numune; UUMotor U48500S dış aday; QS260 14″ 1 kW daha fazla tork gerekirse. Okul hub motorları (52 V/1200 W; 48 V/800 W) etiketle netleştirilecek. 500 mm lastik dış çapı varsayımında 25 km/sa ≈ 265 dev/dk **[Varsayım]**.
- Batarya adayı: 15S3P LiFePO₄, 48 V nominal, 18 Ah, **864 Wh**, tam dolu 54,75 V. Kutu rezervleri: 15×3 520×152×90, 9×5 316×220×90, 5×3×3 180×152×235 mm (V2'de 9×5). Hücre/BMS/şarj/güvenlik seçilmedi.

## 4. En son çizim — 27 Kasım 2026 (3 ekran fotoğrafı)
Kaynak: bilgisayar ekranının fotoğrafları (dosya değil). Arayüz Türkçe, görev çubuğunda Fusion simgesi ve "Görüntü alma galerisi / Kurulum" menüleri var → **Fusion 360 olması muhtemel [Gözlem, teyit bekliyor]**. Ölçü, ölçek veya koordinat görünmüyor.

**[Gözlem] — görülenler**
- Boru iskelet (space frame). Tüm borular benzer kesitte görünüyor; düğüm noktalarında küçük küre/işaretler var (eskiz noktaları gibi).
- Üç bölge okunuyor (burnun dar ucu öne kabul edilerek):
  1. **Ön burun**: alçak, dar, kutu şeklinde; üst raylar kabine doğru yükseliyor; zeminde birkaç enine boru.
  2. **Kabin/orta bölüm**: zemin burundan belirgin geniş; burun–kabin geçişi açılı borularla yapılmış. Yan görünüşte altıgen benzeri çatı hattı, öne doğru eğimli ön direkler. Zeminde çapraz (diyagonal) destekler.
  3. **Arka bölüm**: yükseltilmiş kutu hacim, içinde alçakta **siyah dolu blok** (büyük olasılıkla batarya/rezerv hacmi — **[Varsayım]**), üstünde köşegenli raf/platform.
- Arka zemin kenarında **basamak/çentik** görünüyor (iki fotoğrafta aynı bölgede).
- Tekerlek, aks/hub, süspansiyon bağlantı noktaları, koltuk, direksiyon kolonu ve kabuk **görünmüyor**. Yok demek için dosya gerekli.
- Showcase sitesi, şasinin **bir prototipten geldiğini**, diğer parçaların temsilî olduğunu söylüyor; bu çizimle aynı mı, V2 ile ilişkisi ne — **belirsiz**.

**[Ön değerlendirme — dosya gelince doğrulanacak]**
- Burun dar, orta bölüm geniş: ön iz genişliği ile direksiyon/salıncak konumu bu daralmayla çelişebilir; ön teker yerleşimi nerede, bilinmiyor.
- Arka çentik, arka tekerlek/motor boşluğu için mi yapıldı? Soru olarak açık.
- Toplam genişlik ve 225 kg sınırı için boru kesiti, et kalınlığı ve toplam uzunluk gerekli.
- STL yalnızca yüzey ağı verir (boru çapı/et, kaynak, düğüm bilgisi yok). Mümkünse **STEP veya Fusion (.f3d)** da istenecek.

## 5. Showcase sitesi
- Adres: hasanaras3416-jpg.github.io/vaccino-showcase/ → asıl içerik `/platform/` altında.
- Sayfa bölümleri: **Showroom** (3B görünüm), **Systems** (tahrik, şasi, fren, elektrik mimarisi), **Journey** (hedefler/ilerleme).
- Sitenin kendi notları: 3B yerleşimler **konsept temsildir**; üretim çizimi, doğrulanmış araç dinamiği veya yarış uyumu değildir. Şasi bir prototipten, diğer parçalar temsili (üreticinin CAD'i yok). Sonraki adım: ölçü, bağlantı ve hareket aralığı kontrolü. Dijital kokpit tarayıcı prototipi; gerçek Nextion'a bağlı değil.
- Not: Bu oturumda sayfa özetine ulaşıldı; ayrıntılı ölçü/koordinat okunamadı. Prototip dosyası ve sensör envanteri tablosuna bağlantı var, içeriğine bakılmadı.

## 6. Eski PDF (VACCİNO 2.pdf, 16 Şubat 2026 simülasyon raporu) — PC-2 dönemi
Geçmiş sezon Robotaksi simülasyon raporu. **Yeni araç için kanıt değil, geçmiş referans.** Devir dosyasıyla fark/çelişkiler:
- Platform: okul tarım aracı, **ST37/ST52 çelik**, L7e-CU, arkadan itiş, ön Ackermann, hız sınırı 30 km/sa. Yeni araç ise alüminyum hedefli.
- Direksiyon: **NEMA 34** step + kramayer; devir dosyasında "NEMA43" yazıyor → etiketle netleştirilecek.
- Gaz/fren: lineer aktüatörler; **arkada kampana fren** anılıyor. Yeni araç için Madde 51 (disk, çift devre) geçerli olacak.
- Raporda ZED 2i + Hesai XT32 "kullanılıyor" gibi yazılmış; devir dosyası bunları **fiilen takılı/denenmiş donanım kanıtı saymıyor**.
- Test sonuçları (Gazebo, 50'şer koşu) simülasyon çıktısı; fiziksel başarı değil.

## 7. Açık sorular (Aras'a sorulacaklar)
1. Çizimin yazılımı Fusion 360 mı? STL ile birlikte STEP/F3D alınabilir mi?
2. Çizim hangi sürüm: V2'nin devamı mı, yeni mi, "prototip şasi" mi? Kim, ne zaman çizdi?
3. Boru malzeme/kesit/et (alüminyum alaşımı?), imalat yöntemi (TIG?) ve imalatçı firma var mı?
4. Toplam boyut: uzunluk, genişlik (özellikle burun/orta/arka), yükseklik, dingil mesafesi, iz genişliği.
5. Hangi uç ön? Burun gerçekten dar mı? Ön teker ve direksiyon nerede?
6. Arka siyah blok ne (batarya? ölçüsü)? Arka çentik ne için?
7. Sürücü: boy/kilo, oturma pozisyonu, ADC'de de araçta sürücü olacak mı?
8. Öncelik: Mileage mi ADC mi? Kütle ve aero kararları buna göre.
9. Kütle hedefi var mı, bütçe ve imalat takvimi nedir? Ocak ortası hedef hâlâ geçerli mi?
10. Teker/jant: çap hedefi (14–18″ içinde), lastik, hub motor (iki arka mı?) hâlâ kesin mi?

## 8. Karar günlüğü (şablon)
| Tarih | Karar | Gerekçe | Kaynak | Açık test |
|---|---|---|---|---|
| 2026-11-27 | Son çizim V2'nin devamı; bundan sonra bu çizim üzerinden ilerlenir | Aras beyanı | sohbet | STEP/F3D ile ölçü, bağlantı, hareket aralığı |
| 2026-11-27 | Boru: Ø30×2 mm alüminyum 6061-T6 | Aras beyanı | sohbet | Kaynak bölgesi/düğüm dayanımı; yuvarlanma koruması uygunluğu (Chapter I) |
| 2026-11-27 | Tahrik: zincir ve hub motor planı terk; tek orta motor + yarım diferansiyel + mafsallı aks | Aras beyanı | sohbet, motor etiketi fotoğrafı | Toplam oran, çıkış devri/torku, boyut/kütle, aks mafsal açısı |
| 2026-11-27 | Öncelik ADC, Mileage gözetilecek; ADC'de sürücü araçta | Aras beyanı | sohbet | Madde 403 çift başvuru uyumu |
| (açık) | Şasi imalatına serbest bırakma | Hardpoint kilidi gerekli | — | Bölüm 10'daki kilit listesi |

## 9. Sıradaki adımlar
- Aras eve gidince STL (tercihen STEP/F3D) gönderecek → ölçü çıkarma, kütle tahmini, genişlik/jant uyumu kontrolü.
- Chapter I/IV'ten sürücü, güvenlik, görüş, fren ve kabuk maddelerinin okunması.
- Hub motor etiket/ölçü listesi ve teker/aks yerleşimi. (Hub motor planı terk edildi; yerine bölüm 10'daki orta motor + diferansiyel birimi ölçülecek.)

## 10. Aras'ın yanıtları ve güncellemeler — 27 Kasım 2026, 18:52

**Teyit edilenler [Beyan]**
- Son çizim **V2'nin devamı**; bundan sonra bu çizim üzerinden ilerlenecek. PC-2 eski araba/test aracı olarak ayrı tutulur.
- Boru: **Ø30 × 2 mm, alüminyum 6061-T6** (V2'deki Ø40×2 varsayımının yerine geçer).
- Dar uç ön uç. Ön ucta **direksiyon mili tam ortada**. Ön ve arka **çift salıncak**. (İfadenin anlamı netleşecek: koltuk da ortada mı?)
- Siyah blok = batarya hacmi. Kutu seçenekleri aşağıdaki tabloda.
- Sürücü **174 cm, 60 kg**. ADC'de de sürücü araçta olacak.
- Öncelik **ADC**, Mileage de gözetilecek.
- Kütle hedefi **≈160 kg** (sürücü dahil mi belirsiz). Şasi imalatı "bu ay içinde" isteniyor (tarih netleşecek).
- **Tahrik değişti:** sitedeki zincirli sistem terk edildi. Yeni mimari: tek orta motor + yarım diferansiyel + mafsallı aks. Motor fotoğrafı gönderildi.
- STEP/F3D ve ölçüler eve gidince gelecek.

**Akü kutu seçenekleri** (Aras'ın ekran görüntüsü; 45 hücre = 15S3P, IFR32700; hücre bloğu 34 mm merkez aralığı varsayımıyla hesaplanmış)
| Yerleşim | Sadece hücre bloğu | Tahmini dış ölçü |
|---|---|---|
| 15 × 3 | 51 × 10,2 × 7,05 cm | 52 × 15,2 × 9 cm |
| 9 × 5 | 30,6 × 17 × 7,05 cm | 31,6 × 22 × 9 cm |
| 5 × 3 × 3 | 17 × 10,2 × 21,6 cm | 18 × 15,2 × 23,5 cm |
Not: dış ölçüler üretici ölçüsü değil, ön tasarım tahmini. Üç katlı seçenekte katlar arası yalıtım payı var. Ekran görüntüsünün alt notu kesik ("Gerçek BMS…" diye devam ediyor); BMS, kablo ve koruma kutusu payı ayrıca eklenecek. Hangi seçenek çizimdeki blok, belirsiz.

**Motor/tahrik birimi [Gözlem — 2 fotoğraf]**
- Etiket: DC MOTOR, nominal gerilim 48 V, çıkış gücü 1000 W, nominal devir 450 r/min, nominal akım 20 A, Made in China, "QC PASS". Model ve seri no görünmüyor.
- Altın renkli kanatlı alüminyum motor gövdesi, siyah dökme gövdeye (dişli kutusu/diferansiyel gibi) bağlı. Dökme gövde üzerinde fren kaliperi benzeri bir düzenek görünüyor [teyit bekliyor]. Kabloda kalın iletkenler ve ince renkli uçlar var (hall sensörü olabilir) [Varsayım].
- Masada turuncu yüksek gerilim kabloları ve başka otomotiv parçaları var; bu birimle ilişkisi belirsiz.
- Etiket tutarsızlığı: 48 V × 20 A = 960 W < 1000 W "çıkış". Etiket yaklaşık sayılmalı.
- Hız hesabı (varsayım: lastik dış çapı D = 0,5 m): v[km/sa] = 0,06·π·D·n / i = 42,4 / i (n = 450 dev/dk). 25 km/sa için toplam oran i ≈ 1,7.
  - Etiket devri motor milindeyse ve oran ≥ 5 ise hız < 8,5 km/sa: bu birim uygun değil.
  - Etiket devri redüksiyon sonrası çıkış devriyse: 1000 W / 47,1 rad/s ≈ 21,2 N·m çıkış torku.
  - Rampa için gereken toplam teker torku ≈ 32 N·m (220 kg, %5 eğim, Crr 0,01, R ≈ 0,25 m; varsayım) → sınırda.
- Dolayısıyla ilk ölçü: toplam oran, çıkış devri, çıkış mili/flanş tipi, boyut, kütle, motor tipi (fırçalı/BLDC).
- Fren: kaliper mekanik/kablolu görünüyorsa Madde 51'deki çift hidrolik devre şartıyla çelişir **[Resmî-kontrol]**.

**Boru Ø30×2 6061-T6 ön hesapları** (ρ = 2700 kg/m³, E ≈ 69 GPa)
- 0,475 kg/m (10 m ≈ 4,75 kg). Ø40×2'ye (0,645 kg/m) göre kütle ≈ %74, eğilme rijitliği ≈ %40 (I = 17.330 mm⁴ ve 43.220 mm⁴).
- 6061-T6 kaynakta ısıdan etkilenen bölgede akma dayanımı kabaca 110–120 MPa'ya düşer (T6'da ≈ 240–275 MPa), kaynak sonrası ısıl işlem yoksa [literatür değeri, doğrulanacak]. Süspansiyon, diferansiyel ve koltuk bağlantı düğümleri plaka/bağlantı elemanıyla güçlendirilmeli.
- Shell Chapter I yuvarlanma koruması (roll bar) malzeme/boyut şartı bu boruyla sağlanıyor mu → **[Resmî-kontrol], imalattan önce**.
- Dosyadan toplam boru metrajı çıkınca iskelet kütlesi hesaplanacak.

**İmalattan önce kilitlenecek hardpoint listesi**
1. Ön/arka çift salıncak bağlantı noktaları, iz genişliği (1.200–1.300 mm içinde), dingil mesafesi.
2. Motor + diferansiyel biriminin yeri ve bağlantısı; aks mafsal merkezleri ile salıncak pivotlarının hizası (mafsal açı sınırı).
3. Akü kutusu yeri (arka hacimde diferansiyel ile çakışma kontrolü), ağırlık merkezi.
4. Sürücü ergonomisi (174 cm), koltuk, direksiyon mili, pedal/fren aktüatörü.
5. Yuvarlanma koruması ve diğer Chapter I sürücü güvenliği şartları.
6. Sensör (ZED) ve kamera montaj noktaları.

## 11. Açık sorular — ikinci tur
1. "Direksiyon mili tam ortada": koltuk da araç ortasında mı, tek kişilik merkez oturuş mu?
2. Motor/diferansiyel: toplam oran (motor milini bir tur döndürüp çıkış turunu say), boyut, kütle, çıkış flanşı/mafsal tipi, BLDC mi fırçalı mı, sürücü kartı var mı?
3. Birimdeki disk fren ne işe yarıyor (park/ana), nereden geldi?
4. 160 kg sürücü dahil mi? Hedeflenen lastik/jant çapı?
5. "Bu ay" imalat siparişi tarihi, imalatçı firma ve imalat öncesi onay veren danışman kim?
6. Akü için hangi kutu (9×5 mi)?

## 12. Yanıtlar — 27 Kasım 2026, 19:08 ve motor karakterizasyon planı

**Teyit edilenler [Beyan]**
- Koltuk ve direksiyon kutusunun mil çıkışı araç ortasında olacak; amaç mafsal (kardan) sayısını azaltmak.
- Motor: 3 fazlı, hall sensörlü (5 ince tel: büyük olasılıkla 3 hall + 5 V + GND, osiloskopla teyit edilecek), 1000 W. Aks mili/flanş ve dişli oranı henüz bilinmiyor; diferansiyel dişlilerine uyacak aks mili bulunacak.
- Birimin üstündeki disk fren sökülecek, kullanılmayacak. Dört tekerleğin her birinde kendi disk freni olacak.
- Hedef jant çapı **16 inç**. 160 kg sürücü **hariç** (sürücü 60 kg → toplam ≈ 220 kg).
- İmalatçı: **Şahinler Metal**. Aras şasiyi bu hafta netleştirip üretime başlamak istiyor; tarih belli değil.
- Akü: şimdilik 9×5 kutu (değişebilir).

**Tasarım girdileri (varsayım, doğrulanacak)**
- 16 inç jant (406 mm) + ~45 mm yan duvar ×2 → lastik dış çapı D ≈ 0,50 m. Lastik seçilmedi.
- Tekerlek devri (D = 0,5 m): 25 km/sa ≈ 265, 35 km/sa ≈ 371, 40 km/sa ≈ 424 dev/dk.
- Yük (220 kg, Crr 0,01, CdA 0,4 m², R ≈ 0,25 m): seyir 25 km/sa ≈ 33 N ≈ 8,4 N·m teker torku (≈ 0,23 kW); 35 km/sa ≈ 45 N ≈ 11 N·m (≈ 0,44 kW). Kalkış (0→25 km/sa, 10 sn) ≈ 43 N·m. %5 rampada duruştan kalkış ≈ 32 N·m (toplam teker torku, her iki teker).

**Motor/diferansiyel testleri (ayarlı güç kaynağı + hall destekli kontrolcü; kontrolcüde rejen akımı 0)**
1. *Boşta devir (en hızlı):* ~12 V'ta çıkış devrini say, ×4 ile 48 V'a ölçekle (BLDC'de boşta devir gerilimle doğrusal). Karar: ≥ 420 dev/dk → 35 km/sa yükte mümkün; 300–420 → ≈ 25 km/sa; < 300 → bu birim uygun değil.
2. *Oran:* kapak açılabilirse diş sayımı (Π sürülen/sürücü). Çapraz kontrol: hall frekansı ve rotor kutup çifti sayısı ile.
3. *Tork sabiti:* çıkışı kol + kantarla kilitle, faz akımı 5/10/20 A'da T = F·r ölç; K_t,çıkış = T / I. Kabul: K_t,çıkış ≥ 1,1 N·m/A (40 A × 1,1 ≈ 43 N·m kalkış); 10 sn 40 A sonrası sıcaklık artışı ≤ 30 K (ilk test eşiği, üretici verisi yok).
- Etiket 21,2 N·m'yi çıkış torku sayarsa K_t ≈ 1,06 N·m/A çıkar; kabul eşiğinin sınırında.
- Güvenlik: birimi mengene/tezgâha sabitle; gerilim 48 V; kayıt: voltaj, akım, devir, sıcaklık.

**Mekanik notlar**
- Golf tipi kremayerde pinyon girişi genelde kenarda; ortada giriş için merkez çıkışlı (center-take-off) kremayer veya özel kutu gerekir. Mafsal sayısını azaltma amacı bu seçime bağlı.
- Motor, diferansiyel gövdesinin bir yanında çıkıntı yapıyor görünüyor; birim simetrik değilse sağ/sol yarım aks boyları farklı çıkar veya birim ofsetlenir. Boyut ölçülecek.
- DAC35680037 sürücüsüz (tahriksiz) göbek yatağı gibi duruyor; arka tahrikli tekerlekte spline'lı göbek/aks ucu gerekir. Ön teker için uygun olabilir. **[Teyit bekliyor]**
- Madde 51: dört tekerlekte disk, çift hidrolik devre **[Resmî-kontrol]**.

**Şahinler Metal'e göndermeden önce (öneri)**
1. Chapter I/IV'ten yuvarlanma koruması, sürücü zarfı, görüş ve fren maddeleri okunacak.
2. Hardpoint'ler kilitlenecek (bölüm 10 listesi); STEP üzerinde diferansiyel, akü, koltuk, 16″ teker ve salıncak ile yerleşim kontrolü.
3. Paket: kesme listesi (boru boyu/açı), STEP, bağlantı plakası detayları, kaynak yöntemi (TIG, dolgu teli), kaynak sonrası ısıl işlem imkânı, çarpılma için jig.
4. Süspansiyon/diferansiyel/koltuk bağlantıları cıvatalı plaka olarak tasarlanırsa imalat sonrası ayar payı kalır.

---
**Devam:** Bölüm 13–17 (STEP analizi, ağırlıklar, Chapter I tam kontrol, sac/bagaj/kapı) → `claude/Vaccino_Mekanik_Devir_Kaydi_2.md`. Dosya boyutu nedeniyle ikiye bölündü (28 Kasım 2026). Süspansiyon (FSAE belgeleri + Vaccino hesapları, bölüm 18) → `claude/Vaccino_Suspansiyon_Hedefleri.md`.


---

# Vaccino 26/27 — Mekanik Devir Kaydı, Bölüm 2 (13–17)

Bölüm 0–12 için: `claude/Vaccino_Mekanik_Devir_Kaydi.md` (çalışma kuralları, yarış özeti, V2, ilk çizim, ilk sorular/yanıtlar, motor test planı).

## 13. STEP analizi ve 2027 kural okuması — 27 Kasım 2026, 21:36
Kaynaklar: `shell eco izim 30luk boru.step` (Fusion'dan, 27 Kas 21:33), 2027 Chapter I (50 s), 2027 Chapter IV (10 s), Poland 2026 Chapter II (referans). Robotaksi 2026 şartnamesi henüz okunmadı. Güncel hız/pist verisi için 2027 Polonya Chapter II beklenecek.

**STEP [Gözlem — otomatik çıkarım, CAD'de gözle doğrulanacak]**
- Eksenler (mm): X boyuna (0 = burun, 2800 = arka), Y düşey, Z yanal (simetri Z=0).
- Dış kutu: 2830 uzunluk × 980 yükseklik × 1230 genişlik (boru dış yüzeyleri dahil).
- 4 gövde: (1) iskelet; (2–3) iki simetrik küçük parça (her biri ≈344 cm³, x 945–1268, y 440–940, z ±290…440; **ne olduğu belirsiz**); (4) akü kutusu 220 × 90 × 316 mm (x 2100–2320, y 15–105, z −150…166) → 9×5 ölçüsüyle uyumlu.
- Borular **dolu çubuk** (yalnız yarıçap 15 mm silindir, iç delik yok). Eksen uzunluğu ≈ 34,9 m (yüzeylerden) / ≈ 37 m (hacimden). Ø30×2 boş boruyla ≈ **16,6–17,6 kg** (0,475 kg/m); dolu modelin 70,6 kg'ı doğru değil. Plaka, kaynak ve bağlantı elemanları hariç. Üretim ve kesim listesi Ø30×2 boru olarak yeniden çıkarılmalı.
- Plan (eksenler): genişlik x=0'da 500, x≈900'de 830, x≈1150–2150'de 1200, x=2800'de 500 mm. Yükseklik: burun 250 → ≈460, kabin çatısı 950, arka uç 300 mm.
- Kabin: taban genişliği 1200, çatı genişliği 640 (eksen); ön halka x≈1150, arka halka x=2150. Yan düzlemde (z=±600) kemer hizasında boyuna boru görünmüyor; net kapı açıklığı ≈ 970 × 530 mm.
- İç yükseklik ≈ 920 mm (taban borusu üstü – çatı borusu altı).
- Akü kutusu arka halkayla (x=2150) 50 mm çakışıyor (kutu önü x=2100). Madde 66e akünün sürücü bölmesi dışında ve bölme arkasında olmasını ister → kutuyu en az ≈60 mm arkaya al.
- Tekerlek, süspansiyon, aks, diferansiyel, koltuk, direksiyon, pedal ve kabuk çizimde yok.

**Kural bulguları (2027 Chapter I ve IV; başka sürüm çıkarsa yeniden kontrol)**
- Madde 45: yükseklik 1000–1300, genişlik 1200–1300 (ayna hariç), uzunluk 2200–3500, iz ≥1000 ön / ≥800 arka (lastik temas orta noktaları), dingil mesafesi ≥1200, sürücü bölmesi ≥880 yükseklik ve omuz hizası ≥700 genişlik, yerden yükseklik ≥100 (sürücü ve balast dahil), kütle ≤225 kg (sürücü hariç).
- Madde 46: gövde tüm mekanik parçaları örter; tekerlek ve süspansiyon yukarıdan tamamen kaplanır; iki kapı, her biri ≥500×800 mm (50 mm köşe yarıçaplı şablon); sabit çatı; ön cam ve silecek; ön çekme kancası; ticari gövde parçası yasak; 500×400×200 bagaj (ADC'de şart değil).
- Madde 26: yuvarlanma koruması kaskın çevresinde ≥50 mm, omuzlardan geniş, **700 N statik yük altında deformasyonsuz**; sürücü görüşünü engellememeli.
- Madde 29–30: 5 noktalı emniyet kemeri (bağlantı ≥200 N); sürücü her iki kapıdan <10 sn çıkabilmeli. Madde 25: ayak ile gövde önü arasında ≥100 mm ezilme bölgesi, sağlam taban, tüm güç aktarımı gövde içinde.
- Madde 20: Urban Concept minimum sürücü ağırlığı **70 kg** (tam teçhizatla). 60 kg'lık sürücüde balast gerekir (teçhizat 3–5 kg ise ≈5–7 kg). Balast: ağırlık diski/dikdörtgen plaka, sürücü bölmesi dışında, mühürlenebilir (≥7 mm delik), en fazla 3 yerde.
- Madde 32: elektrikli dolaylı direksiyon izinli (direksiyon simidiyle), kablosuz yasak, hata ve acil durumda güvenli konuma geçmeli. Madde 47: dönüş yarıçapı ≤6 m. Madde 48–49: jant 14–18 inç, lastik/jant genişliği ≥80 mm.
- Madde 51: dört diskli hidrolik, tek pedal (≥2500 mm²), pedal ana silindiri doğrudan veya rijit bağlantıyla çalıştırır (tel/kablo yasak), ticari disk/kaliper/ana silindir (disk ≥3 mm, üretici belgesi), park freni zorunlu, %20 eğimde durma. Diferansiyel birimindeki mekanik kaliper bu yüzden sökülecek.
- Madde 66 ve 37: tek enerji deposu, en fazla iki motor; Mileage'da amaca özel yapılmış kontrolcü (kiti kabul edilmez, PCB maskesinde "SEM"); batarya sürücü bölmesi dışında, BMS otomatik izolasyon; iç ve arkada dış acil durdurma, fiziksel hava aralığı.
- **Chapter IV (ADC)** 402b istisnaları: korna ve dead-man yok, boyut sınırı yalnız sensörler için aşılabilir, bagaj yok, **amaca özel kontrolcü şartı yok**. 412: tepede turuncu ışık (50 m'den görünür, yalnız ICS kontrolünde), direksiyondan bağımsız **iki el güvenlik cihazı** (simide monte değil, sürücü simide uzanamamalı). 403: 2027'de aynı araç iki yarışa girebilir (her biri için ayrı teknik kontrol), **2028'den itibaren yalnız birine**.
- Mileage (2026 Polonya Chapter II referans): 11 tur, 14,6 km, en çok 35 dk → ortalama ≥25,03 km/sa; Urban Concept'te her turda zorunlu durma. ADC: 1,30 km, en çok 8 dk (ortalama ≥9,75 km/sa), 3 sektör.

**Hesaplar (basit tur modeli: ivme 0,5 m/s², fren 1,0 m/s², durma 5 sn, viraj kaybı yok; varsayım)**
- Mileage'da 35 dk içinde bitirmek için seyir hızı en az ≈27,4 km/sa. 30 km/sa → tur ≈177 s (limit 191 s), 35 km/sa → ≈156 s, 25 km/sa → ≈207 s (yetmez). Tekerlek devri (D=0,5 m): 28 km/sa ≈297, 30 ≈318, 35 ≈371 dev/dk. **25 km/sa seyir hızı değil, gereken ortalama hızdır; seyir hedefi 30–35 km/sa.** Boşta çıkış devri eşiği Mileage için ≥420 dev/dk; yalnız ADC için ≥300 yeter.
- 174 cm sürücü: oturma yüksekliği ≈905 mm (0,52×boy, varsayım) + kask 60 + çatı payı 50 mm. İç yükseklik 920 mm, koltuk tabanı 60 mm ise gövdeyi düşeyde 750 mm'ye sığdırmak için ≈34° yatık oturuş gerekir. Çatı toplam yükseklik ≤1300 sınırına kadar yükseltilebilir.
- Genişlik: iskelet dış ≈1230 mm; kabuk her yanda 15–20 mm ise 1260–1270 mm; sınır 1300, payı 30–40 mm. Tekerlekler de aynı sınırda ve gövdeyle örtülü olmalı.

**Çizimdeki riskler**
1. Ön iz ≥1000 mm iken burun 500–830 mm: ön tekerlek merkezi |z|≥500, lastik iç yüzü ≈455 mm. Direksiyon kilidinde (≈20°) iç köşe ~90 mm içeri girer → burun çerçevesi ile çakışma ve kısa salıncak riski (varsayım, CAD'de teker modeliyle doğrulanacak).
2. Arka iz ≥800 mm ve çerçeve x=2150–2800'de 1200→500 daralıyor: tekerlekler çerçevenin dışında kalır; 1300 mm sınırı ve gövde örtmesiyle birlikte kontrol edilmeli.
3. Kemer hizasında yan boru yok: yan darbe ve burulma rijitliği için kapı kasası veya yan koruma boruları gerekebilir (Madde 26a).
4. İç yükseklik ve yatık oturuş, kask payı, görüş.
5. Akü kutusu arka halka ile çakışıyor.
6. Çizimde iki belirsiz küçük parça ve dolu boru modeli.

**Sıradaki işler**
- Dingil konumları, dingil mesafesi ve salıncak uzunlukları; 16″ (≈0,5 m) tekerlek modelleriyle STEP'te yerleşim ve direksiyon kilidi kontrolü.
- Koltuk/sürücü modeli (174 cm), kapı açıklığı şablonu, roll bar yükü (700 N) kontrolü.
- Robotaksi 2026 şartnamesinin okunması.

---

## 14. Ağırlıklar, Katar 2026 Ch.II, dingil / Ackermann ön analizi (27 Kasım 2026, 22:00)

### 14.1 Tartılan / hesaplanan kütleler (BEYAN: Aras, tartı)
| Parça | Kütle | Not |
|---|---|---|
| Koltuk | 14.7 kg | tartıldı |
| Direksiyon kutusu | 6.1 kg | değişebilir, daha hafifi seçilebilir |
| Motor sürücü | 0.9 kg | tartıldı |
| Motor + diferansiyel (aks milleri HARİÇ) | 7.5 kg | tartıldı |
| Şasi profili | 18.53 kg | ≈39 m Ø30×2 Al hesabı (Aras); STEP'ten benim hesabım 16.6–17.6 kg, fark kaynak: kaynak/bağlantı payı ve ölçü farkı |
| **Bilinen toplam** | **47.73 kg** | |

Bilinmeyenler (VARSAYIM, tartılınca değiştirilecek): tekerlek+lastik 4×≈3.5 kg; salıncak/rotil/porya/fren 4 köşe ≈16 kg; akü+BMS+kutu ≈10 kg; elektronik/sensör ≈8 kg; gövde ≈15–25 kg; aks milleri+pedal+kablo ≈10 kg. Kaba toplam ≈125–135 kg < 160 kg hedefi < 225 kg limiti. Sürücü 60 kg → min. 70 kg için balast gerekir (Ch.I).

### 14.2 Katar 2026 Chapter II (yalnız referans, 2027 Ch.II yok)
- Mileage geçerli deneme: 4 ardışık tur, azami 35 dk, toplam 14.8 km (≈3.7 km/tur) → ortalama ≥25.4 km/sa. Prototype ve Urban Concept aynı süre.
- Urban Concept tur başına 2 zorunlu duruş (tam duruş, çizgiden ≤3 araç boyu); yuvarlanarak durmak denemeyi geçersiz kılar.
- Azami 6 deneme; en iyisi sayılır. Başlangıç çizgisini geçmek = deneme sayılır.
- Teknik kontrol birden çok oturumda yapılabilir; yarış başlamadan geçen takıma +2 deneme.
- Bu bölümde ADC'ye özgü madde yok (ADC için Ch.IV geçerli).

### 14.3 Ch.I boyut sınırları (Urban Concept)
Toplam genişlik 1200–1300 mm; boy 2200–3500 mm; iz genişliği ön ≥1000, arka ≥800 mm; dingil mesafesi ≥1200 mm; yerden yükseklik ≥100 mm (sürücü + balast ile); dönüş yarıçapı ≤6 m (dış teker 90° yay); jant 14–18"; lastik/jant genişliği ≥80 mm; araç azami 225 kg (sürücü hariç).

### 14.4 Teker–şasi çakışma hesabı (STEP boru eksenleri, 16" teker R=250, genişlik 90, merkez Y=135, boru r=15)
Yöntem: örneklenmiş boru eksen noktaları ile teker silindiri arası mesafe; ön tekerde ±35° direksiyon dönüşü taranmıştır (teker merkezi etrafında döndürme = kötü durum yaklaşımı, gerçek kingpin ofseti dikkate alınmadı; süspansiyon kolları ve gövde HESABA KATILMADI).
- **Ön dingil**: şasi burnu x=0..~700'de dar (yarı genişlik 250). Boşluk (mm): iz 1000 → x=250–650'de 26–32; iz 1050 → 45–53; iz 1100 → 62–75. x≥700–750'de şasi genişlemeye başladığı için teker çakışır. **Ön dingil x ≈ 500–650, ön iz 1050–1100.** *(→ 27 Kas 23:00 düzeltme: ön iz 1010 olmalı, bkz. 15.1)*
- **Arka dingil**: şasi 2100–2800 arasında daralıyor (z 600→250) ama arka iz ≥800 olunca teker şasinin yanında kalamıyor; iz 800'de x_r≥2850, iz 900'de x_r≥2750–2800 (boşluk 20–40 mm), iz 1000'de x_r≈2650–2700. Yani **arka tekerler kuyruk ucunda / şasi arkasında** konumlanıyor.
- Aday yerleşim: x_f≈600, x_r≈2850–2900 → dingil mesafesi L≈2250–2300; toplam boy ≈3.2–3.3 m (<3.5 m).
- Alternatif: şasi kuyruğu daha erken daraltılırsa (ör. x=2300'de yarı genişlik ≈350) arka dingil x_r≈2600'e çekilebilir; boy kısalır ama akü/hoop çakışması yeniden kontrol edilmeli.

### 14.5 Ackermann / 6 m kuralı (cot δo − cot δi = t/L, dış teker R=6 m, L ve t_f değişken)
| L (mm) | t_f (mm) | δ dış | δ iç | fark |
|---|---|---|---|---|
| 2200 | 1050 | 21.5° | 25.9° | 4.4° |
| 2300 | 1050 | 22.5° | 27.1° | 4.6° |
| 2300 | 1100 | 22.5° | 27.4° | 4.8° |
| 2400 | 1050 | 23.6° | 28.3° | 4.8° |
- Kural gereği iç teker ≈27–28° dönebilmeli; direksiyon kollu 110 mm için kremayer stroku ≈±50 mm.
- Ön teker boşluk testi ±35° ile yapıldı → 27–28° için pay var.
- Kremayer merkez girişli olmalı (direksiyon mili tam ortada); yatay yerleşim pedal kutusu/ayaklarla birlikte koltuk yerleşiminden sonra kesinleşir.

### 14.6 Karar / plan (BEYAN: Aras)
- Dingil konumu hâlâ KESİN DEĞİL; yukarıdaki aday x_f≈600, x_r≈2850–2900 CAD'de doğrulanacak.
- Plan: önce CAD'de mevcut boy uzunlukları ve internetten bulunan benzer bileşen modelleriyle (jant 16", kremayer, DAC/porya, diferansiyel grubu, koltuk, sürücü manken) ilk yerleşim; sonra şasi ayarı.
- Şasi imalatına serbest bırakma: dingil ve salıncak sabit noktaları netleşmeden YAPILMAMALI.

---

## 15. Chapter I tam kural kontrolü + STEP ölçümü + boru bükme görüşü — 27 Kasım 2026, 23:00
Kaynaklar: 2027 Chapter I (Madde 20–38, 44–52, 56–57, 66–67 tam okundu), STEP boru eksenleri (59 boru, 34,6 m eksen uzunluğu; Aras'ın hesabı 39 m / 18,53 kg — fark kesim payı/uç hesabından olabilir, kesim listesi çıkınca netleşir). Hesap kodları: `fem_roll.py`, `clr2.py`.

### 15.1 Düzeltme: ön iz genişliği
Bölüm 14'te "ön iz 1050–1100" demiştim. **Bu yanlış yöne çekiyordu.** Direksiyon kilidinde dönmüş tekerlek zarfı: dış teker 22,5°, iç teker ≈27° iken tekerlek dış kenarı z = iz/2 + 250·sinδ + 45·cosδ.
- İz 1000: dış teker zarfı 1274 mm, iç teker (27,5°) 1311 mm
- İz 1020: 1294 / 1331 mm
- İz 1050: 1324 / 1361 mm (genişlik sınırı 1300)
→ **Ön iz ≈ 1000–1020 mm** (kural alt sınırı 1000, lastik temas orta noktaları arasında; kamber ve ölçüm toleransı için 1010 hedef). Şasi boşluğu YC=115'te ±28° dönüşte iz 1000 için 47 mm, 1020 için 55 mm → yeterli.
(Dönme ekseni = teker merkezi varsayımı; gerçek kingpin ofseti zarfı küçültür. Statik genişlik ölçümünde sorun yok; kapağın dönüşte lastiği örtmesi için çamurluk kemeri tasarlanacak.)

### 15.2 Yer yüksekliği
Mevcut STEP'te teker merkezi Y=135 → en alçak boru ile zemin arası tam 100 mm = **sıfır pay** (kural ≥100, sürücü ve balast ile, süspansiyon çökmesi dahil). **Teker merkezi Y=115 olacak şekilde (≈120 mm statik) tasarla.** Toplam yükseklik zeminden ≈1100 mm (+çatı kabuğu) → 1000–1300 aralığında.

### 15.3 Dingil adayları (güncel, YC=115, R=250, genişlik 90)
- Ön dingil x ≈ 450–600 (x=650'de pay 22–39 mm'ye düşüyor, 700'de çakışma).
- Arka dingil: iz 800 → x ≥ 2850 (27 mm); iz 850 → x ≥ 2750–2800 (11–29 mm); iz 900 → x ≥ 2750 (31 mm). **Aday: x_f ≈ 550, x_r ≈ 2800–2850, iz ön 1010 / arka 850–900, dingil mesafesi ≈ 2250–2300.** Toplam boy ≈ 3,1–3,2 m.
- Ackermann (L=2300, iz 1010): dış 22,5°, iç ≈ 26,9°.
- Kaba ağırlık dağılımı (varsayımlı parça kütleleri, sürücü + 10 kg balast dahil ≈196 kg): arka aks payı %45–50; balast öne (burun) konursa arka %45. Dağılım sorun görünmüyor.

### 15.4 Kural kontrol tablosu
Durum: ✓ uygun, ⚠ pay az / doğrulanacak, ✗ eksik (çizime eklenmeli), ? bilgi/CAD gerekli.
| Madde | İçerik | Durum | Not |
|---|---|---|---|
| 45a | Yükseklik 1000–1300 | ✓ | ≈1100 (YC=115) |
| 45b | Genişlik 1200–1300 | ✓ | Şasi 1230, kabuk ≈1260. **1200 alt sınırı olduğu için kabin daraltılamaz** (daraltma kazanç sağlamaz) |
| 45c | Boy 2200–3500 | ✓ | ≈3,1–3,2 m |
| 45d | İz ≥1000 ön / ≥800 arka | ⚠ | Ön 1010 hedef (sıfıra yakın pay), arka 850–900 |
| 45e | Dingil mesafesi ≥1200 | ✓ | ≈2250 |
| 45f | Sürücü bölmesi yükseklik ≥880, omuz genişliği ≥700 | ⚠ | İç yükseklik ≈920 (pay 40 mm, koltuk yastığı ve kask payına bağlı); omuz hizası net genişlik ≈1130 ✓ |
| 45g | Yer yüksekliği ≥100 | ✗→✓ | YC=135'te sıfır pay; YC=115 ile 120 mm |
| 45h | ≤225 kg | ✓ | tahmin 125–135 kg (sürücü hariç) |
| 25a-ii | Burun ile ayaklar arası ≥100 mm ezilme bölgesi | ? | Pedal x≈500–600 ise ≈500 mm; pedal kutusu yerleşimi gerekli |
| 25j | Sağlam taban (sürücü gövdesi yere değmesin) | ✗ | Çizimde taban paneli yok: 1,5 mm Al/kompozit taban eklenecek |
| 25h, 25g | Tahrik gövde içinde; enerji bölmesine hızlı erişim | ? | Kuyruk bölümünde çıkarılabilir panel/kapak planla |
| 26b | Roll bar kask çevresinde ≥50 mm, görüşü engellemeyecek | ⚠ | Kask tepe ≈ y 875, çatı borusu altı y 935 (≈60 mm, 34° yatık oturuş, koltuk tabanı y≈75 varsayımıyla). Kask arkası ile arka halka (x=2150) arası ≥50 mm → kalça noktası x ≲ 1600. Koltuk modeli gelmeden kesin değil |
| 26c | Roll bar omuzlardan geniş | ✓ | Çatı raylar eksen arası 640, omuz ≈ 450 |
| 26d | 700 N statik, deformasyonsuz | ⚠ | Kiriş-FEM (Ø30×2, E=69 GPa, 8 zemin düğümü mafsallı): maks. gerilme 68–91 MPa (HAZ akma ≈110–120 MPa → pay ≈1,3). Elastik yer değiştirme: düşey 4–13 mm, yanal (yan ray ortası) 17 mm. **Çatı ortasına enine boru (x≈1700, 640 mm) ekle** (yanal esneme yarıya iner). Sonuç basit model: mafsallar rijit, tek nokta yükü; Fusion Simulation ile teyit şart |
| 27 | Sürücü bölmesi ile enerji bölmesi arası sert, yangına dayanıklı bölme | ✗ | Arka halka düzleminde (x≈2150) panel yok; geçişler lastik rakorlu ve yangına dayanıklı dolguyla. Alüminyum levha tek başına yetmeyebilir → yangın dayanımı için çelik/yalıtım düşün |
| 57c, 66e | Akü bölme arkasında, koltuk altında değil | ✗→✓ | Kutu önü x=2100, hoop x=2150: **kutuyu ≥90 mm arkaya al (ön yüz x ≥ 2190)** |
| 57d-vi | Akü altında sağlam METAL tepsi (hafif alüminyum kabul değil) | ✗ | Çelik tepsi, kutu 316×220: ≈0,8–1 kg ek kütle; bijon/cıvata ile sabit, Velcro yok |
| 57f | Akü kutupları şasiden yalıtılı | ? | Alüminyum şasi → tepsi ve kutu yalıtım pulları |
| 29 | 5 noktalı kemer, bağlantılar ana yapıya | ✗ | Arka halkada omuz hizasında enine boru yok (yalnız y=950 çatı ve y=0 zemin). **y≈520–580'e (x=2150) enine bağlantı borusu** + zeminde ≈x 1650 yanal boru (bel/kasık bağlantısı) ekle. Omuz kayışı tepe bağlantısı omuz üstünden aşağıda olmalı |
| 30 | Her iki kapıdan <10 sn çıkış; kapı açıklığı ≥500×800 | ✓ | Yan düzlemde (x 1165–2135) kemer hizasında boru yok: açıklık ≈970 × ~1000 (sarılı yükseklik; bölüm 13'teki 530 mm yalnız z=600 düzlemindeki dikey kısımdı, üstteki eğik kısım da açıklığa dahil). **Kemer hizasına yan boru eklenirse açıklığı daralt**; yan çarpma kirişi kapı içine konmalı |
| 26a | Ön/yan/devrilme çarpma koruması | ⚠ | Yan çarpma için kapı içi kiriş veya yan tek boru; ön için burun çerçevesi |
| 28 | 90° yan görüş; aynalar 2500 mm² veya kamera | ? | Direk/hoop konumları sürücü gözüne göre CAD'de kontrol; ADC kameraları ayna yerine geçebilir (Madde 28d) |
| 31 | Ön korna | ? | Burun çerçevesine montaj |
| 32 | Önden direksiyon, iki el, hatasız | ✓ | Merkez girişli kremayer |
| 33 | Başı önde sürüş yasak | ✓ | |
| 34f | Dönen parçalara (dişli, mafsal) koruma | ✗ | Diferansiyel/mafsal koruması tasarlanacak |
| 37 | İç + dış acil durdurma (arka, gövdede kalıcı), fiziksel hava aralığı | ? | Dış buton kuyruk gövdesinde: kuyruk şasisine montaj yeri |
| 46b | Gövde tüm mekanik parçaları, tekerlek/süspansiyonu yukarıdan örter; tekerlek eksene kadar ön/arkadan | ? | Çamurluk kemerleri direksiyon dönüşünü içerecek; genişlik 1300 içinde |
| 46d | İki kapı ≥500×800 | ✓ | Menteşe/ray montajı için şasi noktaları |
| 46h | Bagaj 500×400×200 (ADC'de şart değil) | ? | Mileage başvurusu için yer lazım (burun yeterince yüksek değil: y 250–460) |
| 46j | Ön çekme kancası (araç ağırlığı kadar çekme, ≥30 mm açıklık) | ✗ | Burun x=0 enine borusuna kanca montajı |
| 48b | Tekerlek bölmesi sürücüden bölmeyle ayrılmış, şasiye/gövdeye değmez | ⚠ | Ön tekerlek x 300–850; ayaklar x≈565, z ±100: burun yan yüzlerine panel şart. Boşluk 47–55 mm ✓ |
| 49 | Lastik ≥80 mm | ✓ | 90 mm varsayım; lastik seçilmedi |
| 50 | Ön far, sinyal, arka stop/park, dörtlü; kenara ≤300 mm | ? | Gövde tasarımı |
| 51 | 4 diskli hidrolik, tek pedal ≥2500 mm², pedal→ana silindir rijit | ? | Burun enine borular x=175, 475 ve dik post x=770 ana silindir/pedal kutusu için uygun; yerleşim CAD'de |
| 52 | Silecek, havalandırma | ? | Silecek motoru ön halka (x≈960–1150) bölgesinde |
| 56b | Joulemetre kuyrukta görünür ve erişilebilir | ? | Kuyrukta servis kapağı |
| 20 | 60 kg sürücü → ≥10 kg balast (tam teçhizatla 70 kg), sürücü bölmesi dışında, ≤3 yer, mühür delikli (≥7 mm) | ✗ | Burunda 1–3 balast bağlantı noktası şasiye eklenecek (ağırlık dağılımı için balast burunda tercih edilir) |
| 26f | Kaldırma noktaları kırmızı okla işaretli | ? | Zemin x≈1150 / 2150 enine borular uygun |
| 38 | Onay sonrası değişiklik yeniden onay ister | — | Şasiyi kilitlemeden önce gövde ve montaj noktaları tamam olsun |

### 15.5 Boru bükme — görüşüm
- Köşeli (kesik-kaynak/mitre) şasi kurala aykırı değil; gövde şasiyi tamamen örteceği için aerodinamik kaybı yok. **Genel olarak yuvarlatmaya gerek yok.**
- 6061-T6 soğuk bükmeye elverişsiz (düşük süneklik, geri yaylanma). Mandrelli bükmede merkez çizgi yarıçapı ≥3–4×D = 90–120 mm olmalı; daha sıkı bükmede dış yüzde çatlama, ovalleşme ve et inceliği riski var. Bükme sonrası ısıl işlem imkânı yoksa dayanım yerel olarak değişebilir.
- Önerilen **hibrit**: yalnız roll-bar halkalarını (ön ve arka halka, dikey–eğik geçiş ≈35°) tek boru olarak R≈120 mm ile bük → en yüksek momentli üst köşelerde kaynak kalmaz (HAZ'dan kaçınılır), kaynak sayısı azalır. Geri kalanı düz boru + mitre kaynak.
- Bükme yalnız tek düzlemde (düzlemsel) yapılsın; üç boyutlu bileşik bükmeden kaçın.
- Şahinler Metal'e sor: CNC mandrelli bükme var mı, Ø30×2 Al'de minimum yarıçap/yaylanma deneyimi, bükülmüş boru kesim toleransı, kaynak sonrası ısıl işlem.
- Her kaynak bağlantısı HAZ nedeniyle ≈110–120 MPa'ya düşer: yüksek yükte (süspansiyon bağlantıları, hoop alt köşeleri) plaka/köşebent kullan.

### 15.6 Açık sorular (Aras'tan)
1. Koltuk hangi model/tip? (kovan mı, araba koltuğu mu; yükseklik, sırt açısı sabit mi, ayarlı mı; ölçüleri, montaj delikleri)
2. Direksiyon kutusu hangi araçtan (Golf mü, başka mı)? Pinyon girişi ortada mı yoksa kenarda mı? Kremayer boyu, dönüş (kilitten kilide) stroku, pinyon dönüş sayısı.
3. ADC'de direksiyonu aktüatör (NEMA/servo) mu çevirecek; sürücü simidi mekanik mi bağlı kalacak, yoksa elektrikli dolaylı (steer-by-wire)? (Madde 32d)
4. Fren: ana silindir tipi (tek çift devreli mi, iki ayrı mı), disk/kaliper hangi aracın, boyutları.
5. Tekerlek/lastik: jant (16", PCD, ET, genişlik) ve lastik markası/ebadı belirlendi mi? Dış çap ve genişlik gerçek değerleri.
6. Motor/diferansiyel: üç yönden ölçü (en/boy/yükseklik), aks çıkış mili/flanş çapı ve mil tipi (yarın istemiştim; zor dedin, fotoğraf+metre yeter).
7. Hangi sürücü: gerçekten 174 cm / 60 kg mı olacak? Yedek sürücü var mı? (Balast ve oturuş buna bağlı.)
8. Bagaj (Mileage için): Mileage'a girecek miyiz, yoksa yalnız ADC mi? (Bagaj ve amaca özel kontrolcü maliyeti buna bağlı.)
9. Çizimdeki iki küçük simetrik parça (x 945–1268, z ±370, ≈344 cm³ her biri) ne? (Aracın ön camı/dash sac mı?)
10. Şahinler Metal'in hangi dosya biçimini (STEP, DXF kesim listesi) ve hangi tarihi istediği.

### 15.7 Karar günlüğüne eklenecek
| 2026-11-27 | Ön iz hedefi ≈1010 mm (1050–1100 değil) | Direksiyon kilidinde dönmüş tekerlek zarfı ≤1300 genişlik; şasi boşluğu yeterli | STEP + hesap | Çamurluk kemeri tasarımı |
| 2026-11-27 | Teker merkezi Y=115 (≥120 mm yer yüksekliği) | Madde 45g pay | STEP hesabı | Süspansiyon çökmesi ve sürücü+balast ile ölçüm |
| 2026-11-27 | Akü kutusu ≥90 mm arkaya | Bölme x≈2150 + panel | Madde 27/66e | Diferansiyel/kuyruk yerleşimi |
| 2026-11-27 | Şasiye eklenecek: omuz hizası enine boru, çatı orta enine boru, taban paneli, bölme paneli, balast ve çekme kancası noktaları, çelik akü tepsisi | Madde 20, 25j, 27, 29, 46j, 57d | Chapter I | CAD'de ekle |

---

## 16. Aras'ın yanıtları (23:15) + web sitesi sohbeti için cevaplar — 27 Kasım 2026
### 16.1 Aras'ın yanıtları [Beyan]
- Koltuk: model kafada yok; elde **Monza'ya ait** koltuklar var (tartılan 14,7 kg bunlardan biri sayılır, teyit bekliyor); gerekirse yeni **yarış koltuğu** alınabilir.
- Direksiyon kutusu **belli değil**; **rack and pinion** düşünülüyor. Direksiyon miline **NEMA 43 step motor** bağlanıp kontrol yapılacak (eski raporda NEMA 34 yazıyor → etiketten teyit).
- Hem **manuel hem otonom** direksiyon için step motorlu bir **dişli kutusu** yapılacak.
- Jant 16 inç hedefi var; **jant ve lastik alınmadı**, araştırılacak. **Fren sistemi alınmadı**: 4 hidrolik disk, araştırılacak.
- **Araç Mileage kurallarına göre tasarlanacak**, **ADC kesin**. "Sürücü zorunluluğu" soru işareti: Chapter IV'e göre ADC'de Safety Driver her zaman araçta olmalı, elleri iki güvenlik cihazında ve direksiyondan uzakta (Madde 405c,e; 412f), yani **sürücüsüz ADC kuralda yok**. Sürücü için tasarım (koltuk, kemer, roll bar, balast) tamamen geçerli kalır.
- Şahinler Metal ve bilinmeyen parçalar (iki küçük simetrik gövde) sonra netleşecek.
- Sonuç: tasarım kısıtları Mileage'ı da kapsamalı (amaca özel kontrolcü, ölü adam kolu, 500×400×200 bagaj alanı, ADC'de iki el güvenlik cihazı).

### 16.2 Web sitesi sohbeti (Faz 2) için hazır cevaplar
1. **Motor:** marka/model **bilinmiyor**. Etiket: DC MOTOR, 48 V, 1000 W, 450 r/min, 20 A, "Made in China, QC PASS", model/seri görünmüyor; 3 fazlı, hall sensörlü, siyah dökme dişli/diferansiyel gövdeli birim. Sitede "Seçilmedi / model bilinmiyor, numune test edilecek" yaz. (Arora 48 V 500 W ve diğer eski adaylar eski plandı, kullanma.)
2. **Motor sürücü:** Curtis 1232SE **PC-2'nin** sürücüsüydü ve arızalı. Yeni araç için sürücü **seçilmedi**. Tartılan 0,9 kg'lık birimin modeli kayıtta yok (Aras teyit edecek). Mileage kurallarına göre (Madde 66a) ticari sürücü kabul edilmez, amaca özel sürücü gerekir; ADC'de bu şart yok (Madde 402b).
3. **Fren:** disk çapı ve kaliper **belli değil**, alınmadı. Şart: 4 diskli hidrolik, tek pedal ≥2500 mm², çift devre (Madde 51). Sitede "Seçilmedi" yaz.
4. **Kural sürümü:** "doğrulanacak" rozetleri **2027 Official Rules Chapter I** (Madde 20–66) ve **Chapter IV (ADC)** esas alınarak; Chapter II yalnız 2026 (Polonya, Katar) referans, 2027 Chapter II henüz yayımlanmadı. Taslak değil, 2027 resmî kural kitapçıkları.
5. **Şasi ölçüsü: değişti.** V2: ≈2675 × 1183 mm. Ø30 boru STEP çizimi [Gözlem]: şasi **2830 × 1230 mm (boy × genişlik), yükseklik 980 mm** (boru dış yüzeyleri dahil, tekerlek ve kabuk hariç). Tekerlekler eklenince toplam boy ≈3,1–3,2 m olur. Boru Ø30×2 Al 6061-T6, ≈34,6 m eksen uzunluğu (Aras'ın hesabı ≈39 m / 18,53 kg).
Diğer güncel veriler siteye: akü 15S3P LiFePO₄ ≈864 Wh, 9×5 kutu 316×220×90 mm; tahrik: tek orta motor + yarım diferansiyel + mafsallı aks (zincir kaldırıldı); direksiyon: rack and pinion + NEMA 43 (teyit) step; jant 16" hedef (alınmadı); sürücü 174 cm/60 kg.

### 16.3 Claude Code devri
- Prompt: `claude/Vaccino_ClaudeCode_Mekanik_Prompt.md`; kodlar: `claude/Vaccino_Hesap_Scriptleri.md`.
- STEP dosyası Aras'ın bilgisayarında (`shell eco izim 30luk boru.step`); sohbet çalışma alanındaki kopya Claude Code'dan erişilemez, boru tablosu prompt dosyasında yer alıyor.
- Kiriş-FEM sınırları (Claude Code dikkate almalı): burulma gerilmesi hesaba katılmadı, mesnetler 8 zemin düğümünde mafsallı, yük tek noktadan; düğüm eşleme toleransı 25 mm (CAD uç sapması nedeniyle). Boyuna yük durumlarında maksimum gerilme mesnet tepkisinden kaynaklanıyor olabilir.

---

## 17. Saç paneller, bagaj, kapı, Formula Student raporu — 28 Kasım 2026, 00:30
### 17.1 Aras'ın istekleri [Beyan]
- Çizime **alt sac (taban paneli)** eklenecek ve kapatılacak.
- Sürücü bölümü ile arka tahrik bölümü arasına **duvar gibi sac** (bölme) konacak (Madde 27).
- Diferansiyel üstündeki "dikdörtgen + 2 üçgen panel" bölümü **gerçek bir bagaj alanı** olacak, altı sacla kapatılacak.
- **Kapı** için fikir üretilecek (kurallar şartnamede).
- Arkadaşının Formula Student takımına ait rapor (kamber, kaster vb.) konu başlıklarıyla işlenecek. **Rapor bu oturuma ulaşmadı**, yeniden istenecek.

### 17.2 Kütle etkisi (kaba, varsayım)
- Taban sacı: alan ≈2,25 m² (kabin 1,2 + geçiş 0,33 + burun 0,38 + kuyruk 0,34). 1,0 mm Al ≈ 6 kg, 1,5 mm ≈ 9 kg. Petek/sandviç panel ≈ 4 kg düzeyinde olabilir (maliyet yüksek).
- Bölme (x≈2150, kesit alanı ≈1,0 m²): 1,5 mm Al ≈ 4 kg; 0,8 mm çelik ≈ 6,5 kg (yangına karşı çelik daha güvenli; Madde 27b açık alev şartı).
- Bagaj zemin/yan duvarları, ön tekerlek bölmesi panelleri ≈ 3 kg.
- Toplam ek ≈ 13–19 kg → toplam tahmin ≈ 140–155 kg (sürücü hariç) < 160 hedef < 225 sınır.

### 17.3 Bagaj sığma kontrolü (500×400×200 mm, L×H×W, Madde 46h)
Kuyruk boruları [Gözlem]: y=300 zemin ray/döşeme (x 2300–2800, z±250), yan "üçgenler" (2150,550,600)–(2600,800,250)–(2800,300,250), üst eğik boru (2597,807)→(2800,300) (eğim ≈2,5 mm/mm).
- Bagaj tabanı y≈316 (döşeme borusu + sac), tavanı y≈716 (400 mm iç yükseklik).
- Ön yüz x≈2167 (bölme + payı); arka sınır: eğik boru alt yüzeyi y=716'yı x≈2633'te kesiyor → kullanılabilir uzunluk ≈466 mm < 500 mm. **Mevcut çizimle sığmıyor (≈35–50 mm eksik).**
- Genişlik 200 mm ✓ (kuyrukta z ±250), yan yüzler x=2600'de z≈377'ye açılıyor.
- Çözümler: (a) üst apeks çaprazını x≈2670–2700'e kaydır / tavanı daha arkaya uzat; (b) bagaj tabanını y=250'ye indir (diferansiyel yüksekliği ≤≈235 mm şartıyla); (c) kuyruğu 50 mm uzat (boy ≈3,2 m'de kalır). Alternatif yer yok (burun yüksekliği y 250–460, ayaklar orada).
- Bagaj dışarıdan kolay erişilebilir olmalı (üst/arka kapak), tabanı ve yan duvarları olmalı; altında diferansiyel/akü var: sac zemin bu bölmeyi bagajdan ayırır.
- Bagaj ADC için şart değil (Madde 402b); Mileage için şart, ve Aras aracı Mileage'a göre tasarlıyor.

### 17.4 Kapı fikirleri (Madde 46d,e; 30; 28; 52)
Kurallar: iki kapı (her yanda bir), her biri yalnız sürücü bölmesine açılır, açıklık ≥500×800 mm (50 mm köşe yarıçaplı şablon, dikey veya yatay), menteşe veya ray ile bağlı (bant, Velcro yasak), tek eylemle içeriden ve dışarıdan alet olmadan açılır, sticker, sürücü tam kemerli <10 sn çıkar (her iki kapı), pencere/görüş (Madde 28).
Çizimde açıklık: x 1165–2135 (970 mm), yükseklik sarılı ≈1000 mm; yan düzlemde boru yok (alt eşik y=0, üst ray z=320,y=950).
- **A) Öne menteşeli klasik kapı [öneri]:** menteşeler ön halka direklerinde (x=1150, z=600; y≈120 ve y≈480), kilit arka halka direğinde (x=2150, y≈300). Basit, ucuz, hafif; imalatta şasiye ek boru gerekmez, yalnız menteşe/kilit plakaları. Kapı içine yan çarpma kirişi (Al boru 20×20 veya 25×2, menteşe–kilit arası) konur.
- **B) Çatıdan menteşeli yukarı açılan (kanatlı):** menteşe çatı rayı (z=320,y=950, 898 mm) üzerinde, gaz amortisörlü. Çıkış kolay ama menteşe/amortisör yükleri çatı rayına biner (roll bar yükü 700 N testi etkilenir), yan devrilmede alttaki kapı kullanılamaz (diğeri açılmalı), kütle artar.
- **C) Sürgülü kapı:** yan yüzey dik + eğik olduğu için ray tasarımı zor; ön ve arka halka arasında kapı boyu (970) kadar yer olmadığı için önerilmez.
- Detaylar: kilit tek hareketle (iç ve dış kol), sticker yeri; pencere polikarbonat, sağlam; conta (hafif yağmur, Madde 52); kapı kasası şasiye yan çarpma yükünü aktarmalı. Kapı açıklığının alt eşiği y=0 → sürücü bineceği yükseklik düşük, ancak taban sacı eşikte olacak.
- Şasi hazırlığı (imalattan önce): menteşe ve kilit plakaları için ön/arka halka direklerine yerel takviye, yan çarpma kirişinin bağlanacağı noktalar.

### 17.5 Taban ve bölme sacı notları
- **Taban sacı:** Madde 25j (sağlam taban). Alt yüz boru altından (y=−15) geçmemeli ya da yer yüksekliği payı (≥100 mm, hedef 120) korunmalı: sacı boruların üstüne veya yanına al; perçin/yapıştırıcı ile bağla, tabanı kayma paneli olarak çalıştır (burulma rijitliği artar, FEA ile ölç). Su tahliye deliği, havalandırma ve akü gaz çıkışı ayrıca. Alt yüz düz olsun (aerodinamik).
- **Bölme (x≈2150):** Madde 27: sert, açık alevden koruyan, sürücünün enerji bölmesine erişimini engelleyen; delikler lastik rakorlu ve yangına dayanıklı dolguyla (kablo, hortum, kemer). Kemer bağlantı borusu bölmenin önünde olursa delik gerekmez. Alüminyum tek başına yangına dayanımı için yeterli olmayabilir → çelik, ya da Al + yangın bariyeri; kesin malzeme için organizatör gözüyle kontrol.
- **Ön tekerlek bölmesi / burun yan panelleri:** Madde 48b.

### 17.6 Formula Student raporu için konu başlığı çerçevesi (rapor gelince doldurulacak)
Başlıklar: (1) süspansiyon tipi ve hardpoint'ler, (2) kamber (statik/dinamik), (3) kaster ve iz (trail), (4) kingpin eğimi ve scrub yarıçapı, (5) toe (ön/arka), (6) Ackermann yüzdesi, (7) roll center, roll rijitliği, anti-dive/anti-squat, (8) yay/damper ve doğal frekans, (9) lastik verisi (basınç, sürtünme, yuvarlanma direnci), (10) fren dengesi ve ağırlık dağılımı, (11) şasi burulma rijitliği hedefi, (12) yük durumları ve güvenlik katsayıları, (13) ağırlık bütçesi. Formula Student araçları geniş yapışkan lastik ve yüksek yanal ivmeyle çalışır; Shell Eco-marathon aracı düşük hız (≈30–35 km/sa), ince lastik ve yuvarlanma direnci odaklıdır → değerler olduğu gibi alınmaz, hedefler yeniden kurulur.

### 17.7 Karar günlüğüne eklenecek
| 2026-11-28 | Taban sacı, bölme sacı, bagaj bölmesi (kuyrukta, tabanı saclı), kapı seçenekleri | Madde 25j, 27, 46d,h; Aras istekleri | sohbet | Bagaj sığması (466 < 500 mm), kapı tipi, malzeme/kalınlık, FS raporu |


---

# Vaccino 26/27 — Süspansiyon: FS belgeleri + Vaccino hesapları (Bölüm 18)

Devir kaydının devamı (bölüm 13–17: `claude/Vaccino_Mekanik_Devir_Kaydi_2.md`, bölüm 0–12: `claude/Vaccino_Mekanik_Devir_Kaydi.md`). Hesap kodu: `susp_calc.py`, `susp_pick.py`.

## 18. Süspansiyon: Formula Student belgeleri + Vaccino'ya özel hesap ve hedefler — 28 Kasım 2026, 01:30
### 18.1 Kaynak belgeler ve kullanım kuralı
- Aras'ın arkadaşından gelen 4 PDF (biri yinelenmiş, md5 aynı): (1) FSAE Süspansiyon Geometrisi Özet Rehberi (7 s), (2) SAU Formula Süspansiyon Geometrisi ve Dinamik Hedefler (2 s, KTM 390 motorlu ~328 kg araç), (3) FSAE Aktarma/Yay/Amortisör/ARB Özet Rehberi (6 s).
- **Kural (Aras): belgelerdeki değerler bize ait değil; yalnız yöntem/formül alınır, değerler Vaccino için yeniden hesaplanır.**
- Belgelerden **alınan yöntemler:** yük transferi (ΔFz = m·ay·hCG/T, ΔFx = m·ax·hCG/L), Kw = Ks·MR², Kride = Kw·Kt/(Kw+Kt), fn = (1/2π)√(Kride/ms), roll gradient, ζ ve c hesabı, pushrod kuvveti, RC/FVSA/anlık merkez mantığı, tasarım yük zarfı (3G bump + fren/yanal) ve emniyet katsayısı yaklaşımı, kamber şimi ve ayarlı rot başı ihtiyacı.
- Belgelerdeki **bize uymayan** kabuller: aero ve hCG 280–300 mm; 1525 mm dingil/9 m hairpin/skidpad/autocross hedefi; 10"–13" yapışkan yarış lastiği (TTC verisi); 1,2–1,6 g yanal; %55 Pro-Ackermann; ±25,4 mm FSAE tekerlek hareketi kuralı; 38–45 mm yer yüksekliği; 2,4–3,6 Hz frekanslar; çok yüksek sürüş sertliği; 8–12 Nm direksiyon pik torku. (Bizde: 2275 mm dingil, ≥100 mm yer yüksekliği, ince/yüksek basınçlı eco lastik, 25–35 km/sa, ADC + Mileage.)

### 18.2 Girdi varsayımları (hepsi [Varsayım]; tartı/ölçüm gelince değiştir)
- Kütle: 145 kg (sürücü hariç, bölüm 17.2 tahmini) + 70 kg sürücü/balast = **215 kg**. Ön aks ağırlık payı %52 (arka %48).
- hCG ≈ 330 mm (aralık 280–380; koltuk, akü ve balast yerleşimi kesinleşince hesaplanacak).
- Dingil mesafesi 2275 mm, ön iz 1010, arka iz 875 mm. Yaylanmayan kütle: ön 7,0 / arka 7,5 kg (jant+lastik+upright+disk+kaliper+yarım kol; arka aks mili hariç, motor+diferansiyel yaylanan).
- Lastik düşey sertliği Kt = 150 N/mm (120–180 aralığında sonuç ≈%3 değişir). **Lastik seçilmedi**: Kt, basınç, Cα, Crr, jant ofseti lastik seçilince kesinleşir. Teker yarıçapı 250 mm, genişlik 90 mm varsayımı.

### 18.3 Hesap sonuçları
**Yük transferi** (T ort. = 0,94 m):
| hCG | devrilme eşiği ay/g | ay=0,5 g'de toplam ΔFz | ax=0,5 g'de ΔFx |
|---|---|---|---|
| 280 | 1,68 | 313 N | 130 N |
| 330 | 1,43 | 369 N (%17,5 ağırlık) | 153 N |
| 380 | 1,24 | 425 N | 176 N |
- Statik teker yükü: ön 548 N (55,9 kg), arka 506 N (51,6 kg). Yaylanan kütle köşe başına ön 48,9 / arka 44,1 kg.
- Gerçekçi yanal ivme: 6 m dönüşte 15 km/sa → 0,29 g, 20 km/sa → 0,52 g, 25 km/sa → 0,82 g. Eco lastikle günlük çalışma ≤0,5 g; tasarım yükü için 1,2 g sanal sınır kullan.
- Fren/ivme: ax çoğunlukla ≤0,1 g (ivmelenme ≈0,5 m/s²) → boyuna transfer 31 N; **anti-dive / anti-squat tasarım hedefi yok** (pitch sorunu yok). Yan görünüşte kollar yatay yakın tut, hedef %0–15.

**Doğal frekans, yay, amortisör** (Kt=150 N/mm):
| | Ön | Arka |
|---|---|---|
| fn | 2,2 Hz | 2,4 Hz (+%9, "flat ride") |
| Kride / Kw | 9,3 / 10,0 N/mm | 10,0 / 10,7 N/mm |
| Yay Ks (MR 0,9) | 12,3 N/mm ≈ 70 lb/in | 13,3 N/mm ≈ 76 lb/in |
| Yay Ks (MR 0,8) | 15,6 N/mm ≈ 89 lb/in | 16,8 N/mm ≈ 96 lb/in |
| Amortisör c, düşük hız ζ=0,65 (MR 0,9) | 1120 N·s/m | 1105 N·s/m |
| Amortisör c, yüksek hız ζ=0,30 (MR 0,9) | 517 N·s/m | 510 N·s/m |
- fn aralığı gerekçesi: düz pist, aero yok, 25–35 km/sa, eco lastik; FSAE'deki 2,4–3,6 Hz gerekmez. Alt sınır 1,8 Hz altına inme (dibe vurma). 2,0–2,5 Hz arası çalışılabilir; sertlik ±%20 oynar.
- 50 mm toplam tekerlek hareketi için amortisör stroku 45 mm (MR 0,9) → standart 50–60 mm stroklu amortisör uyar, uçlarda 3–5 mm pay.
- **Roll:** yalnız yaylardan roll gradient ≈ **2,96 °/g** → 0,5 g'de ≈ **1,5°** (RC 70 mm, kol 260 mm varsayımı). Eco hızlarda kabul edilebilir; **ARB şimdilik yok** (ağırlık, kütle, parça), ancak ön ve arkada ARB bağlantı noktaları için yer bırak. Yalnız yay payı ön %55 elastik yük transferi: arka lastik doyumu için sorun görünmüyor.
- Yük zarfı (köşe): statik 548 N, **3G bump 1645 N** (bump stop ile), yanal 1,2 g sanal: dış teker düşey ≈1010 N + yanal ≈1213 N. Emniyet katsayısı **≥2,0**: kaynak bölgesi akması ≈110–120 MPa (bölüm 10); bağlantı kulakçıkları çift taraflı (double shear), plaka/köşebentli.

**Direksiyon (aktüatör + manuel):**
- 100 % Ackermann geometrik değer (L=2275, t=1010, dış teker 6 m yayı): dış **22,3°, iç 26,6°** (fark 4,3°). %50'de iç 24,3°. Düşük hız ve ince lastik: **%100'e yakın (≥%80) Ackermann hedefle**; FSAE'deki %55 Pro değerini alma. %0 (paralel) iç lastiği sürükler ve direksiyonu zorlaştırır.
- Duruşta lastik burulma momenti (iki teker toplam, μ=0,8, 4 bar lastik temas alanı ≈1370 mm²): **≈12 N·m** (3 bar: 14, 5 bar: 11; μ=1,0 → 15 N·m). Scrub yarıçapı katkısı eklenir: tasarım değeri **≥20 N·m (iki teker kingpin'de)** al.
- Direksiyon kolu 100 mm → kremayer kuvveti ≈122 N (iki teker); pinyon yarıçapı 10 mm → pinyon torku ≈1,2 N·m; ±50 mm strok → pinyon ±286°, kilitten kilide ≈1,6 tur (r=7,5 mm → 2,1 tur; r=12,5 mm → 1,3 tur). **Tüm tasarım NEMA 43'ün (veya dişli kutulu step) ≥ 3 N·m kullanılabilir tork ve manuel direksiyondan güvenli devir alma/devre dışı kalma (Madde 32d) ile uyumlu olmalı.** Gerçek kremayer/pinyon seçilince tekrar hesaplanır.

**Lastik kayması / yuvarlanma direnci (Mileage için kritik, Cα/Fz = 6–10 /rad varsayımı, Crr=0,002):**
| toe / teker | Crr'ye ek direnç |
|---|---|
| 0,05° | %0,2–0,4 |
| 0,10° | %0,9–1,5 |
| 0,25° | %5,7–9,5 |
| 0,50° | %23–38 |
→ FSAE'deki 0,25° toe-out ve 0,30° toe-in Mileage'da doğrudan enerji kaybıdır. **Hedef: ön ve arka toe 0 ± 0,10° (teker başına), ayarlı rot başı şart**; kamber de aynı nedenle sıfıra yakın.

**Geometri sonuçları (STEP'ten çıkarım):**
- Ön dingil x≈550: burun yarı genişliği 250 mm, tekerlek merkezi z=±505 → alt kol boyu yalnız ≈ **190–230 mm**; arka dingil x≈2800–2850: şasi yarı genişliği 250, tekerlek merkezi z≈±437 → alt kol ≈ **170–210 mm**, yarım aks ≈340 mm. [Varsayım: jant ofseti/upright ölçüsü yok]
- Kısa kol, 25 mm bump'ta lastik yanal kayması: 180 mm kolda 1,7 mm, 220 mm kolda 1,4 mm (hedef <3 mm ✓).
- Arka mafsal açısı: aks çıkışı tekerlek merkezi yüksekliğinde (YC=115) olursa ±25 mm harekette ≈4° (tipik sabit mafsal sınırlarının çok altında; üretici verisi ile teyit).
- Statik yer yüksekliği ≥100 mm (Madde 45g) yalnız durağan ölçülür; hareket aralığı **±25 mm** (toplam 50 mm) alınırsa bump'ta en alçak nokta ≈95 mm; hedef statik 120 mm ile bump stop'u +20 mm'de devreye al (en alçak nokta ≥100).

### 18.4 Vaccino süspansiyon başlangıç hedef tablosu (CAD hardpoint taslağı için)
| Parametre | Ön | Arka | Neden |
|---|---|---|---|
| Tip | çift salıncak (Beyan) | çift salıncak (Beyan) | Aras kararı |
| İz (lastik temas orta noktaları) | 1010 mm | 850–900 mm | Madde 45d, genişlik ≤1300 |
| Dingil mesafesi | ≈2275 mm | | STEP çakışma hesabı |
| Tekerlek hareketi | ±25 mm (bump stop +20) | ±25 mm | yer yüksekliği, kolay paketleme |
| Statik yer yüksekliği | ≥120 mm (hedef) | ≥120 mm | Madde 45g payı |
| Doğal frekans | 2,2 Hz | 2,4 Hz | bölüm 18.3 |
| Yay | ≈12 N/mm (MR 0,9) | ≈13 N/mm (MR 0,9) | hesap |
| MR | 0,8–0,95 | 0,8–0,95 | doğrudan etkili amortisör için |
| Sönümleme ζ | 0,65 düşük / 0,30 yüksek hız | aynı | düz pist |
| Roll gradient | ≈3 °/g (ARB yok) | | 0,5 g'de ≈1,5° |
| Statik kamber | 0 … −0,5° | 0 … −0,3° | rolling resistance (Mileage) |
| Kamber kazancı | −0,2 … −0,6°/25 mm | −0,2 … −0,5°/25 mm | roll telafisi |
| Statik toe | 0 ± 0,10° | 0 ± 0,10° | enerji kaybı (18.3) |
| Kaster | +3° … +4° (mekanik iz ≈13–17 mm) | sabit | kendini toplama, direksiyon eforu |
| KPI | ≤8° | — | jant içi paketleme |
| Scrub yarıçapı | 0 … +15 mm | — | jant ofseti sabitlenince |
| Ackermann | ≥%80 (≈%100 geometrik) | — | 6 m dönüş, düşük hız |
| Bump steer | <0,05° / 25 mm | <0,05° / 25 mm | doğrudan alınabilir |
| Roll center (zemin ref.) | 40–80 mm | 50–100 mm | hCG≈330, kol 250–290 mm |
| RC göçü (2° roll + 15 mm bump) | ΔZ <15 mm, ΔY <80 mm | aynı | FS rehberi, CAD doğrulaması |
| Anti-dive / anti-squat | hedef yok (≈%0–15) | | ax ≤0,1 g |
| Yaylanmayan kütle (köşe) | ≤7–8 kg | ≤8–9 kg | tekerlek takip kalitesi |
| Mafsal açı payı / SF | ≥4° / SF ≥2,0 | ≥4° / SF ≥2,0 | belgelerdeki yöntem + HAZ |

### 18.5 Açık sorular / bağımlılıklar
1. **Lastik ve jant (16") seçimi** her şeyi belirler: Kt, Cα, maks. basınç (Madde 49: üretici basıncını aşma), ET, genişlik, dış çap. Önce bu.
2. hCG: koltuk, akü, balast konumu ve sürücü hizası CAD'de ölçülmeli (±50 mm hCG ≈ ±%15 yük transferi).
3. Kremayer/pinyon ve NEMA 43 tork eğrisi; manuel + otonom devir teslim şekli.
4. Amortisör ürün/stroku, direkt etkili mi pushrod/rocker mı (şasi düğümleri Ø30 boruda; direkt etkili daha az parça ve kütle, bu araç ağırlıkları için yeterli görünüyor [Aday]).
5. Fren diski/kaliper ölçüleri (kingpin ve scrub paketlemesi), arka aks mili mafsal tipi.
6. Hesaplama kodu: `/home/claude/scripts/susp_calc.py`, `susp_pick.py` (çalışma alanında; tekrar gerekirse Claude Code için `Vaccino_Hesap_Scriptleri.md`'ye eklenebilir).

### 18.6 Karar günlüğüne eklenecek
| 2026-11-28 | FS belgeleri yalnız yöntem olarak kullanılır; süspansiyon hedefleri Vaccino için 18.4 tablosu (fn 2,2/2,4 Hz, ±25 mm, toe 0±0,1°, ≥%80 Ackermann, ARB yok, anti-dive/squat yok) | Aras: "içindeki veriler bize ait değil"; hesap 18.3 | sohbet + 3 FSAE belgesi | Lastik/jant seçimi, hCG, CAD hardpoint + Fusion hareket analizi |


---

# Vaccino — Bölüm 19: Dingil mesafesi 1900 + çift salıncak/coilover (2026-11-28)

**Karar (Aras onayı 2026-11-28):** ön dingil x=550, arka dingil x=2450, L=1900, iz ön 1010 / arka 875. Neden: eski yerleşim (ön teker x≈1150) kısa dingil mesafesi + uzun burun; tekerler kafes dışında kalıyordu. Arka dingil kuyrukta olmak zorunda değil; yalnız iki kuyruk köşegeni engelliyor (kaldırılırsa arka x=2450'de +34 mm boşluk).

## 19.1 Varsayımlar
- Kolların 2B (ön görünüş) kinematiği; A-kol bacakları x=aks±90 mm (VARSAYIM); tekerlek yarıçapı 250; zemin y=−135; rotil/lastik esnekliği yok.
- Ön görünüşte alt kol yatay (y=15). Üst kol pivotu z=250, y=246 (şasi burun kenarı); üst rotil y=270.
- m=215 kg, ön pay %52 (sürücü x≈1500'de %50/50 çıkıyor; %52 muhafazakâr tutuldu), Kt=150 N/mm, hCG=330 mm (hepsi varsayım).

## 19.2 Hardpoint (z,y) ve sonuç
| | Ön | Arka |
|---|---|---|
| Alt kol | (270,15)→(477,15), 207 mm | (285,15)→(415,15), 130 mm |
| Üst kol | (250,246)→(445,270), 196 mm | (250,246)→(415,270), 167 mm |
| Roll center | 36 mm | 37 mm |
| Kamber kazancı ±25 mm | −0.69° / +0.66° | −0.71° / +0.92° |
| Temas kayması (+25) | +0.3 mm | −0.5 mm |
| Coilover alt/üst | alt kolda %75 / (200,340) | alt kolda %75 / (200,340) |
| Coilover boyu, açı | 395 mm, ~34° | 373 mm, ~29° |
| MR (bump/droop) | 0.63/0.59 → 0.61 | 0.68/0.62 → 0.65 |
| Ks | 26.9 N/mm (153 lb/in) | 25.3 N/mm (145 lb/in) |
| c (ζ0.65 / ζ0.30) | 2443 / 1128 Ns/m | 2114 / 976 Ns/m |
| Strok | ±15 mm (toplam 30) | ±15 mm |

## 19.3 Yorum / riskler
- [Gözlem] Roll center 36–37 mm hedeften (40–80) biraz düşük; üst kol pivotu şasi kenarında (z=250) olduğu için daha fazla artmıyor. Aday çözüm: üst pivotu 2–4 mm aşağı almak (RC ↑, kamber kazancı ↑) ya da şasiyi kenarda genişletmek.
- [Gözlem] Kamber kazancı −0.7°/25 mm hedef aralığın (−0.2…−0.6) hafif dışında; fiziksel tasarımda Toe/kamber ayarı ve lastik testiyle doğrulanmalı.
- Arka alt kol sadece 130 mm: rotil açısı ~11°, kısa kol hassas; arka iz 900'e çıkarsa kol uzar.
- Coilover 34° eğik: sürtünme/yan yük artar; MR 0.6 olduğu için yay sert (≈150 lb/in) — Shell kuralı/komponent seçimi açık.
- Doğrulanmadı: CAD çakışma kontrolü (coilover–jant–yarım mil), rotil açı sınırları, gerçek hCG, lastik Kt, gerçek yay/damper ürünü.

## 19.4 Yeniden doğrulanan eski sayılar (L=1900)
Ackermann %100: iç 22.1°, dış 18.5°, dış ön tekerlek yarıçapı ≈6.0 m (kural Art 47 sınırı; marjin yok — bkz. 19.8; eski "orta yarıçap 5.1 m" yanlış ölçüydü). Statik tekerlek yükü %52: 548/506 N; %50: 527 N. Bölüm 18'deki L=2275 Ackermann değerleri (22.3°/26.6°) GEÇERSİZ, yerine bunlar.

## 19.5 Şasi değişiklik listesi
Kuyruk köşegenleri sil; arka alçak raylar y=15, z=±275; ön süspansiyon çemberleri x≈470 ve 640; batarya diferansiyel arkası x≈2600–2820; bagaj 500 mm yeniden kontrol; fark/motor ölçüsü bilinmiyor.

## 19.6 Karar günlüğü
2026-11-28 — L=1900 kabul; çift salıncak adayı; coilover alt kolda %75 (direkt etkili). Neden: görünüm + tekerlek kafes içinde + ağırlık dengesi.

## 19.7 Revizyon (2026-11-28 12:00) — model çakışmalarına cevap (v2 prompttaki 3. ve 4. bölümü DEĞİŞTİRİR)
Neden: Claude Code sitede 1900 modelini kurunca 8 sorun bildirdi (bacak/ayak, arka aks–coilover çakışması, boru yok, strok, boşluk).
- **Bacak hizası:** ön süspansiyon çemberleri x=470 ve **x=600** (eski 640 → ayak çakışması 8 mm). A-kol bacakları asimetrik olabilir; rotil x=550'de kalır.
- **Coilover düzlemi:** ön → arka bacak düzlemi x=600; arka → ön bacak düzlemi **x=2360** (aks x=2450'deki tahrik aksından 90 mm uzak, çakışma biter). Rot kolu/kremayer ön tarafta (x≈470–500, y≈100), coilover'in tarafında değil. Ön direksiyon kolu önde olduğu için Ackermann yeniden doğrulanacak (DOĞRULANMADI).
- **Üst coilover bağlantısı:** (z=230, y=246) = çemberin enine borusu üzerinde. Ön çemberler x=470/600, arka çemberler x=2360/2540; hepsi kapalı: dikmeler z=±250 (taban/ray y→246) + y=246'da enine boru. Üst salıncak pivotu (250,246) çember köşe düğümü, boru üzerinde.
- **Arka alt kol:** alt pivot (250,15) (ray z=±250'ye alındı, braket gerekmez) → kol 165 mm (eski 130). Kamber kazancı −0.71 → −0.82°/25 mm (hedefin biraz dışı, kabul/aday).
- **Yeni sonuçlar:** ön MR 0.57 (b0.59/d0.55), coilover ≈302 mm, 40°; arka MR 0.63 (b0.65/d0.61), ≈272 mm, 32°. Ks ön ≈31 N/mm (177 lb/in), arka ≈27 N/mm (154 lb/in). c düşük/yüksek hız: ön 2797/1290, arka 2250/1038 Ns/m. RC 36/37 mm değişmedi.
- **Strok:** bump stop +20 mm, droop −25. İhtiyaç: ön ≈11.6+13.7=25 mm, arka ≈12.9+15.2=28 mm → coilover strok ≥35 mm seçilecek (eski ±15 varsayımı yetersizdi; slider +25'te 16–17 mm normal, bump stop dışı).
- **Boşluk:** arka teker–boru 34 mm kabul (≥25 mm dinamik şartıyla, ±25 mm hareket ve bump'ta tekrar bakılacak); ön 85 mm (tam kilitte kontrol edilecek).
- Açık: ayak/bacak boşluğu x=600'de yeniden ölçülecek; CV mafsalı–coilover boşluğu; ön alt pivot z=270 (boru z=250'den 20 mm dışarıda, küçük braket).

## 19.8 Ön dingil öne alma (2026-11-28 12:30) — dönüş yarıçapı kuralı ve L=2000 önerisi
**Düzeltme (19.4):** Kural (Art 47) "dairenin merkezi ile DIŞ TEKERLEK arası mesafe ≤6 m" der. Önceki "orta yarıçap 5.1 m" yanlış ölçüydü. Doğru ölçü: dış ön tekerlek temas noktası yarıçapı R = L / sin(δ_dış) (Ackermann %100, iz 1010, [Varsayım] temas noktası ölçülür; lastik dış kenarı +45 mm daha fazla verir). L=1900'de dış 18.5° → R = 6.00 m: tam sınırda, marjin yok.
**Hesap (arka dingil x=2450 sabit, ön x = 2450−L):**
| L | ön x | R=6.0 m: dış/iç | R=5.9 m: dış/iç | R=5.8 m: dış/iç | sürücü x=1500'de ön ağırlık |
|---|---|---|---|---|---|
| 1900 | 550 | 18.5/22.1° | 18.8/22.6° | 19.1/23.0° | %50 |
| 2000 | 450 | 19.5/23.3° | 19.8/23.8° | 20.2/24.3° | %48 |
| 2050 | 400 | 20.0/23.9° | 20.3/24.4° | 20.7/24.9° | %46 |
| 2100 | 350 | 20.5/24.5° | 20.9/25.0° | 21.2/25.5° | %45 |
İç teker açısı sınırı 24° ise L_max ≈2060 (R=6.0) / 2020 (R=5.9); 26° ise ≈2225/2180. Dingil mesafesi büyüdükçe daha fazla direksiyon açısı gerekir.
**Karar önerisi:** L=2000, ön dingil **x=450**, tasarım hedefi R≈5.9 m (100 mm marjin) → dış 19.8°, iç 23.8°; mekanik direksiyon stoperi 24.5° (bkz. 19.9; ilk önerilen ≥25° genişlik zarfını 1303 mm yapıyordu). L=2050 mümkün ama iç ≈24.4–24.9° ister; 2100 riskli. Kuralın "dış tekerlek" ölçüsü (temas noktası mı, lastik kenarı mı) Shell'e sorulacak [Resmî-kontrol].
**Diğer:** ön alt kol boyu değişmez (ön görünüş geometrisi x'ten bağımsız, 207 mm); burun yarı genişliği 250 çember bölgesinde (x≈axle−80 … axle+50) korunmalı, ondan öne daralabilir; çemberler x=axle−80 ve axle+50 → L=2000'de x=370 ve 500 (bacak/ayak çakışması kalkar, ayak x=600+ ise ≈100 mm boşluk artar); ön ağırlık payı düşer (batarya arkada olduğu için gerçek pay %40–45 olabilir) → ön yay/damper yeniden hesaplanacak; ön lastik ön kenarı x=200, burun ucu x=0 → önde ≈200 mm yer var, tampon/ön bulkhead kontrolü gerekir.

## 19.9 L=2000 ayrıntıları (2026-11-28 12:50)
**Art 47 aynen (Chapter I 2027, Urban Concept):** "The turning radius must be 6 m or less. The turning radius is the distance between the centre of the circle and the external wheel of the vehicle. The external wheel of the vehicle must be able to follow a 90° arc of 6 m radius in both directions." Ölçüm noktası (temas noktası / lastik kenarı / teker merkez düzlemi) yazılı DEĞİL. Prototype için Art 42 aynı ifadeyle 8 m.
**Shell'e soru (EN):** "Article 47 (Urban Concept): is the 6 m turning radius measured from the circle centre to (a) the centre of the contact patch of the outer front tyre, (b) the outermost edge of the outer front tyre/wheel, or (c) the wheel centre plane? Is compliance checked by having the outer front wheel follow a marked 6 m-radius arc, and which point of the wheel must stay on the line?"
**Lastik kenarı (+45 mm; teker ekseni daire merkezine baktığı için tam +45):** R_temas ≤ R_kenar − 45.
| L | ön x | temas 5.9 m (dış/iç) | kenar 5.9 m (dış/iç) | kenar 6.0 m (dış/iç) | kilitte toplam genişlik* (kenar 5.9) |
|---|---|---|---|---|---|
| 2000 | 450 | 19.8°/23.8° | 20.0°/24.0° | 19.6°/23.5° | 1296 mm |
| 2050 | 400 | 20.3°/24.4° | 20.5°/24.6° | 20.1°/24.1° | 1300 mm |
| 2100 | 350 | 20.9°/25.0° | 21.0°/25.2° | 20.7°/24.7° | 1305 mm |
*z_kenar = iz/2 + 250 sinδ + 45 cosδ (dönme ekseni teker merkezi, kötü durum); statik genişlik 1300 sınırına dinamik kilitte uyum gerekmez ama kaput/çamurluk kemeri bu zarfı kapatacak. Mekanik stoper **24.5°** (zarf 1299 mm). L=2000 için kenar-5.9 tanımında bile 24.0° yeter → 0.5° pay; L=2050 pay 0; L=2100 yetmez. **Öneri L=2000.**
**Ön grup (L=2000, ön dingil x=450):** çemberler x=370 ve x=500; ön coilover düzlemi x=500 (arka bacak), üst bağlantı (z=230,y=246) x=500 çemberinin enine borusunda; rot kolu/kremayer düzlemi x≈330 (çemberin 40 mm önü), y≈100 (60–140 arası kaydırılabilir), direksiyon kolu ≈100–110 mm öne bakar. Ackermann kol açısı ve rot–çember dikmesi (z=250,x=370) boşluğu DOĞRULANMADI.
**Yeniden hesap (ön %42, arka %58; fn 2.2/2.4 Hz; Kt 150 N/mm; sprung ön 38.1 kg, arka 54.8 kg; MR ön 0.57, arka 0.63):**
| | Ön | Arka |
|---|---|---|
| Statik tekerlek yükü | 443 N | 612 N |
| Kw | 7.66 N/mm | 13.60 N/mm |
| Ks | 23.6 N/mm (135 lb/in) | 34.3 N/mm (196 lb/in) |
| c (ζ0.65 / ζ0.30) | 2163 / 998 Ns/m | 2829 / 1306 Ns/m |
(Eski %52/48 değerleri: ön 30.7 N/mm, arka 27.1 N/mm — artık geçersiz.) Ağırlık payı %42 Aras beyanı/varsayımı; tartı ile değişir. Arka yay ön yaydan %45 sert çıkar; arka/ön frekans oranı 1.09 korundu. Kısa vadede ön/arka coilover parçası seçimi tartı sonrasına bırakılmalı.
**Direksiyon (3):** stoper iç 24.5° → kremayer stroku ≈ a·sin δ: kol 100 mm ≈ ±41.5 mm, 110 mm ≈ ±45.6 mm (bölüm 14.5 ile tutarlı); toplam ≈83–91 mm. Statik direksiyon torku ön yük %42'de ≈9 N·m (12 N·m·(443/548)^1.5; tasarım ≥20 N·m kalsın) → kuvvet 20 N·m/0.1 m = 200 N, pinyon r=10 mm'de 2.0 N·m (kilitten kilide ≈1.4 tur). NEMA 43 tipik tutma torku bu değerin çok üstünde (etiket teyit bekliyor [Beyan]); asıl risk hız/adım kaybı ve manuel/otonom devri (Art 32d): kodlayıcı ve güvenli duruma geçme şart. Hesap çıkış mili için; dişli kutu oranı varsa motor torku oranla bölünür.
**Ön 200 mm (4):** Kural: gövde önü ile sürücü ayakları arası ≥100 mm ezilme bölgesi (Art 25a-ii) — ayaklar x≳630 olduğundan ≈600 mm var [Gözlem, ayak konumu modelden]. Çeki kancası ön tarafta zorunlu (Art 46j, ≥30 mm ağız, sert ise gövde altında), sivri uç yarıçapı ≥50 mm (25c), iç tekerlekler sürücüden bulkhead ile ayrılacak (47d/48b): ön teker arka kenarı x=700, ayaklar x≳630 → z≈±300 dikey bulkhead gerekir (x≈200–700). 200 mm bunlara yeter; sorun aerodinamik: teker gövdenin en ön ucunda olduğu için burun geniş/küt kalır (Cd, özellikle Mileage); ADC için sorun değil. Önde sensör/kamera (LiDAR) için 200 mm sıkı.

## 19.10 Coilover alt bağlantısı ve rot kolu x (2026-11-28 13:10, Claude Code soruları)
- **Coilover alt ucu:** A-kol bacağı rotile doğru eğik olduğundan %75 noktasında bacak coilover düzleminden ön 37 mm (x=600 düzlemi, bacak x≈562), arka 68 mm (x=2360 düzlemi, bacak x≈2428) uzakta. KARAR: coilover düzlemde kalır, alt uçtan bacağa kısa braket çizilir ("Doğrulanacak"). Sebep: arka coilover bacağın üstüne (x≈2428) taşınırsa tahrik aksına (x=2450) ≈51 mm eksen mesafesi kalır, yay Ø60 + mil Ø≈30 ile ≈6 mm boşluk → çakışma riski geri gelir. Risk: 68 mm braket bacakta eğilme/burulma yükü yaratır; gerçek tasarımda tab + gusset veya A-kola ek çapraz boru gerekir; MR hesabına etkisi yok (≈cos 6–14°).
- **Rot kolu x:** kural: çember dikmesi (z=±250) eksenine ≥40 mm ön. L=1900 modelinde çember x=470 → rot/kremayer x≈430, y=100 (60–140). L=2000 modelinde çember x=370 → x≈330. Rot kolu dikmeden geçtiği noktada boşluk ≈ 40−15 (boru yarıçapı)−7 (rot yarıçapı) ≈ 18 mm; direksiyon kolu ≈100–110 mm öne bakar (rotil x = dingil x − 105 civarı). L=2000'de rotil x≈345 → rot dikme geçişinde ≈10 mm kalır: ölçülecek, <10 mm ise direksiyon kolu 95 mm. Önceki "x≈470–500" ifadesi (19.7) HATALIYDI: çember dikmesi x=470'te.
- L=2000'e geçince ön grubun tümü 100 mm öne kayar (çemberler 370/500, coilover düzlemi x=500, bacak x≈463 → fark yine 37 mm).
