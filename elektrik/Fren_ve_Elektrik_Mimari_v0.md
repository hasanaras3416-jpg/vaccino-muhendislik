# Vaccino 26/27: fren sistemi ve elektrik mimarisi v0 (3 Aralık 2026)

Kaynak: Shell Eco-marathon 2027 Resmî Kuralları, Bölüm I ve Bölüm IV (yüklediğin Türkçe PDF'ler). Hesaplar `elektrik/hesap_fren_aku.py` içinde, sonuçları `out/elektrik_fren_hesap.json` dosyasında. Ekler: `mimari_v0.pdf`, `fren_v0.pdf`.

## 1. Fren

### 1.1 Kurallar
- **51a:** 4 diskli hidrolik sistem ve tek pedal (yüzey alanı en az 2500 mm²).
- **51b:** Pedal ana silindirleri doğrudan ya da rijit mekanik bağlantıyla çalıştırmalı. Tel veya kablo kullanılamaz.
- **51c:** Piyasada satılan disk, kaliper ve ana silindir kullanılmalı; disk en az 3 mm. Bisiklet freni yasak.
- **51d–e:** Ön/arka bağımsız ya da çapraz (X) düzen. Tek ana silindir ancak çift devreli olursa kullanılabilir; en fazla iki ana silindir.
- **51f–g:** Park freni zorunlu. Ana fren aracı %20 eğimde durdurmalı.
- **Önsöz:** Elektronik kumandalı fren (brake-by-wire) yarışmaya "ileride dâhil edilecek", yani 2027'de izinli değil.
- **IV-412c:** Emniyet sürücüsü frene bastığı anda otonom mod kapanmalı. Bu yüzden pedalda bir algılayıcı (potansiyometre ya da basınç sensörü) şart.

### 1.2 Fikrin değerlendirmesi: ABS pompası ile elektrikli fren
- **Yalnızca pompayla frenleme kurala aykırı.** Pedalın ana silindiri rijit bağlantıyla doğrudan sıkması şart (51b), ve fren aynı zamanda brake-by-wire sayılır.
- **ABS modülü tek başına basınç üretmez.** Motosiklet ve otomobil ABS'leri yalnızca sürücünün oluşturduğu basıncı düşürür ya da tutar. Aktif basınç üretmek için ESP tipi ünite gerekir. ESP:
  - yaklaşık 1,5–2 kg ağırlığında,
  - 12 V'ta 20–30 A tepe akım çeker,
  - kapalı CAN protokolü ve vana kontrolü gerektirir,
  - hidrolik hatta ana silindirle seri girdiği için teknik kontrolde "fren hattına müdahale" olarak sorgulanabilir.

**Önerim: pedalı çeken elektrikli aktüatör.** Formula Student otonom takımlarının yaygın çözümü.
- **Pedal tarafı:** pedal, tek tandem ana silindiri rijit itme çubuğuyla sürer. Bu her zaman çalışır ve 51b karşılanır.
- **Aktüatör:** 12 V lineer aktüatör pedala ayrı bir çekme bağlantısıyla bağlanır. Enerjisizken serbest kalır, yani arıza ya da acil durdurmada pedal yalnız sürücünün kontrolündedir.
- **Kumanda:** STM32 #2 aktüatörü sürer. Geri besleme olarak pedal potansiyometresi ve hat basınç sensörü (0–100 bar) kullanılır.
- **Kazanç:** ABS/ESP'ye göre daha hafif (yaklaşık 0,6–1 kg), ucuz ve hidroliğe hiç dokunmuyor.

### 1.3 Boyutlandırma
> **14 Ara güncellemesi:** ürünler seçildi (Wilwood PS-1, Ø160×4,8 disk, Wilwood 260-14957 7/8" tandem ×2). Güncel hesap `elektrik/hesap_fren_v11.py` → `out/fren_v11.json`: dört kaliper 1,12" (kaptan kararı: dördü aynı çap), pedal oranı 5,5:1, 0,8 g'de hat 37,4 bar, MC itmesi 1450 N, ayak ≈264 N; ilk kilit arka 0,74 g (μ lastik 0,9 [VARSAYIM]). **14 Ara akşam:** arka devreye Wilwood 260-8419 ayarlı oransal valf eklendi (175 psi başlangıç ayarı): ilk kilit ön 0,867 g, 0,8 g'de ön 47,5 / arka 27,3 bar, ayak ≈335 N (`DEVIR/15` §2). Aşağıdaki tablo v0 (5/8", 4:1) kaydıdır.

Varsayımlar ([VARSAYIM]): balata μ = 0,40, karşılıklı 2 pistonlu Ø25 kaliper, 5/8" tandem ana silindir, pedal oranı 4:1.

| Büyüklük | Değer |
|---|---|
| Tasarım yavaşlaması | 0,8 g (ön aks dinamik payı %59) |
| Toplam fren torku | 473 N·m (ön teker başına 140, arka 96) |
| Hat basıncı | ön ≈ 53 bar, arka ≈ 36 bar |
| Ana silindir itmesi / pedal ayak kuvveti | 1039 N / ≈ 260 N |
| Otonom aktüatör pedal kuvveti | 0,3 g için ≈ 100 N, 0,8 g için ≈ 260 N → 300 N'luk aktüatör yeter |
| Park freni (%20 eğim) | toplam 116 N·m (kolay) |
| Disk | Ø160 × 3,5 mm (≥3 mm ✓) |

**Devre:** ön ve arka bağımsız (tandem ana silindirin iki devresi), ortak bir dağıtım noktası. Ön ve arka devrede farklı basınç gerektiği için denge iki yoldan sağlanabilir:
- ön ve arka kaliperde farklı piston çapı, ya da
- ayarlı oransal valf.

**Kaliper:** go-kart ya da küçük motosiklet tipi, 3–4 mm diske uygun bir ticari kaliper seçilmeli. Bisiklet kaliperi yasak.

## 2. Akü

### 2.1 15s3p kurala uymuyor
Madde 57a araçta azami gerilimi tasarım gereği 60 V ile sınırlıyor. Li-ion 15s tam dolu 63,0 V eder.
- **14s3p:** 58,8 V maksimum, motorun 48 V anma değerine de uygun.
- **Alternatif:** 15s LiFePO₄ (54 V). Ama Wh başına daha ağır.

| Dizilim (14s) | Hücre [VARSAYIM tipik] | Wh | Paket kütlesi* |
|---|---|---|---|
| 14s3p | 18650 3,5 Ah | 529 | ≈ 3,6 kg |
| 14s3p | 21700 5,0 Ah | 756 | ≈ 4,7 kg |
| 14s4p | 21700 4,0 Ah (yüksek akım) | 806 | ≈ 5,9 kg |
| 14s4p | 21700 5,0 Ah | 1008 | ✗ 1000 Wh sınırını aşıyor (57d-iv) |

\*Paket kütlesi: hücreler + %25 bağlantı/tutucu/kablo + BMS (metal kasa ≈0,45 kg) + kutu (≈0,6 kg). Zorunlu kesintisiz çelik tepsi (57d-vi, yaklaşık 1,5 kg) hariç. Senin 10 kg tahminin tepsi dahil bile yüksek görünüyor; gerçekçi toplam yaklaşık 5–7,5 kg. Hücre fotoğrafı/modeli gelince kesinleştiririm (bu mesajda fotoğraflar gelmedi).

### 2.2 Paket kuralları
- **Tek paket, yalnızca bir (+) ve bir (−) çıkış (57a-i):** BMS paketin içinde olmalı. Paketten başka hiçbir kablo çıkmamalı; BMS'in CAN/UART haberleşme kablosu bile. BMS verisi araca alınacaksa bunu kontrol görevlisine önceden sormalıyız.
- **BMS (57d-i, 66c):** hücre düzeyinde aşırı gerilim, aşırı deşarj ve aşırı akımda aküyü kendiliğinden (operatör müdahalesi olmadan) ayırmalı. Şarjda hücre dengeleme yapmalı.
- **Ana sigorta (57e):** (+) uca en fazla 300 mm mesafede olmalı. Otomatik yeniden kapanan devre kesiciye izin yok.
- **Yalıtım (57f):** (+) ve (−) iletkenler şasiden yalıtılmalı.
- **Muhafaza (57j):** tüm elektrik kutuları saydam ya da saydam kapaklı olmalı.

## 3. Elektrik mimarisi (`mimari_v0.pdf`)

- **Aksesuar aküsü yok (57b-ii).** Bilgisayar, sensörler, STM32'ler, aktüatörler ve lambalar dahil her şey çekiş aküsünden beslenir ve joulemetreden geçer (56d). Tahrik dışı tüketim de verimlilik sonucuna sayılır.
- **Güç zinciri:** akü (BMS içeride) → ana sigorta → acil durdurma kontaktörü → joulemetre → sigortalı 48 V dağıtım barası.
  - **Kontaktör (37e):** normalde açık tip. Bobini iç acil durdurma, dış acil durdurma ve dead-man anahtarından oluşan seri döngüden beslenir. Araya mantık devresi konamaz; döngü açılırsa kontaktör bırakır.
  - **Baradan çıkışlar:**
    - SEM-G4 motor sürücü,
    - 48 V direksiyon step sürücüsü,
    - DC-DC 48→12 V (yaklaşık 300 W),
    - DC-DC 48→19 V (Jetson).
  - **Korna (31d, 56c-iii):** kontaktörden önce, ayrı sigortalı hattan beslenebilir; acil durdurmadan sonra da çalışabilir (37j).
- **DC-DC'lerin yeri:** senin önerin DC-DC'lerin sürücüden beslenmesiydi. Ben bunları sürücü çıkışına değil, joulemetre sonrasındaki 48 V barasına paralel bağlamayı öneriyorum. Böylece sürücü arızası bilgisayarı kapatmaz, ve sürücünün giriş kondansatörü dalgalanmasından da etkilenmezler.
- **Direksiyon:** mekanik kolon korunur. NEMA 34 step motor kolona kayış ve elektromanyetik kavramayla bağlanır; kavrama enerjisizken açıktır. Arıza ya da acil durdurmada direksiyon tamamen elle kullanılır (32d-iii, iv).
- **STM32 görevleri:**
  - **#1 Gaz:** gaz pedalı potansiyometresi → CAN üzerinden SEM-G4 sürücüye.
  - **#2 Fren:** pedal potansiyometresi ve basınç sensörü okur, aktüatörü sürer, otonom modu kapatır (412c).
  - **#3 Direksiyon:** enkoder okur, step motora komut verir.
  - Hepsi Jetson ile ortak CAN hattında.
- **Otonom mod (IV-412):**
  - İki el emniyet düzeneği; direksiyon simidinin üstünde olmamalı (412f).
  - Turuncu ADC lambası yalnızca bilgisayar (ICS) tarafından yakılır (412d).
  - Organizatörler için normalde açık "otonom durum" rölesi (412e).

### 3.1 Güç bütçesi (ortalama, 25 km/sa seyir)

| Yük | Ortalama / tepe (W) |
|---|---|
| Motor + SEM-G4 sürücü | 230 / 1500 |
| Jetson AGX Orin 64 GB | 40 / 60 |
| i7 + RTX 5060 (alternatif) | 220 / 400 |
| Hesai JT128 | ≈12 / 15 [VARSAYIM] |
| ZED 2i | 2 |
| 3× STM32 | 1,5 / 3 |
| Direksiyon step | 10 / 150 |
| Fren aktüatörü | 2 / 120 |
| Lambalar + ADC lambası | 12 / 20 |

Toplam ortalama: Orin ile ≈ 310 W, i7 + RTX ile ≈ 490 W.

**Bilgisayar önerisi: Jetson AGX Orin 64 GB.** i7 + RTX 5060 sürekli yaklaşık 180 W fazla çekiyor; verimlilik puanını ve aküyü doğrudan yiyor. Orin'de yerleşik CAN var, 9–20 V girişli, sarsıntıya dayanıklı.

## 4. Senden gerekenler
1. Hücre ve BMS fotoğrafları ya da modelleri (bu mesajda gelmedi), ve 14s'e geçiş kararı.
2. STM32 modeli (F4 mü, G4 mü?) ve SEM-G4 sürücüsünün giriş/çıkış ve konnektör listesi. Diğer sohbete buradan erişemiyorum; özetini yapıştırırsan yeterli.
3. Kaliper ve ana silindir için tercih ya da bütçe. Go-kart tipi kaliper öneririm.
4. Hesai JT128 ve step sürücüsünün gerçek besleme verileri.

**Sonraki adım:**
- **Fren tarafında:** pedal kutusu, ana silindir, aktüatör, park mandalı ve fren hatlarının CAD'i.
- **Elektrik tarafında:** bileşenlerin şasedeki ölçülü yerleşimi, ardından kablo güzergâhları ve kablo demeti.

---
## v1 güncellemesi (3 Aralık 2026, akşam)

### Akü: hücre HDA Power 32700, 6000 mAh → 15s3p kurala uygun (v0'daki "15s uymuyor" sonucu düzeltildi)
32700 boyutunda 6 Ah hücreler büyük olasılıkla **LiFePO₄** kimyasında (3,2 V nominal, 3,65 V maksimum). [VARSAYIM] Bunu teyit etmenin yolu: dolu ve dinlenmiş bir hücre LFP ise yaklaşık 3,3–3,4 V, NMC ise 4,0–4,2 V gösterir.

| | LiFePO₄ 15s3p |
|---|---|
| Maksimum gerilim | 54,75 V (≤60 V ✓, 57a) |
| Nominal gerilim / kapasite | 48 V / 18 Ah, 864 Wh (≤1000 Wh ✓) |
| Hücre kütlesi (45 × 140–150 g) | 6,3–6,8 kg |
| Paket (bağlantı + BMS metal kasa + saydam kapaklı kutu) | ≈ 8,2–8,7 kg |
| Kesintisiz çelik tepsiyle | ≈ 9,6–10 kg (senin 10 kg tahminin doğru) |

**Yerleşim:** şasedeki akü alanı x 2575–2795, z ±158, y 15–105 (yaklaşık 22 × 31,6 × 9 cm). Dış ölçüleri senin tablona göre:
- **9 × 5 düzen:** 31,6 × 22 × 9 cm, mevcut alana tam oturuyor.
- **15 × 3 düzen:** 52 cm boyuyla bu alana sığmıyor.

**BMS:** LFP için ayarlı olmalı (hücre aşırı gerilim yaklaşık 3,65 V, eksik gerilim yaklaşık 2,5 V).

### STM32F103CBT6 notları
- 72 MHz, 128 KB flash, bxCAN var.
- Karta harici bir 3,3 V CAN alıcı-vericisi (ör. SN65HVD230) gerekir.
- F103'te CAN ve USB aynı anda kullanılamaz (ortak SRAM). Programlama ve hata ayıklama SWD üzerinden yapılmalı.
- 12 V'tan 5 V'a, kartta 3,3 V regülatör var.

### Fren v1: iki hat mekik valflerle birleşir (`fren_v1.pdf`)
Pedal tandem ana silindiri ve motorlu ikinci tandem ana silindir ayrı hortumlarla gelir. Her devrede (ön ve arka) birer **mekik valfte (shuttle valve)** birleşir. Mekik valf, iki girişten hangisinin basıncı yüksekse onu kalipere geçirir, diğerini kapatır.
- **Kural uyumu:**
  - **51b:** pedal kendi ana silindirini rijit bağlantıyla sürüyor ✓.
  - **51e:** en fazla iki ana silindir; burada pedal ve motor olmak üzere iki tane ✓.
  - **51d:** ön ve arka devre bağımsız ✓.
  - **412c:** sürücü motorun ürettiğinden daha sert basarsa kendi basıncı geçer. Pedal hattındaki basınç sensörü bunu algılayıp otonom modu kapatır.
- **Neden ABS pompası değil, motorlu ana silindir:** ABS veya ESP pompası yalnızca vana bloğuyla birlikte kontrollü basınç üretir; ünite yaklaşık 2 kg, 20–30 A çekiyor ve kapalı bir protokolle sürülüyor. Motorlu ana silindir 12 V küçük bir DC motor ve vidalı milden oluşuyor:
  - 53 bar için yaklaşık 1 kN itme ve 0,4 N·m tork yeter,
  - yaklaşık 1 kg,
  - STM32 #2 ile basınç sensörü üzerinden kapalı döngü sürülür.
- **Dikkat:**
  1. Mekik valf fren sınıfı olmalı (DOT 4 uyumlu, ≥100 bar). Takılırsa pedal hattını kesme riski taşır; ticari, belgeli ürün seçilmeli.
  2. Bu düzen "brake-by-wire" gibi algılanabilir; önsöz brake-by-wire'ın 2027'de henüz yarışmaya dâhil olmadığını söylüyor. **Organizatöre yazılı olarak teknik soru olarak sorulmalı ve onay alınmalı.** Teknik kontrol için hidrolik devre şeması zaten isteniyor (Bölüm I, belgeler).
