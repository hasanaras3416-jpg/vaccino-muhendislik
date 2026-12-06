# Vaccino v3.2: kapı, sürücü kartı, iç donanım, alt takım animasyonu, simülasyon modeli
Tarih: 2 Aralık 2026 · Etiketler: **[Ölçüm]** hesaplandı · **[Beyan]** ekip · **[VARSAYIM]** doğrulanmalı

## 1. Kapı: D6 kaldırıldı, D16 eklendi [Ölçüm]
**Sorun:** kabin yanındaki y=300 eşik rayı ve altındaki V çapraz (D6) kapı açıklığını kapatıyordu.

**Denenen 8 seçenek** (`src/kapi_varyant.py`, aynı FEM ve yük durumları, B paketi ile):

| Seçenek | Kütle | Burulma N·m/° (roll oranı) | 3g SF | 26d SF |
|---|---|---|---|---|
| V0 eski (D6) | — | 669 (3,45) | 1,16 | 1,31 |
| V1 D6 yok | −2,06 | 510 (2,63) | 1,23 | 1,28 |
| V2/V3 alçak eşik y=150/120 + V | −0,1 | 601/588 | **0,98 / 0,93 ✗** | 1,30 |
| **V6 D6 yok + D16 ayak yanı çaprazı** | **−1,60** | **591 (3,05)** | **1,26** | 1,29 |

**Seçilen V6.** D16 boruları: (838,0,±313) → (960,453,±422).
- Ayak bölmesinin yan yüzünü üçgenliyor ve kapının önünde kalıyor.
- Alçak eşikler 3g çukur yükünde dikmenin ortasında zayıf bir düğüm oluşturuyor; bu yüzden elendi.

**Önemli: TEMEL konfigürasyon artık zayıf.** v3.2 TEMEL burulması 385 N·m/° (roll rijitliğinin 2,1 katı).
- B paketi ile 591 N·m/° (3,25 kat).
- **D6 kalktığı için B paketi önerisi "tavsiye" olmaktan çıktı, gerekli hâle geldi.** (`out/konfig_karsilastirma.json`)

**Kapı:**
- Tabandan çatıya açılıyor; açıklık ≈970 × 920 mm (Madde 46d şablonu 500×800 rahat geçer).
- **Menteşe ekseni:** mevcut x=1150 dikmesi. Düşey ve düz olduğu için yeni kolon gerekmedi; bu dikmeye 2 menteşe kulağı kaynaklanıyor (5 mm Al, Ø8 pim, y=80 ve 480).
- **Kilit:** x=2150 dikmesinde karşılık plakası (y=300).
- **Açılma kontrolü:** kapı 0–90° arasında hiçbir şase borusuna değmiyor.

**Yan darbe (26a):** eşik kalkınca kabin yanını alttan taban rayı, önden ve arkadan dikmeler koruyor.
- **Öneri:** kapı içine, iki ucu menteşe ve kilide oturan bir darbe kirişi (Ø20×1,5 Al ya da kompozit kiriş).

## 2. Düzeltme: kask–çatı boşluğu (Madde 26b)
- **Eski tarama yalnız borulara bakıyordu.** Çatı rayları kaskın yanında kaldığı için çatı paneli hiç kontrol edilmemişti.
  - Eski varsayılan duruşta (kalça 180 mm, sırt 25°) kask çatı paneline giriyor.
- **Düzeltme:** `src/surucu_kask.py` artık çatı panelini (y≈963) de kontrol ediyor.
- **Uygun duruş: kalça ≤120 mm, sırt ≥35°.** Modeldeki duruş: kalça (1450, 110), 35°.
  - Çatıya 120 mm, boruya 152 mm, bölmeye 123 mm ✓.
- **Koltuk alçak ve yatık seçilmeli.** Koltuk seçiminde bu iki ölçü şart.

## 3. SEM-G4 motor sürücü kartı (MECHANICAL.md) — `src/surucu_karti.py`
**Kutu:**
- İç 146×106×36, dış 150×110×40 mm, 2 mm duvar (PETG ya da 2 mm Al taban).
- Kart 4× M3 dikmeyle (6 mm) tutuluyor; H2 deliği bilerek 2 mm yukarıda.

**Açıklıklar:**
- Güç kenarında 5 adet Ø12 kablo rakoru (BAT±, faz A/B/C).
- USB-C için 13×7 mm açıklık.
- Kapakta MOSFET sırası üstünde 6 havalandırma yarığı ve JST bölgesi için kablo penceresi.

**Yer (öneri):** bölme sacının **arka yüzü**, sağ yarı, dikey; kutu x 2170–2210, y 110–260, z −125…−15.
- Faz kabloları sağa, motora yaklaşık 250 mm.
- Akü yaklaşık 450 mm.
- Sinyal kabloları bölmedeki ayrı rakordan kabine gidiyor; faz hattından ayrı.
- Kartın güç kenarının önünde 30 mm kablo bükme payı var.

**Bağlantı:** 2 mm Al takviye levhası + 4× M4 perçin somun.

**Kütle:** 0,37 kg (bütçe 0,30 kg) [Beyan + tahmin].

LED ışık penceresi ve SWD erişimi kapak açılınca var; ışık borusu konumu kesin kart düzeni gelince çizilecek.

## 4. İç donanım ve kütle tablosu — `src/ic_donanim.py`, `out/kutle_tablosu.json`
**Modellenen kalemler:**
- sürücü (70 kg, segmentli)
- koltuk
- simit ve kolon
- kremayer
- pedal kutusu ve ana silindir
- fren hatları
- akü ve çelik tepsi
- BMS / kontaktör / acil durdurma
- joulemetre
- SEM-G4
- kablolar
- ADC bilgisayarı ve çatı sensörleri
- taban ve bölme sacları
- kapılar
- ışık, korna, silecek
- gövde kabuğu (yalnız kütle)

| | Değer |
|---|---|
| Toplam (sürücü dahil) | **202,8 kg** |
| Sürücüsüz | 132,8 kg |
| Ağırlık dağılımı | ön %45,1 / arka %54,9 |
| AM yerden | **411 mm** |
| Yaylanan / yaysız | 168,2 / 34,6 kg |

**Direksiyon kolonu güzergâhı:** düz kolon, simit (1130, 460) → tek kardan mafsal (420, 124).
- Mafsal açısı ≈6°.
- x=525 ve x=960 enine borularından ≥65 mm uzakta.
- Eski varsayılan hat x=960 borusuna 6 mm giriyordu; bu güzergâhla çözüldü.

**Çakışma kontrolü (tam araç, 208 parça):** kalan temasların hepsi tasarım gereği.
- kaynaklı kulaklar
- rulman / mil oturmaları
- kilit pimi
- borunun saca geçtiği yerler
- sürücünün koltuk ve simitle teması

## 5. Alt takım: animasyon ve eksikler
**Animasyon:** `export/alt_takim_animasyonu.glb`, 14 sn.
- Senaryo sırasıyla: tümsek (+20 mm), boşalma (−25 mm), iki yöne yalpa (±20 mm), tam sol ve tam sağ kilit (kremayer ±48 mm). Tekerler ve arka aks milleri baştan sona dönüyor.
- **Pozlar kinematik çözücüden geliyor**, animasyon için ayrıca uydurulmadı. Her 0,1 sn'lik karede salıncak açıları, porya dönüşü, rot boyu ve amortisör hattı hesaplanıyor.
- **Tutarlılık kontrolü** (`src/animasyon_kontrol.py`): her karede, birbirine bağlı parçaların ortak noktaları (rotiller, rot başı, amortisör gözleri, pivotlar, aks mafsalları) <0,05 mm içinde çakışıyor.
  - Tek istisna arka aksın dış ucu: 1,6 mm. Bu gerçek kayar kama dalması.
  - Bilerek bozulmuş bir dönüşümü kontrol 7 hatayla yakaladı.
- **Çakışma:** tümsek, boşalma ve tam kilit pozlarında hareketli parçalar şaseye çarpmıyor.
- Kremayer ↔ simit ilişkisi varsayım: kilitten kilide 1 tur.

**Alt takımda kalan eksikler:**
1. **Fren:**
   - kaliper ürün seçimi (şu an zarf modeli)
   - çift devreli ana silindir ve pedal kutusu (yer ayrıldı: x 495–595)
   - hat güzergâhı
   - park freni
   - fren dengesi ve pedal kuvveti hesabı
2. **Direksiyon:**
   - kremayer ürünü (strok ±48 mm, oran)
   - kolon yatak braketi (x≈960 borusu)
   - kardan mafsal
   - 24,5° stoperler
   - simit çabuk sökme
3. **Aks:** kardan mafsal + kayar kama ürünü, diferansiyel ölçüleri (bekleniyor), muhafaza (34f).
4. **Bağlantı detayları:**
   - salıncak burçları
   - kulak, çatal ve köşebent imalat çizimleri
   - coilover siparişi
   - hizalama şimleri
5. **Teknik resimler (PDF):** detaylandırma turunda üretilecek.

## 6. Simülasyon modeli — `sim/` (ayrıntı `sim/README.md`)
**Dosyalar:**
- **URDF:** ROS 2 / Gazebo için.
- **MJCF:** MuJoCo için; yay, sönüm, açık diferansiyel, direksiyon/fren aktüatörleri, IMU.
- **`arac_parametreleri.json`:** planlayıcı ve kontrolcü parametreleri.
- Meshler doğrudan CAD'den.

**Doğrulama:** `cad urdf validate` ve `cad mujoco check` temiz. MuJoCo testleri:
- oturma 0 ± 0,1 mm
- ön aks payı %45,1 (tablo ile aynı)
- dönüş yarıçapı 10,14 m (hedef 10 m)
- fren 0,86 g

**Bilinmeyenler:**
- lastik viraj rijitliği (Michelin verisi gerekli)
- aero CdA (gövde yok)
- motor tepe torku (≈64 N·m varsayım)

## Dosyalar
- **STEP:**
  - `export/sase_v32_TEMEL.step`
  - `export/sase_v32_B_PAKETI.step`
  - `export/arac_tam.step`
  - `export/semg4_kutu_modul.step`
- **Kesim listesi:** `export/kesim_listesi_v32.csv` (105 boru, 56,87 m, ≈11 adet 6 m stok boy)
- **Eski v3.1 dosyaları:** `export/eski/`
- **Görseller:** `out/montaj/`
  - `arac_ic_-130_25.png`
  - `kapi_acik.png`
  - `arac_yan.png`
  - `anim_*.png`
  - `sim_urdf.png`
