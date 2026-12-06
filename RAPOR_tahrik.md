# Vaccino arka tahrik — motor/diferansiyel, aks milleri, mafsal yerleşimi (+ göbek değerlendirmesi)
Tarih: 1 Aralık 2026 · Girdi: Aras'ın fotoğrafları ve ölçüleri, arka süspansiyon v1 kinematiği
Etiketler: **[Ölçüm]** hesaplandı · **[Gözlem]** fotoğraftan · **[Beyan]** Aras · **[Varsayım]** doğrulanmalı

## 1. Motor + diferansiyel: elimizdeki bilgi
**Datasheet:** "Bengal Tiger / BT / Happy Motor" için üretici datasheet'i bulunamadı (İngilizce ve Çince aramalar). Aynı sınıftaki 48 V 1000 W fırçasız diferansiyel motorların satıcı verileri birbirini tutmuyor:
- motor devri 3000–4800 dev/dk
- bir ilanda redüksiyon 9,5:1 ve motor torku 2,62 N·m

Aşağıdaki bilgiler bu yüzden etiket + fotoğraf + ölçüm temellidir.

| Özellik | Değer | Kaynak |
|---|---|---|
| Gerilim / güç / devir / akım | 48 V / 1000 W / 450 dev/dk / 20 A | etiket [Gözlem; 27 Kas kaydı] |
| 450 dev/dk'nın anlamı | Büyük olasılıkla **diferansiyel çıkış devri**. 3000–4800 dev/dk motor ÷ ≈7–11 redüksiyon ≈ 450 | [Varsayım, boşta devir testi ile doğrulanacak] |
| Çıkış torku (nominal) | 1000 W ÷ 47,1 rad/s = **21,2 N·m toplam**, mil başına ≈10,6 N·m | [Ölçüm] |
| Bu devirde araç hızı | 16" teker (D≈0,50 m): **42,4 km/sa** | [Ölçüm]; Mileage için gereken 30–35 km/sa'yı karşılar |
| Motor tipi | 3 fazlı fırçasız, hall sensörlü | [Beyan] |
| Aks çıkışı | **Ø20 mm, içte kamalı yan dişli** | [Beyan] + keçe |
| Çıkış keçesi | **TC 20×42×7** (çift dudaklı, yaylı NBR; mil 20, dış 42, genişlik 7 mm) | [Gözlem: "TC 20 42 7 TOT"], standart parça |
| Yan yüzde bağlantı | Keçe çevresinde 4 dişli delik (her iki yan) | [Gözlem] (diş ve aralık ölçülecek) |
| Diferansiyel kutusu genişliği | **122 mm** (keçe yüzleri arası) | [Beyan] |
| Motor konumu | Kutunun sağ yanından **65 mm** dışarı taşıyor | [Beyan] |
| Birimdeki mekanik disk fren | **Sökülecek.** Madde 51 dört diskli hidrolik ister | karar (27 Kas) |

## 2. Diferansiyelin şasedeki yeri
- Diferansiyel çıkış ekseni = arka dingil: **x=2475, y=115** (teker merkezi yüksekliği), kutu z=0'da ortalı.
- Motor kutunun sağında z ≈ −61…−126. Aks mili motorun yanından geçer; motorun x/y ofseti ölçülünce kontrol edilecek.
- **Motoru aksın önüne (bölmeye doğru, x<2475) koyun.** Arkada çelik akü tepsisi var (x 2575–2795, z ±158); motor arkaya bakarsa aküyle çakışma riski var.
- **Bağlantı:** kutu her iki yan yüzündeki 4 dişli delikten iki adet 6 mm Al plakaya cıvatalanır. Plakalar arka süspansiyon çemberlerinin enine borularına (x=2385/2565, y=246) ve taban enine borusuna bağlanan bir kızağa kaynaklanır. Ayrıntı motor ölçüleri gelince çizilecek.
- **Dikey yer:** çember enine boruları y=246'da (alt yüzü 231). Kutu aks ekseninden yukarı en fazla **≈115 mm** çıkabilir. Taban boruları y=0'da; aşağı en fazla ≈100 mm.

## 3. Aks milleri ve mafsallar [Ölçüm]
**Varsayımlar:**
- İç mafsal merkezi diferansiyel keçe yüzünden 35 mm dışarıda (z=±96).
- Dış mafsal merkezi porya içinde, teker merkez düzleminden 55 mm içeride (z=±450).
- İkisi de kesinleşince sayılar güncellenir.

| | Diferansiyel ortada (önerilen) | Diferansiyel 30 mm sola kayık |
|---|---|---|
| Mafsal merkezleri arası, sol / sağ | **354 / 354 mm** | 324 / 384 mm |
| En büyük mafsal açısı (iç / dış) | 3,9° / 3,2° (−25 mm sarkma) | 4,3° / 3,6° |
| Boy değişimi (dalma), −25…+20 mm | **+0,6 / −1,5 mm** | +0,7 / −1,6 mm |

**Diferansiyeli ortada tutun:** iki mil aynı olur (yedek parça tek), açı ve dalma eşit kalır.

**Mafsal seçimi.** Açılar ≤4,3°, dalma ≈2 mm; normal ATV CV aksları bu iş için ağır (≈2 kg/mil).
- **Öneri (hafif): her mile iki iğne rulmanlı kardan mafsal + kayar kamalı ara parça.**
  - 4°'de hız dalgalanması %0,5'in altında; iki mafsal aynı fazda takılırsa sıfırlanır.
  - Kayar kama ±10 mm montaj ve dalma payı versin.
  - 450 dev/dk sürekli dönüşe uygun, gresörlüklü ve dönme için yapılmış mafsal seçilmeli; yalnız direksiyon için yapılan modeller uygun değil.
- **Alternatif:** küçük CV mafsal çifti (iç kayar tripod + dış sabit bilyeli). Daha ağır ama kapalı, körüklü, bakımsız.
- Her iki durumda **Madde 34f:** dönen aks ve mafsallar için muhafaza (Al sac kanal) gerekli.

**Tork ve mil:**
- Nominal mil başına 10,6 N·m.
- Tasarım yükü teker kayma sınırı: μ=1,0, statik arka teker yükü 572 N, R=0,25 m → **143 N·m**.
- Ø20 kamalı milde (kök Ø≈17) bu yük 148 MPa kayma gerilmesi demek. **42CrMo4 ıslah edilmiş çelik** gerekli (τ akma ≈350 MPa → SF ≈2,4). Mil gövdesi Ø20 dolu.
- Diferansiyel tarafındaki kama mutlaka yan dişliye uymalı. **En kolay yol:** satıcıdan bu diferansiyelin orijinal aks milini istemek. Kamalı ucu kesilip kardan çatalına geçme + pim/cıvata ile bağlanır. Islahlı mile **kaynak yapılmaz**.

## 4. Göbek fikrinin değerlendirmesi (çizim bir sonraki adım)
Gönderilen `72mm_göbek.stl`:
- tek rulman yuvası (dış Ø≈72)
- vidalı üst/alt salıncak kolları
- dolu saplı, 4 delikli dönen flanş

**Fikir doğru:** sabit porya + rulman + rulmana çakılan dönen flanş + teker flanşa. Otomobillerdeki çözüm de budur. Üç düzeltme gerekiyor:
1. **Tek sıra rulman yetmez.** Virajda teker temasında ≈1,2 kN yanal kuvvet × 0,25 m ≈ 300 N·m devirme momenti oluşur. Tek bilyeli rulman bunu taşıyamaz, boşluk yapar.
   - **Çift sıra eğik bilyeli teker rulmanı** (DAC serisi, ör. DAC35720033 = 35×72×33 veya önceki aday DAC35680037).
   - Ya da 40–50 mm aralıklı iki konik makaralı rulman.
   - 72 mm yuva ölçünüz DAC35720033'e birebir uyuyor.
2. **Ön göbek:** alt ve üst rotil (GE 10 E, poryada çatal) + direksiyon kolu ucu SIKAC 10 M rot başı (süspansiyon raporundaki noktalar). Kol ucu jantın içinde (z≈528); fren diski ve kaliper ile birlikte yerleştirilmeli. Kaliper diskin arkasında önerilir.
3. **Arka göbek:** ortadan aks geçeceği için flanş **içi delik ve kamalı** olmalı. Dış mafsalın saplaması flanşa geçer, dışarıdan somunla sıkılır. Dolu saplı flanş arkada kullanılamaz. Önde dolu sap kalabilir, ama hafiflik için ön ve arka flanşı aynı (delikli) yapmak imalatı ve yedeği kolaylaştırır.

**Bijon: "+" (4 bijon) mu, 5 bijon mu?** → **4 bijon önerisi.**
- **Yük:** köşe başına en çok ≈2,2 kN düşey + 2,1 kN yanal. 4×M12×1,5 (10.9) bunun çok üstünde taşır; 5 bijon yalnızca kütle ve işçilik ekler.
- **Jant seçeneği:** Türkiye'de 16" küçük araç jantlarında en yaygın **4×100** (ör. Clio, Egea/Linea, i20, Yaris).
- **Ama karar janta bağlı:**
  - Otomobil jantı (16" alüminyum ≈6–8 kg/adet) bizim için ağır.
  - Mileage için 16" moped/motosiklet ya da hafif özel jant daha iyi olabilir; o zaman flanş jantın kendi bağlantısına göre çizilir.
  - **Önce jant + lastik seçilmeli**; PCD, ofset ve göbek merkez çapı ondan gelir.

## 5. Ölçmeniz gerekenler (sırayla)
1. Diferansiyel kutusunun dış ölçüleri (x, y, z) ve çıkış ekseninin kutu içindeki yeri.
2. Motor gövdesi çapı, boyu ve ekseninin çıkış eksenine göre ofseti (önde/üstte kaç mm).
3. Yan yüzdeki 4 deliğin diş ölçüsü (M6/M8?) ve delik merkezleri arası.
4. Yan dişli kama diş sayısı (deliğe bakıp sayılabilir) ve kamanın derinliği. Satıcıdan orijinal aks mili istenecekse model adı yeterli.
5. **Boşta devir testi** (27 Kas planı): ≈12 V'ta çıkış devri × 4 → 48 V boşta devir. ≈450–500 çıkarsa etiket çıkış devridir.
6. Birimin kütlesi (tartıldı: 7,5 kg, aks milleri hariç) ✓.

## Kaynaklar
- Benzer motor ilanları:
  - [Duraforce 48V 1000W diferansiyel motor](https://www.duraforce.com/products/48v-1000w-brushless-differential-motor-for-atv-trike-go-kart-lawn-mower-tricycle)
  - [eBay 48V 1000W kit (450 r/min ilanı)](https://www.ebay.com.au/itm/404138512293)
  - [Amazon 48V 1000W 4800 RPM (9,5:1 ilanı)](https://www.amazon.com/clp/B0D46K125N)
- Keçe: [20×42×7 TC keçe](https://store.erietecinc.com/20x42x7tc-420-20x42x7tc.html)

---
## 6. Güncelleme 2 Aralık 2026: ölçüler, aks boyu, motor yuvası
### 6.1 Aras'ın ölçüleri [Beyan]
| Ölçü | Değer | Modeldeki anlamı |
|---|---|---|
| a | 122 mm | Diferansiyel kutusu, aks yönünde (keçe yüzleri arası) |
| f | 114 mm | Kutu derinliği (x yönü) |
| e | 98 mm | Motor gövde boyu |
| b | 68 mm | Motorun kutunun sağ yüzünden taşması |
| c | 125 mm | Motor çapı |
| Aks ağzı | 20 mm | Keçe yüzünden kamalı uca |

### 6.2 Yerleşim [Ölçüm]
- Diferansiyel çıkış ekseni = arka dingil: **x=2475, y=115, z=0'da ortalı**.
- Motor aracın **sağında** (z −129…−31), aksın **önünde** (x≈2365), aküden uzak.
  - **[Varsayım]** motor ekseni aks ekseninden 110 mm önde, aynı yükseklikte. Gerçek ofset ölçülünce güncellenecek.
- Birimin en üst noktası (motor gövdesi) ≈y 178; çember enine boruları 231'de → **≈53 mm boşluk**. En alt ≈y 53; taban boruları 15'te.

### 6.3 Aks milleri (her iki taraf aynı) [Ölçüm]
- İç mafsal merkezi **z=±96** (keçe yüzü + aks ağzı 20 mm + mafsal yarısı).
- Dış mafsal merkezi **z=±425**: porya içinde, flanşın 120 mm iç tarafında.
- **Mafsal merkezleri arası 329 mm.** Milin kesim boyu, mafsal seçilince mafsal çatal boylarından çıkarılacak.
- Sarkma/basma −25…+20 mm:
  - en büyük açı **4,2°**
  - boy değişimi **+0,6 / −1,5 mm** → kayar kama ±10 mm yeterli
- Malzeme: 42CrMo4 ıslah, Ø20. Dış uç kamalı saplama flanşın ortasından geçer, dıştan somunla sıkılır.

### 6.4 Özel motor yuvası (çizildi: `src/tahrik.py`, `export/arka_tahrik.step`)
1. **İki asma plaka** (sol/sağ):
   - 8 mm 6061-T6 (ya da 5 mm çelik), lazer kesim.
   - Kutunun iki yan yüzündeki 4 dişli deliğe cıvatalanır. **[Varsayım] 4×M8, PCD 62**; ölçülecek.
   - Keçe çevresi Ø46 boşaltılmış.
   - Üst iki köşesi çember enine borularına (x 2385 / 2565, y 246) kaynaklı kulaklara M8 ile bağlanır.
   - Plaka cıvatalı olduğu için birim sökülebilir. Kaynak yalnız kulaklarda, şase ısıl işlemsiz hesaplandığı için ek sorun yok.
2. **Motor uç desteği:** 6 mm şerit, motorun dış ucunu ön çember enine borusuna bağlar. Konsol motorun titreşimini ve tork tepkisini alır.
3. **Tork tepkisi:**
   - Gerçekçi tepe tork (≈64 N·m toplam) plaka–kulak–boru yolunda sorun değil.
   - Teorik teker kayma sınırı (143 N·m/teker) Al enine boruları zorlardı, ama bu motor o torku üretemez.
   - **Daha güçlü motora geçilirse yeniden hesaplanmalı.**

### 6.5 Hâlâ gereken ölçüler
1. Birim yüksekliği (y) ve motor ekseninin aks eksenine göre konumu (önde kaç mm, yukarıda kaç mm).
2. Yan yüzdeki 4 deliğin diş ölçüsü ve merkezler arası (çapraz iki delik arası yeterli).
3. Yan dişli kama diş sayısı (ya da satıcıdan orijinal aks mili).
4. Boşta devir testi (≈12 V'ta çıkış devri).
5. Kutunun en alt noktası (yağ tapası, cıvata başları) yerden ne kadar.

---
## 7. Detaylandırma v2 (2 Aralık 2026) — `src/tahrik_detay.py`, `src/aks_mili_v2.py`
### 7.1 Mil zinciri (her taraf)
Diferansiyel yan dişlisi → **P4 iç saplama** → **P5 iç kardan** → **P6 kayar kamalı ara mil** ⇄ **P7 kayar kovan** → **P5 dış kardan** → **P8 dış saplama** → göbek flanşı. Uçta P9 taçlı somun ve kopilya var.

| Parça | Tanım | Malzeme |
|---|---|---|
| P4 iç saplama | Orijinal aks milinden kesilir. Ø20; 30 mm diferansiyelde, 25 mm mafsalda (Ø6 pim) | orijinal |
| P5 kardan mafsal ×4 | DIN 808 tipi, **iğne yataklı**; delik 20, Ø40×104 **[katalog doğrulanacak]** | çelik |
| P6 kayar ara mil | Ø20, uzunluk 153; DIN ISO 14 **6×16×20** dış kama (90 mm) | 42CrMo4 +QT |
| P7 kayar kovan | Ø32 gövde, iç kama 6×16×20 (90 mm), Ø20 mafsal ucu; uzunluk 117 | 42CrMo4 +QT |
| P8 dış saplama | Ø20 mafsal ucu / **6×23×28** kama (120 mm, flanşta) / M20×1,5; uzunluk 172 | 42CrMo4 +QT |
| P10 körük ×4 | Kardan mafsal körüğü (toz/gres) | neopren |
| P11 muhafaza ×2 | Ters U kanal, 1 mm Al (Madde 34f). Alt taraf gövde tabanıyla kapanır | 5754-H22 |

**Yerleşim:**
- İç mafsal merkezi z=±136 (aks ağzı 20 mm [Beyan] + 3 mm boşluk).
- Dış mafsal merkezi z=±385 (flanş milinin 3 mm önü).
- Mafsallar arası **249 mm**.
- Önceki temsili modelde dış mafsal (z=425) disk taşıyıcısına giriyordu; bu turda düzeltildi.

**Kinematik** (−25…+20 mm teker hareketi):
- En büyük mafsal açısı **5.38°**.
- Boy değişimi (dalma) -1.48…+0.85 mm; kayar kamada ±10 mm pay var.
- Tek mafsalda hız dalgalanması %0.44. **İki mafsalın çatalları aynı fazda takılırsa** bu dalgalanma sıfırlanır.

**Dayanım** (42CrMo4 +QT, Rp0,2 650 MPa, akmada kayma gerilmesi ≈375 MPa):

| Kontrol | Değer |
|---|---|
| Teker kayma sınırı torku | 149.4 N·m/teker |
| Ara mil kama kökü Ø16, kayma sınırında | 185.8 MPa → **SF 2.02** |
| Aynı yer, motor tepe torkunda (32 N·m) | 39.8 MPa → yorulma SF ≈3,4 |
| Dış saplama kama kökü Ø23, kayma sınırında | 62.6 MPa |
| Kayar kama yüzey basıncı (motor tepe torku / kayma sınırı) | 6.6 / 30.8 MPa (kayarken sınır ≈20) |
| Flanş kaması, kayma sınırında | 34.7 MPa (sınır ≈100) |
| Kritik devir | 39311 dev/dk (çalışma 450) |

### 7.2 Motor yuvası
**P1 asma plaka:**
- 6061-T6, **6 mm**, lazer/su jeti kesim (DXF: `cizim/asma_plaka_sol.dxf`, `cizim/asma_plaka_sag.dxf`).
- Sağ plakada motor gövdesi için R68,5 oyuk var; ön kulak motorun üstünden dolaşıyor.
- Hafifletme boşluğunun köşeleri R4, oyuk köşeleri R6.

**P2 kulak ×4:** 5 mm Al, enine borulara kaynaklı, M8.

**P3 motor kelepçesi:** motor gövdesinde delik bilinmediği için 3 mm Al bant + 5 mm askı, ön enine boruya kaynaklı.

**FEA (sağ plaka, kritik)** — `fea/tahrik/`:

| Yük durumu | Tepe gerilme (mesnet dışı) | SF | Not |
|---|---|---|---|
| Motor tepe torku ×1,5 (96 N·m) + 3 g + 0,8 g yanal | **87 MPa** | **3,17** | %99'u ≤33 MPa, sehim 0,46 mm |
| Teker kayma sınırı (298 N·m, bilgi) | 227 MPa | 1,22 | Akma yok. **Daha güçlü motorda 8 mm plaka** |

**Şaseye etkisi** (`src/tahrik_sase_kontrol.py`, enine borular Ø30×2):

| Yük durumu | En düşük SF | Not |
|---|---|---|
| Motor tepe torku ×1,5 | **3.35** | kulak sehimi ≤0,4 mm |
| Kayma sınırı (bilgi) | 1.21 | — |

### 7.3 Kablo güzergâhı
- **Faz A/B/C:** SEM-G4 güç kenarından sağa (−z) çıkar, motorun üstünden motor ucuna gider. ≈0,25 m.
- **Akü +/−:** kutuda ayrı rakorlardan çıkar (pabuçlar kartta üst üste olduğu için rakorlar 12 mm ayrık), mil muhafazasının altından (y=28) aküye gider. ≈0,6 m.
- Sinyal kabloları ayrı güzergâhtan, bölmedeki rakordan geçer.

### 7.4 Kütle (CAD hacmi × yoğunluk)
| | kg |
|---|---|
| Yuva + kulaklar + kelepçe + muhafazalar + kablolar | 1.07 |
| Mil zinciri (iki taraf; mafsallar katalog tahmini) | **6.4** |
| Toplam (diferansiyelli motor 7,5 kg hariç) | 7.47 |

Önceki tahmin 1,8 kg'dı, araç toplamı 207,7 kg'a çıktı.

**Hafifletme seçenekleri:**
| Seçenek | Kazanç |
|---|---|
| Dış saplama Ø12 boşaltma | ≈−0,25 kg |
| Ara mil Ø8 boşaltma | ≈−0,1 kg |
| Kovan Al 7075 + çelik kama burcu | ≈−0,4 kg |
| Daha küçük mafsal (delik 16 / Ø32), motor torku izin verir; katalog torku ile | ≈−0,6 kg |
| **Toplam** | **≈1,3 kg** |

### 7.5 İmalat resimleri
`cizim/tahrik_parcalari.pdf`, 6 sayfa:
- P1 sol (A2)
- P1 sağ (A2)
- P4, P6, P7, P8 (A3)

**Resimlerin sınırları:**
- Kama profilleri ve diş açma resimde gösterilmiyor; notta norm olarak yazılı.
- Kesit görünüşü yok.

### 7.6 Hâlâ ölçülecekler (değişmedi)
1. Diferansiyel yan yüzündeki 4 deliğin diş ölçüsü ve PCD'si (şu an M8 / PCD 62 varsayım).
2. Motor ekseninin aksa göre konumu.
3. Yan dişli kama diş sayısı.
4. Boşta devir.
5. Kardan mafsal kataloğu: d=20 mafsalın tork kapasitesi ≥150 N·m statik olmalı.
