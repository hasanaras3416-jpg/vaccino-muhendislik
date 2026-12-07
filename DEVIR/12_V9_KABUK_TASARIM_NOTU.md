# 12 — v9 kabuk tasarım notu (7 Aralık 2026)

> Amaç: v9, "güzel bir stil kabuğu" olan v8'i **muayeneden geçecek, üretilebilir ve hafif** bir gövdeye çevirir. Görünüş dili v8'den kopmaz; eksik olan mühendislik ve kural kapsamı eklenir.
> İş akışı (`09`): **önce Blender eskizi (`tasarim/gt3d/gt_kabuk_v9.py`) → kaptan onayı → tek seferde CAD (`src/gt_kabuk_cad.py`, `src/arac_v9.py`)**.
> Etiketler: [Ölçüm] [VARSAYIM] [Beyan]. Kural maddeleri: Bölüm I (2027).

## 1. v8'den aynen korunanlar (kaptan onaylı dil)
- Uzun keskin kaput, pençe farlar, Jaguar XE esinli ızgara + 5 altın çıta, köşe hava girişleri, splitter.
- Fastback çatı, alçak güverte, ducktail; oval koyu maske, tam genişlik ışık bandı, 4'er bıçaklı aslan pençeleri, altın çizgi, VACCINO yazısı.
- Ayrı arka tampon, gömme plaka, acil durdurma butonu, içeri çekilmiş valans + 4 kanatçıklı difüzör.
- Mat karbon gövde, füme cam, altın detay (#cbb98b). Ölçüler: kabuk ≈3250 × 1219 × 1210, iz 1080, dingil 2000.
- Reddedilenler listesi (`04`) geçerli.

## 2. v9'da değişen tasarım (Blender'da gösterilecek)
| # | Değişiklik | Neden |
|---|---|---|
| T1 | **A direği:** iki yanda ≈70 mm karbon direk; ön cam yandan bu direkle sınırlı. Cam artık yanlara sarılmaz | Kaptan: "kötü duruyor". v7/v8'de cam bölgesi tam genişlikti (`on_cam_bolge`, z ±900) → kapı üst ön kenarı sabit camın içinde kalıyordu, kabin üstü ile cowl arasında karbon bağ yoktu |
| T2 | **Kapı ön-üst kenarı A direğine oturur**; kapı camı direğin arkasından başlar | Kapı açılabilmeli, fitil bir çerçeveye basmalı |
| T3 | **Ön yön göstergesi** pençe farın içinde amber LED şerit; **arka:** ışık bandı = konum + fren, pençe bıçakları = sıralı sinyal + dörtlü ikaz | Madde 50a–e, 50h; 50i bütün arka yüzeyi kaplayan aydınlatmaya izin verir |
| T4 | **Ön cam sileceği** (tek kol, cowl'da park eder) | Madde 46g, 52b–c |
| T5 | **Kapı kolu**: gömme, dıştan tek hareket; içten çekme kolu. Gövdeye açma çıkartması yeri (Ek 1) | Madde 30c |

## 3. v9 CAD kapsamı (onaydan sonra, tek seferde)
**Kural uyumu**
- 45: Genişlik aynalar hariç ≤1300 (45b) — kabuk 1219 ✓, korunacak. Yükseklik ≤1300, yerden yükseklik ≥100 (kabuk alt kenarı ölçülecek, yaylanmış hâlde de).
- 46b: Üstten tekerler + süspansiyon tamamen, önden/arkadan dingil ortasına kadar örtülü → ölçüm betiği.
- 46d: Kapı açıklığı 500 × 800 şablon (R50) — CAD'de şablonla sınanacak.
- 46h: **Bagaj 500 × 400 × 200 dışarıdan kolay erişim.** v8'de arka clamshell 4 Dzus ile sökülüyor; "kolay erişim" için **bagaj kapağı** (menteşe + mandal) önerilecek.
- 46i: Dış çıkıntılarda sivri uç yok (≥R50 ya da yumuşak). Pençe bıçakları, splitter ve difüzör uçları, ayna kameraları kontrol edilecek.
- 46j: Ön çeki kancası tamamen gövde altında, açıklık ≥30 mm (v3'te var, v9 kabuğuyla yeniden kontrol).
- 28a: A direğiyle sürücü gözünden ±90° doğrudan görüş — göz noktasından ışın taraması.
- 50g: Far, fren ve konum lambalarının dış kenarı araç kenarından ≤300 mm — ölçülecek.
- IV-412d: Turuncu otonom lambası 50 m'den her yönden görünür (sensör tacı bandı).

**Üretim (Konya'ya giden paket)**
- Kalıp parçaları ayrım çizgilerinde 2–3 mm derz + 20 mm flanş.
- Kapı, kaput (ön clamshell) ve bagaj kapağı için iç takviye kabukları; menteşe ve kilit bağlantı pedleri.
- Dört iç çamurluk (liner), teker dönüş + yaylanma zarfıyla (±24,5°, ±25 mm) açıklık kontrolü.
- Lamba iç gövdeleri (far, sinyal, ışık bandı, pençeler) için LED modül cepleri.
- STEP: dış yüzey + kenar şeridi (v8 dersi, `07` madde 12); et kalınlığı katman tablosuyla ayrıca verilir.

**Kütle (Mileage)**
- [VARSAYIM] v8 kabuğu 3 mm monolitik karbonla ≈25 kg + camlar ≈7–8 kg (`11`, Y2). Kütle tablosunda 20 kg.
- **Hedef: kabuk + camlar ≤18 kg.** Öneri: büyük paneller 2 kat karbon + 3–5 mm köpük çekirdek (sandviç), menteşe/kilit/bağlantı bölgeleri 3 mm monolitik, camlar 3 mm polikarbonat (ön cam silecek nedeniyle sert kaplamalı).
- CAD'den parça parça [Ölçüm] alan ve kütle tablosu çıkarılacak (`out/kabuk_kutle_v9.json`), kütle tablosu ve ağırlık merkezi güncellenecek.

**Temizlenecek çakışmalar (v7'den kalan)** — sensör tacı–tavan, valans–difüzör, tavan dzus pedleri, ışık bandı kenarı; v9 tam montajda `cad model interference` = 0 hedefi.

## 4. Kabul ölçütleri (v9 "bitti" demek için)
1. Kaptan Blender v9 render'larını onayladı.
2. CAD v9: tam montaj çakışma 0 (bilinçli temaslar listelenmiş), boşta parça yok.
3. Yukarıdaki kural kontrollerinin her biri bir betikle ölçülmüş ve `out/` altında json olarak kayıtlı.
4. Kabuk kütle tablosu [Ölçüm] ve hedefle karşılaştırması.
5. STEP + görseller `export/vaccino_v9/`, `04` ve `00` güncellenmiş.

## 5. Kaptan kararları (7 Ara)
- **Blender v9 onaylandı** (gövde rengi A direği: "gayet gerçekçi").
- **A direği:** gövdeyle aynı mat karbon.
- **Bagaj (46h):** menteşeli kapak yok ("ince kabukta oynayan kapak amatörce"). **Aletsiz sökülen bagaj paneli:** arka cam (5 mm PC) panel olarak çıkar; 4 çeyrek tur kelebek mandal, yuvaları şasenin üst arka borularına (2150,885,±250)→(2680,722,±225) kelepçeli (`src/arac_v9.py`).
- **Pençe sinyalleri amber** yanar (sıralı sinyal + dörtlü ikaz); ışık bandı kırmızı konum + fren.

## 6. CAD v9'da yapılmayanlar (bilerek, Konya A-yüzey işine bırakıldı)
- Ayrım çizgisi **flanşları** ve kapı/kaput iç takviye kabukları (derzler 2,5 mm olarak modellendi).
- Kapı kolu → kilit bağlantı çubuğu/teli (kol ve kilit modelde var).
- Lamba iç gövdeleri / LED modül cepleri (lens parçaları var).

## 7. (eski) Kaptana açık sorular — cevaplandı, yukarıda
- A direği rengi: gövdeyle aynı mat karbon mu, parlak siyah (tavanla bütün, "yüzen tavan" etkisi) mi?
- Bagaj erişimi: ayrı bagaj kapağı mı, arka clamshell'i hızlı mandallı yapmak mı?
- Pençe bıçakları sinyalde amber mi yansın, kırmızı mı kalsın? (Şartname metni rengi belirtmiyor [Beyan: Bölüm I 50b–c metni]; teknik muayeneye sorulabilir.)
