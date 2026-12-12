# 13 — Üretime hazırlık değerlendirmesi (v11, 12 Aralık 2026, Hesap A)

> v10 belgesi (`13_URETIM_HAZIRLIK_v10.md`) arşivdir. **v10'daki "Süspansiyon salıncakları, rotlar: Hazır" kararı yanlıştı.** Ön rotiller direksiyona izin vermiyordu (`08` madde 5). Ayrıca ön alt salıncak v8–v10 CAD'inde fiilen yoktu (§1.2). Bu belge onların yerine geçer.
> Etiketler: [Ölçüm, CAD] B-rep · [Ölçüm, mesh] GLB üçgen ağı · [Ölçüm, FEA] katı FEA · [Hesap] · [VARSAYIM] · [Ürün].
> Hedef: 21 Ara G1'de CAD ve belgeler tutarlı, kontrollü ve dürüst olsun.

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
| **45h kütle** | sürücüsüz ≤225 kg | 165,2 kg (sandviç) / 176,3 kg (monolitik) [Hesap, `out/kutle_v11.json`] | ✓ |
| 26b kask boşluğu | ≥50 | en yakın 94 mm (bölme sacı) | ✓ |
| 28a görüş | ±90° | A direkleri her yanda 35–49° arası gölge (tek göz noktası; kural baş hareketine izin verir) | ✓ (not) |
| 46b örtme | üstten / önden-arkadan | açık nokta 0 | ✓ |
| 46d kapı | 500×800 R50 şablon | yatay, şaseye 73 mm pay | ✓ |
| **46h bagaj** | 500×400×200, dışarıdan erişim, taban ve duvar | **✗** Yukarı çıkış yolunda kabin üstü ve arka clamshell var, taban ve duvar modelde yok. Karar: `DEVIR/14` A1 | ✗ |
| 46j çeki kancası | gövde altında | ✓ | ✓ |
| 48b teker açıklığı | ≥10 mm (±25° × ±25 mm) | en kötü 14,4 mm (ön sol, kabuk) | ✓ |
| 50g lambalar | kenara ≤300 | 7–143 mm | ✓ |
| Boşta parça | ana bileşen dışı 0 | **0** (555 parça tek bileşen) [Ölçüm, mesh] | ✓ |
| Çakışma (mesh) | bilinçli temaslar hariç 0 | 79 çift; v10 ile aynı küme (koltuk alt gövdeleri, kemer–D8 sarması, porya–rulman sıkı geçme, kabuk temasları); difüzör kanatçığı çakışması kalktı. B-rep doğrulaması: §2.1 | bkz. §2.1 |
| Ön köşe birleşik tarama | 110 poz, statiğe göre artış >1 mm³ | 1 bulgu: rot başı gövdesi–porya kolu 80 mm³ (+25 mm, tam dönüş) → ara burç (`DEVIR/14` B1) | ✗ (karar) |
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
| Ön rot başı (dış) | SIKAC 10 M | 10,35° | 13° [VARSAYIM] | ✓ (pay 2,6°) |
| Ön rot iç (kremayer) | eksenel mafsal | 11,15° | ürün seçilmedi | ürün şartı ≥11,2° |
| Ön coilover gözleri | seçilmedi | 6,05° (cıvata x) / 0,54° (cıvata coilover'a dik) | — | ürün şartı (`DEVIR/14` B2) |
| Arka iç pivotlar | GE 10 E | 0,00° | 12° | ✓ |
| Arka dış rotiller | GE 10 E, cıvata x | 0,56° | 12° | ✓ |
| **Arka coilover gözleri** | seçilmedi | **17,14°** (cıvata x) / 1,36° (dik) | — | ürün şartı → **B2 önerisi** |
| Arka toe kolu dış / iç | SIKAC 10 M | 7,04° / 0,01° | 13° | ✓ |
| **Bump steer (gerçek göz konumu)** | — | ön ±0,60°, arka ±0,55° (±25 mm) | hedef ≤0,15° [VARSAYIM] | ✗ → `DEVIR/14` B1 |

## 4. Hesaplar ve FEA / FEM
| Kontrol | Sonuç | Kaynak |
|---|---|---|
| Ön rotil yükleri, 3 g çukur + 0,8 g fren (monolitik kabuklu kütle) | LBJ 2,49 kN, UBJ 0,51 kN | [Hesap] `out/fea_v11/rotil_yukleri.json` |
| M10 rotil cıvatası çift kesme / GE 10 E statik | 21 MPa / SF 16 | [Hesap] |
| **Porya v11 çatal plakaları (7075)** | 114–120 MPa → **SF ≈4,2**; genel tepe 179 MPa (rulman yuvası sabitleme kenarı) SF 2,8 | [Ölçüm, FEA] 3 mm ağ, `out/fea_v11/ozet.json` |
| **Ön alt salıncak v11 GE 10 E yuvası** | 80 MPa → **SF 4,4** | [Ölçüm, FEA] |
| **Ön alt salıncak boru / amortisör kulağı** | boru 225 MPa (SF 1,58), kulak çevresi 10–25 mm uzakta 244–257 MPa (SF ≈1,4), saplama geçişi 199 MPa (SF 1,78) | [Ölçüm, FEA] → ✗ hedef 2, `DEVIR/14` B3 |
| Şase FEM (v4) | 1 g SF 3,93 · 3 g SF 1,31 · burulma 706 N·m/° · 700 N çatı SF 1,70 | `RAPOR_sase_analiz.md`. **v11'de şase değişmedi, FEM yeniden koşulmadı.** 46h (A1) onaylanırsa yeniden koşulacak |
| Kemer bağlantısı 29d / 10 kN | SF 30 ✓ / SF 0,6 | `DEVIR/14` A2 |
| Yay frekansları (350/475 lb/in, MR 0,372/0,367) | sürüş frekansı ön 2,17 / arka 2,13 Hz (sandviç), 2,13 / 2,05 Hz (monolitik) | [Hesap] `out/kutle_v11.json` |

## 5. Kütle (v11) [Hesap, `out/kutle_v11.json`]
| Senaryo | Kabuk + camlar (kapı panelleri hariç) | Toplam (sürücülü) | Sürücüsüz | 45h | AM zeminden | Ön aks |
|---|---|---|---|---|---|---|
| Sandviç | 30,5 kg | 235,2 kg | **165,2 kg** | ✓ (pay 59,8) | 432 mm | %43,2 |
| 3 mm monolitik | 41,6 kg | 246,3 kg | **176,3 kg** | ✓ (pay 48,7) | 447 mm | %42,5 |
| (v10 tablo, geçersiz) | 20 kg | 224,4 | 154,4 | | 415 | %43,3 |
Kabuk ağırlık merkezi v11 GLB'den, yüzey alanı ağırlıklı [Ölçüm]. Kapılar 3,8 kg/adet [VARSAYIM].

## 6. Üretime hazır mı? (alt sistem bazında, dürüst karar)
| Alt sistem | Karar | Koşul / neden |
|---|---|---|
| **Şase** | **Bekle** | 46h kararı (A1) kaynaktan önce. Karar sonrası FEM yeniden. |
| **Ön süspansiyon (salıncak, rotil, porya)** | **HAYIR** | v11 ön köşe kavramı doğrulandı (mafsal açıları ✓, çatal FEA ✓). Ama: B1 rot gözü ve ara burç, B3 alt salıncak boru kesiti, coilover seçimi ve B2 göz açısı. Bunlar kapanmadan üretim çizimi verilmez. |
| **Arka süspansiyon** | **Bekle** | Mafsallar ✓. Ama B1 (bump steer ±0,55°, toe kolu iç noktası), B2 (coilover gözü 17°), coilover seçimi. Çatal–salıncak bağlantısı CAD'de bu turda düzeltildi. |
| **Göbek, jant merkezi** | Hazır | CNC paketi. Disk delik çemberi ticari disk seçilince teyit edilecek. |
| **Porya (ön)** | **HAYIR** | v11'de değişti. B1 kararıyla direksiyon kolu yeniden şekillenecek. CNC paketi güncellenmeli. |
| **Porya (arka)** | Bekle | B1 (toe kolu gözü) kararına bağlı |
| **Tahrik** | Ürün ölçüsü bekliyor | Motor PCD ölçülmeden asma plakası kesilmez |
| **Fren** | HAYIR | Ürünler seçilmedi, organizatör sorusu gönderilmedi (`pr/organizator_soru_mekik_valf_TASLAK.md`) |
| **Kabuk** | Konya'ya referans | Laminat kararı (A3) |
| **Kemer kulakları** | Kurala uygun, güçlendirme önerisi | A2 |
| **Elektronik kutuları** | HAYIR | Ürünler seçilmedi (`DEVIR/14` §D) |
| **ESP32 gaz kontrolü** | Tezgâh denemesine hazır | Derlendi, donanımda denenmedi (`elektrik/esp32_gaz_mcp4725/BAGLANTI.md`) |

## 7. Kaptanın kararı gerekenler (ayrıntı `DEVIR/14`)
1. **A1 46h bagaj:** sökülebilir boru (önerilen), taşıma ya da yer değişikliği. Şase kaynağından önce.
2. **A2 kemer kulakları:** 6 mm + takviye (önerilen) ya da çelik kulak.
3. **A3 kabuk laminatı:** sandviç (önerilen).
4. **B1 rot gözü:** TRo'ya taşı + ara burç (önerilen). Bump steer ±0,6° → ≈0.
5. **B2 coilover gözü:** cıvataları coilover eksenine dik yap (önerilen). Arka 17° → 1,4°.
6. **B3 ön alt salıncak:** Ø25×3 boru + kulak köşeleri R5 (önerilen).
7. Ürün seçimleri: coilover, fren (kaliper, disk, MC1/MC2, mekik valf), kremayer (≥±54 mm strok), BMS, menteşe/kilit/Dzus. Motor PCD ölçümü.
8. Organizatöre mekik valf sorusunun gönderilmesi (taslak hazır).
