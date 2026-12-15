# 13 — Üretime hazırlık değerlendirmesi (v11, 12 Aralık 2026, Hesap A)

> v10 belgesi (`13_URETIM_HAZIRLIK_v10.md`) arşivdir. **v10'daki "Süspansiyon salıncakları, rotlar: Hazır" kararı yanlıştı.** Ön rotiller direksiyona izin vermiyordu (`08` madde 5). Ayrıca ön alt salıncak v8–v10 CAD'inde fiilen yoktu (§1.2). Bu belge onların yerine geçer.
> Etiketler: [Ölçüm, CAD] B-rep · [Ölçüm, mesh] GLB üçgen ağı · [Ölçüm, FEA] katı FEA · [Hesap] · [VARSAYIM] · [Ürün].
> Hedef: 21 Ara G1'de CAD ve belgeler tutarlı, kontrollü ve dürüst olsun.

## 0. Güncelleme (12 Ara akşam): altı kararın uygulanması
Kaptan `DEVIR/14`'teki A1–A3 ve B1–B3 önerilerinin tamamını onayladı. B3 için son seçim **Ø25×3,5** boru oldu (Ø25×3 değil). Hepsi v11 CAD'ine işlendi, zincir yeniden koşuldu. Ayrıntı ve sayılar `DEVIR/14` §F'de. Aşağıdaki tablolar bu güncellemeyle düzeltildi; eski değerler "önce" olarak duruyor.
| Karar | Yapılan | Sonuç |
|---|---|---|
| A1 46h | B066 (x 2680) iki mansonlu flanşla sökülebilir boru (`src/bagaj_46h.py`); 1 mm AL5754 bagaj kabı (taban + yan duvar) | 46h ✓ [Ölçüm, mesh]. Şase FEM sökülü/takılı: 3 g SF 1,32 / 1,31, burulma 667 / 706 N·m/° (−%5,5), çatı 700 N SF 1,68 [Hesap, `out/fem_46h.json`] |
| A2 kemer kulakları | 6 mm kulak + 3 mm takviye (`src/kemer.py`) | 10 kN: akma SF 1,02, kopma SF 1,63; kural yükü 200 N SF 51 [Hesap, `out/kemer_kulagi_v11.json`] |
| A3 laminat | Sandviç kütle senaryosu esas | Sürücüsüz 167,9 kg, 45h ✓ (pay 57,1) |
| B1 rot gözü | Göz TRo'ya taşındı + 42CrMo4 konik ara burç + rot başı küresel yuvası (ön ve arka toe) | Bump steer ±0,6° → ±0,001°; rot başı dış 10,58° (sınır 13° [VARSAYIM]) |
| B2 coilover gözü | Cıvatalar coilover eksenine dik (kulak ve üst braket döndürüldü) | Ön 0,42/0,54°, arka 1,36/1,22° (önce arka 17°) |
| B3 ön alt salıncak | Ø25×3,5 E355+N boru, kulak taban köşeleri R5 | FEA (3 g + 0,8 g): boru 155 MPa **SF 2,29 ✓**; kulak 10–25 mm 179–199 MPa SF 1,8–2,0; taban–boru geçişi 213–225 MPa SF ≈1,6 [Ölçüm, FEA, 3,9 mm ağ] |
Zincir (12 Ara akşam): 578 parça, boşta 0, şartname 46h dahil ✓, 81 mesh çiftinden B-rep'te 2 gerçek (bilinen kemer–D8 sarması). Paftalar: `VCN-v11-210/220` **Rev B (imalat)**. Ürün aday listeleri (rot başı, fren, kremayer): `DEVIR/15_URUN_ADAYLARI_v11.md` (seçim kaptanda).

## 1. v11'de ne değişti
### 1.1 Ön köşe v11 (kaptan onayı 12 Ara)
- GE 10 E küresel yatak salıncak ucundaki Ø27×20 yuvaya preslenir, M10 cıvata **kingpin yönünde** durur (v10'da x yönündeydi).
- Poryada kingpin'e dik iki plakalı C çatal (aralık 28, plaka 6) ve Ø14 ara burçlar var.
- Kinematik noktalar v10 ile aynı (`src/on_kose_v11.py`, tam araç `src/arac_v11.py`).
- Porya rot cebi, rotun yaylanma × direksiyon ızgarasındaki gerçek doğrultularıyla açıldı. İlk sürüm yalnız direksiyonu tarıyordu.

### 1.2 Bulunan ve düzeltilen CAD hatası: salıncaklar
`src/suspansiyon_cad.py`. **v8, v9 ve v10 STEP'lerinde ön alt salıncakların yalnız çatalı vardı, borular modelden düşmüştü.** Arka salıncak çatalları da salıncağa bağlı değildi.
- **Neden:** Çatal köprüsü plakalardan 2 mm ayrıktı, parça Compound olarak dönüyordu. Ayrıca içi boş boruların uçları kapanınca kapalı iç kabuk oluşuyordu. Sonraki birleştirmede salıncak siliniyordu.
- **Neden fark edilmedi:** Çakışma ve boşta parça kontrolleri eksik parçayı yakalamaz. Çatal poryaya değdiği için "bağlı" görünüyordu. 7 Ara'da v8'den üretilen VCN-v8-210 paftası da yalnız çatalı gösteriyordu ve fark edilmedi.
- **Düzeltme:** Çatal plakaları köprüye uzatıldı, borular dolu kaynaştırılıp içleri en sonda boşaltılıyor. Dört salıncak da tek katı: ön alt 141 cm³, ön üst 98, arka alt 152, arka üst 101.
- **Kalıcı ders (`07`):** Her alt sistem parçasının **hacmi ve katı sayısı** zincirde kontrol edilmeli.

### 1.3 Yeni kalıcı kontroller
| Araç | Ne ölçer |
|---|---|
| `araclar/mafsal_aci.py` → `out/mafsal_aci_v11.json` | Her küresel yatak, rot başı ve coilover gözünde gereken eğim. Yaylanma ±25 mm × tam sol…tam sağ ızgarası. Zincirin 0. adımı |
| `araclar/kose_tarama_v11.py` → `out/kose_tarama_v11.json` | Ön köşe yaylanma × direksiyon birleşik çakışması (110 poz) |
| `araclar/kutle_v11.py` → `out/kutle_v11.json` | Gerçek kabukla kütle, ağırlık merkezi, aks yükleri, 45h, yay frekansları |
| `araclar/v11_zincir.sh` | Mafsal → derleme → GLB → mesh çakışma ve boşta parça → kural → B-rep → STEP |

## 2. Kontrol tablosu (v11 tam araç, 555 parça)
| Madde | Ölçüt | Sonuç | |
|---|---|---|---|
| 45a–c boyut | L 2200–3500, G 1200–1300 (ayna hariç), H 1000–1300 | 3240 × 1222 × 1210 [Ölçüm, mesh] | ✓ |
| 45d–e | ön iz ≥1000, dingil ≥1200 | 1080 / 2000 | ✓ |
| 45f sürücü bölmesi | yükseklik ≥880, omuz ≥700 | 927 / 1179 | ✓ |
| 45g yerden yükseklik | ≥100 | 114 mm | ✓ |
| **45h kütle** | sürücüsüz ≤225 kg | 167,9 kg (sandviç) / 179,0 kg (monolitik) [Hesap, `out/kutle_v11.json`] | ✓ |
| 26b kask boşluğu | ≥50 | en yakın 94 mm (bölme sacı) | ✓ |
| 28a görüş | ±90° | A direkleri her yanda 35–49° arası gölge (tek göz noktası; kural baş hareketine izin verir) | ✓ (not) |
| 46b örtme | üstten / önden-arkadan | açık nokta 0 | ✓ |
| 46d kapı | 500×800 R50 şablon | yatay, şaseye 73 mm pay | ✓ |
| **46h bagaj** | 500×400×200, dışarıdan erişim, taban ve duvar | x 2265–2765, y 320–720, z ±100; B066 sökülünce yukarı çıkış açık; 1 mm bagaj kabı taban + yan duvar (A1). Önce ✗ | ✓ |
| 46j çeki kancası | gövde altında | ✓ | ✓ |
| 48b teker açıklığı | ≥10 mm (±25° × ±25 mm) | en kötü 14,4 mm (ön sol, kabuk) | ✓ |
| 50g lambalar | kenara ≤300 | 7–143 mm | ✓ |
| Boşta parça | ana bileşen dışı 0 | **0** (555 parça tek bileşen) [Ölçüm, mesh] | ✓ |
| Çakışma (mesh) | bilinçli temaslar hariç 0 | 79 çift; v10 ile aynı küme (koltuk alt gövdeleri, kemer–D8 sarması, porya–rulman sıkı geçme, kabuk temasları); difüzör kanatçığı çakışması kalktı. B-rep doğrulaması: §2.1 | bkz. §2.1 |
| Ön köşe birleşik tarama | 110 poz, statiğe göre artış >1 mm³ | B1 sonrası: yalnız ara burç ↔ rot 1,1 mm³ (−25 mm, −23,8°; model artığı). Önce 80 mm³ | ✓ |
| Mafsal açıları | ürün sınırı | §3 | ✓ / ürün şartı |

### 2.1 B-rep doğrulama ve STEP
Zincir 15:59'da bitti.
- **B-rep [Ölçüm, CAD]:** 79 mesh çiftinden 2'si gerçek çakışma: omuz kemeri sol/sağ ↔ `B102_D8` 192 mm³ (kemerin omuz borusuna sarılması; v10'da da aynı, bilinçli). v10'daki difüzör kanatçığı ↔ arka panel çakışmaları v11'de yok. `out/cakisma_brep_v11.json`.
- **STEP:** `export/vaccino_v11/Vaccino_v11_STEP.zip` (88,5 MB, 10 dosya, 390 MB açılmış), notlar `export/vaccino_v11/OKU_BENI.md`. Tek birleşik dosya üretilmedi.
- **Paftalar:** `rapor/plan/cizim/VCN-v11-000_genel.pdf`, `VCN-v11-210_alt_salincak_v11_on_sol.pdf`, `VCN-v11-220_ust_salincak_v11_on_sol.pdf` (ön yayın; B3 kararından önce imalata verilmez).

## 3. Mafsal açısı tablosu [Hesap, `out/mafsal_aci_v11.json`]
Yaylanma −25…+25 mm (2,5 mm adım) × kremayer −54,2…+47,6 mm (tam dönüş ±23,6°, iki yön).

| Mafsal | Ürün | Gereken en büyük eğim | Sınır | Sonuç |
|---|---|---|---|---|
| Ön iç pivotlar (alt/üst) | GE 10 E, cıvata x | 0,00° | 12° | ✓ |
| **Ön dış rotil alt (v11)** | GE 10 E, cıvata kingpin | **5,77°** | 12° | ✓ |
| **Ön dış rotil üst (v11)** | GE 10 E, cıvata kingpin | **6,76°** | 12° | ✓ |
| (v10 ön dış rotil, karşılaştırma) | GE 10 E, cıvata x | 24,54° | 12° | ✗ (artık kullanılmıyor) |
| Ön rot başı (dış, B1 sonrası) | SKF SIKAC 10 M (14 Ara seçildi) | **8,08°** (15 Ara, Kaz iç mafsalı; önce 11,0°) | 13° [VARSAYIM, katalogdan teyit açık] | ✓ (pay 4,9°) |
| Ön rot iç (Kaz çatalı + 1/4" rot başı) | çatal pimi dikey | 14,13° toplam (yatayı pimde serbest; rot başına düşey ≈10°) | rot başı ürünü seçilmedi | ürün şartı ≥ ±10,1° düşey |
| Ön coilover gözleri | seçilmedi | B2 sonrası 0,42 / 0,54° (cıvata coilover'a dik; önce x yönünde 6,05°) | — | ✓ |
| Arka iç pivotlar | GE 10 E | 0,00° | 12° | ✓ |
| Arka dış rotiller | GE 10 E, cıvata x | 0,56° | 12° | ✓ |
| **Arka coilover gözleri** | seçilmedi | B2 sonrası 1,36 / 1,22° (önce 17,14°) | — | ✓ |
| Arka toe kolu dış / iç | SIKAC 10 M sınıfı | 8,06° / 0,01° (B1 sonrası) | 13° | ✓ |
| **Bump steer (gerçek göz konumu)** | — | **15 Ara (Kaz iç mafsalı): ön ±0,239°** (B1 sonrası ±0,05°); arka ±0,001° | hedef ≤0,15° [VARSAYIM] | ön: kaptan kararıyla kabul (≤0,25) |

## 4. Hesaplar ve FEA / FEM
| Kontrol | Sonuç | Kaynak |
|---|---|---|
| Ön rotil yükleri, 3 g çukur + 0,8 g fren (monolitik kabuklu kütle) | LBJ 2,49 kN, UBJ 0,51 kN | [Hesap] `out/fea_v11/rotil_yukleri.json` |
| M10 rotil cıvatası çift kesme / GE 10 E statik | 21 MPa / SF 16 | [Hesap] |
| **Porya v11 çatal plakaları (7075)** | 114–120 MPa → **SF ≈4,2**; genel tepe 179 MPa (rulman yuvası sabitleme kenarı) SF 2,8 | [Ölçüm, FEA] 3 mm ağ, `out/fea_v11/ozet.json` |
| **Ön alt salıncak v11 GE 10 E yuvası** | 80 MPa → **SF 4,4** | [Ölçüm, FEA] |
| **Ön alt salıncak boru / amortisör kulağı** | **B3 Ø25×3,5:** boru 155 MPa SF 2,29 ✓; kulak 179–199 MPa SF 1,8–2,0; taban–boru geçişi SF ≈1,6 (önce Ø25×2,5: boru SF 1,58, kulak ≈1,4) | [Ölçüm, FEA] `out/fea_v11/ozet.json` |
| Şase FEM (v4) | 1 g SF 3,93 · 3 g SF 1,31 · burulma 706 N·m/° · 700 N çatı SF 1,70 | A1 sonrası yeniden koşuldu: B066 sökülü 3 g SF 1,32, burulma 667 N·m/° [Hesap, `out/fem_46h.json`] |
| Kemer bağlantısı 29d / 10 kN | A2 sonrası: kural yükü SF 51 ✓ / 10 kN akma SF 1,02, kopma SF 1,63 (önce SF 0,6) | `out/kemer_kulagi_v11.json` |
| Yay frekansları (350/475 lb/in, MR 0,372/0,367) | sürüş frekansı ön 2,17 / arka 2,13 Hz (sandviç), 2,13 / 2,05 Hz (monolitik) | [Hesap] `out/kutle_v11.json` |

## 5. Kütle (v11) [Hesap, `out/kutle_v11.json`]
| Senaryo | Kabuk + camlar (kapı panelleri hariç) | Toplam (sürücülü) | Sürücüsüz | 45h | AM zeminden | Ön aks |
|---|---|---|---|---|---|---|
| Sandviç | 30,5 kg | 237,9 kg | **167,9 kg** | ✓ (pay 57,1) | 433 mm | %42,9 |
| 3 mm monolitik | 41,6 kg | 249,0 kg | **179,0 kg** | ✓ (pay 46,0) | 448 mm | %42,3 |
| (v10 tablo, geçersiz) | 20 kg | 224,4 | 154,4 | | 415 | %43,3 |
Kabuk ağırlık merkezi v11 GLB'den, yüzey alanı ağırlıklı [Ölçüm]. Kapılar 3,8 kg/adet [VARSAYIM].

## 6. Üretime hazır mı? (alt sistem bazında, dürüst karar; 12 Ara akşam güncel)
| Alt sistem | Karar | Koşul / neden |
|---|---|---|
| **Şase** | **Kaynağa hazır (46h dahil)** | A1 uygulandı, FEM yeniden koşuldu (sökülü 3 g SF 1,32). Kesim ek listesi `export/kesim_46h_ek.csv`. VCN-v8-100 paftası 46h flanşlarını göstermiyor, kaynak öncesi güncellenmeli |
| **Ön alt / üst salıncak** | **Evet (Rev B)** | `VCN-v11-210/220` Rev B. Taban–boru geçişi SF ≈1,6 (yerel, kaynak dikişiyle birlikte değerlendirilmeli) |
| **Arka süspansiyon** | Bekle | B1/B2 uygulandı. Coilover ve rot başı ürünü seçilmedi |
| **Göbek, jant merkezi** | Hazır | CNC paketi. Disk delik çemberi ticari disk seçilince teyit |
| **Porya (ön)** | Çizim hazır (Rev C) | CNC paketi v11 porya + B1 + Kaz kolu (13 Ara). Rot başı ürünü seçilmeden rot deliği/burç teyidi bekliyor |
| **Porya (arka)** | Çizim hazır (Rev C) | B1 toe çatalı CNC paketinde |
| **Direksiyon kremayeri** | **Seçildi: Kaz** (13 Ara) | Porya kolu 113,9 mm, R 5,66 m ✓, tarama temiz. Sipariş öncesi uç mafsal ≥16,7° teyidi (`DEVIR/15` §3, `DEVIR/16`) |
| **Tahrik** | Ürün ölçüsü bekliyor | Motor PCD ölçülmeden asma plakası kesilmez |
| **Fren** | KISMEN | 14 Ara ürünler onaylandı: PS-1 1,12" ×4 (dördü aynı çap), disk Ø160×4,8, 260-14957 ×2; porya kulağı Rev D, arka devrede Wilwood 260-8419 oransal valf (175 psi: ilk kilit ön 0,867 g), pedal 5,5:1, 0,8 g'de ön 47,5 / arka 27,3 bar, ayak ≈335 N, `out/fren_v11.json`. Kalan: disk delik çemberi (ticari disk), MC2 aktüatörü (≈1,84 kN), valf eğrisi ve pist ayarı ve mekik valf (organizatör sorusu taslak), sipariş |
| **Kabuk** | Konya'ya referans | Sandviç (A3) |
| **Kemer kulakları** | Evet (A2) | Bacak kulağı koltuk alt çerçevesiyle mesh'te 5930 mm³ çakışıyor: koltuk ürünü/montajı belli olunca konum teyit edilecek |
| **Elektronik kutuları** | HAYIR | Ürünler seçilmedi (`DEVIR/14` §D) |
| **ESP32 gaz kontrolü** | Tezgâh denemesine hazır | Derlendi, donanımda denenmedi |

## 7. Kaptanın kararı gerekenler
1. Ürün seçimleri (aday listesi `DEVIR/15`): rot başı, fren seti (kaliper, disk kalınlığı, iki tandem MC), kremayer (R47 için strok sorunu: özel kremayer ya da hardpoint değişikliği).
2. Coilover, BMS, menteşe/kilit/Dzus; motor PCD ölçümü.
3. Organizatöre mekik valf sorusu (taslak hazır, gönderilmedi).
