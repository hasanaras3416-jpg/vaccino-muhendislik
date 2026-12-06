# Vaccino süspansiyon v1 — çift salıncak geometrisi, ayarlar, coilover seçimi
Tarih: 1 Aralık 2026 · Şase: v3.1 (L=2000, iz 1010/1010) · Yöntem: 3B kinematik (Python), salıncak çerçeve FEM, çakışma taraması, CAD
Etiketler: **[Ölçüm]** hesaplandı · **[Ürün]** dağıtıcı/üretici verisi · **[Varsayım]** doğrulanmalı


> **Revizyon 2 Aralık 2026 — pivotlar 10 mm dışarı (z 272 → 282).**
> - Neden: tam montaj çakışma kontrolünde salıncak pivot yuvaları (Ø30) şase borularına giriyordu (pivot boru ekseninden yalnız 22 mm dışarıdaydı).
> - Yapılan: tüm zincir yeniden koşuldu (kinematik → yükler/yaylar → çakışma → porya FEA → göbek çakışma).
> - Yeni değerler [Ölçüm]:
>   - salıncak boyları 195 / 165 mm
>   - roll merkezi 49 mm
>   - hareket oranı ön/arka 0,403 / 0,389
>   - yaylar 300 / 450 lb/in, 2,19 / 2,36 Hz
>   - salıncak SF 1,97
>   - salıncak–şase boşluğu ≥28 mm
>   - porya SF 3,39 / 4,55 / 17,8
>   - göbek çakışma en az 6,3 mm
>   - bump steer ≈0
> - Salıncak dış uçları **çatal + M10 cıvata** (porya gözünde GE 10 E). Ön rot başı porya direksiyon kolunun altında.
> - Bölüm 3–6'daki eski sayılar 272 mm pivot içindir; değişen değerler yukarıdakilerdir.

## 0. Özet
- Ön ve arka **aynı köşe geometrisi**: alt salıncak 205 mm, üst salıncak 175 mm; salıncaklar, rotiller ve mafsallar ön–arka ortak.
- **Ayarlar:**
  - kaster 4°, KPI 7,15°, scrub +9,2 mm, mekanik iz 15,5 mm
  - statik kamber ön −0,3° / arka 0°, toe 0 ± 0,1°
  - roll merkezi 40 mm
  - kamber kazancı −0,64° / +20 mm tümsek
  - bump steer ≈0 (<0,001°)
  - Ackermann %61
- **Coilover:** DNM Burner RCP2S 190×51 mm × 4. **Yay ön 300 lb/in, arka 450 lb/in** (doğal frekans 2,28 / 2,41 Hz). Daha kaliteli alternatif: Cane Creek Kitsuma Coil 210×55 + VALT yaylar (bölüm 4).
- **Salıncak boruları:** alt Ø25×2,5 + ara bağ Ø20×2; üst Ø20×2. Malzeme E355+N dikişsiz çelik. 3g çukurda en düşük SF 1,98.
- **Mafsallar:** SKF GE 10 E küresel yatak (salıncak uçları), SKF SIKAC 10 M rot başı (rot/toe kolu). En kötü yükte statik SF ≥2,6.
- Tüm hareket ve direksiyon aralığında çakışma yok. En dar boşluk 4,9 mm: amortisör yayı ↔ çember dikmesi, Ø60 yay varsayımıyla (bölüm 6).

## 1. Girdi ve varsayımlar
| Girdi | Değer | Kaynak |
|---|---|---|
| Araç kütlesi (sürücü 60 + balast 10 dahil) | 216 kg; ön aks 99,5 / arka 116,7 kg | ağırlık dengesi hesabı [Varsayım: parça konumları] |
| Yaysız kütle / köşe | ön 7, arka 8 kg | [Varsayım] |
| Ağırlık merkezi yüksekliği | 394 mm | hesap [Varsayım] |
| Lastik | R=250 mm, genişlik 90, düşey rijitlik 150 N/mm | [Varsayım, lastik seçilmedi] |
| Tekerlek hareketi | +20 mm (tümsek takozu) / −25 mm (sarkma) | tasarım |
| Hedef frekans | ön ≈2,2–2,3, arka ≈%5–10 yüksek | bölüm 18 kararları |
| Dönüş | dış teker 19,8° (R 5,9 m), iç stoper 24,5° | bölüm 19.9 |

## 2. Hardpoint tablosu (sol köşe, mm; sağ taraf z → −z)
Eksenler şase ile aynı: X boyuna (0 burun), Y düşey (0 = taban borusu ekseni, zemin −135), Z yanal.
| Nokta | Ön (x dingil 475) | Arka (x dingil 2475) | Not |
|---|---|---|---|
| Alt salıncak ön pivot | (395, 15, 282) | (2385, 15, 282) | çember tabanı, 32 mm dış braket (rev. 2 Ara) |
| Alt salıncak arka pivot | (525, 15, 282) | (2565, 15, 282) | |
| Üst salıncak ön pivot | (395, 246, 282) | (2385, 246, 282) | çember tepe düğümü braketi |
| Üst salıncak arka pivot | (525, 246, 282) | (2565, 246, 282) | |
| Alt rotil (LBJ) | (470, 15, 477) | (2475, 15, 477) | ön: 5 mm önde (iz için) |
| Üst rotil (UBJ) | (487,8, 270, 445) | (2475, 270, 445) | ön: 17,8 mm arkada (kaster 4°) |
| Teker merkezi | (475, 115, 505) | (2475, 115, 505) | |
| Rot / toe kolu dış ucu | (350,4, 100, 528,3) | (2615, 100, 466,3) | jant içinde (r ≤150 < 185) |
| Rot / toe kolu iç ucu | (350,4, 90,9, 323,0) | (2615, 91,2, 273,8) | kremayer mafsalı / şase braketi |
| Amortisör alt gözü | (497,4, 30, 375) | (2395, 30, 395) | salıncağa kulakçık + ara bağ |
| Amortisör üst gözü | (485, 164,9, 258) | (2345, 133,8, 258) | çember dikmesinin 40 mm önünde kulakçık |
Kremayer: merkez girişli, x=350,4, y≈91; iç mafsallar arası 646 mm; strok ±46 mm (R 5,9 m), stoper ±50,5 mm.

## 3. Kinematik sonuçlar [Ölçüm]
| Tekerlek hareketi | −25 | −20 | 0 | +20 (takoz) |
|---|---|---|---|---|
| Kamber değişimi (°) | +0,71 | +0,57 | 0 | **−0,64** |
| Toe değişimi (°) | 0,0005 | 0,0002 | 0 | 0,0002 |
| İz değişimi (mm, iki teker) | −6,7 | −4,9 | 0 | +1,5 |
| Roll merkezi (mm, zeminden) | 70 | 64 | **40** | 17 |
| Amortisör boyu (mm) | 189,3 (ön) | 187,2 | 179,0 | 170,4 |

| Parametre | Ön | Arka | Hedef (bölüm 18.4) |
|---|---|---|---|
| Kaster / mekanik iz | 4,0° / 15,5 mm | 0 | +3…4°, 13–17 mm ✓ |
| KPI / scrub | 7,15° / +9,2 mm | 7,15° / +9,2 mm | ≤8°, 0…+15 ✓ |
| Kamber kazancı | −0,64°/20 mm | aynı | −0,2…−0,6/25 mm (biraz fazla, kabul) |
| Bump steer | <0,001° | <0,001° | <0,05° ✓ |
| Roll merkezi | 40 mm | 40 mm | 40–80 ✓ (alt sınırda) |
| Hareket oranı (amortisör/teker) | 0,42 (0,40–0,44) | 0,40 (0,38–0,42) | — |
| Ackermann | %61 | — | ≥%80 hedefti; aşağıya bakın |

**Ackermann:**
- Daha yüksek Ackermann için direksiyon kolu ucunun jantın dışına çıkması gerekiyor (z>540).
- Kremayerin x=395'teki çember dikmesinden uzak kalması için kol 140 mm.
- %61'de iç teker tam kilitte ideal açıdan 1,6° eksik kalıyor. Bu yalnız 6 m dönüşte hafif lastik sürtmesi demek; düz yolda etkisi yok.

**Sarkma sınırı:** ön amortisör −25 mm'de 189,3 mm, yani 190 mm tam boyuna 0,7 mm kalıyor. Amortisör kendisi sarkma durdurucu gibi çalışır (≈ −26 mm).

## 4. Coilover seçimi [Ürün + Ölçüm]
**Neden bisiklet (MTB) arka amortisörü?**
- Köşe başına yaylanan kütle 43–50 kg. Bu, bir DH bisikletin arka tekerine yakın.
- 0,40 hareket oranıyla gereken yaylar (300–450 lb/in) MTB yay standardının içinde.
- Hafif (≈1 kg), ayarlı (geri dönüş, sıkışma, ön yük), ucuz.

| | **Öneri (bütçe): DNM Burner RCP2S** | Alternatif (kalite): Cane Creek Kitsuma Coil |
|---|---|---|
| Boy × strok | **190 × 51 mm** [Ürün: DNM kılavuz tablosu] | 210 × 55 mm [Ürün: satıcı ilanları] |
| Ayarlar | geri dönüş, sıkışma, ön yük | geri dönüş, sıkışma (çift tüp) |
| Burç | 24 × 8 mm (satıcı ilanı, teyit) | modele göre |
| Yay | standart 550 lb; **değişecek** | Cane Creek VALT 57 mm stroklu: 350/400/450/500/550 lb [Ürün] |
| Geometriye uyum | tasarım bununla yapıldı | üst kulakta 20 mm yukarı ikinci delik gerekir |
| Not | yay iç çapı ilanlarda yok; satıcıdan teyit | ön 300 lb VALT yok → ön 350 lb |

**Yay seçimi** (hareket oranı ön 0,42 / arka 0,40):
| | Ön 300 lb | Ön 350 lb | Arka 450 lb | Arka 500 lb |
|---|---|---|---|---|
| Yay (N/mm) | 52,5 | 61,3 | 78,8 | 87,6 |
| Teker rijitliği (N/mm) | 9,3 | 10,8 | 12,5 | 13,9 |
| Doğal frekans | **2,28 Hz** | 2,45 | **2,41 Hz** | 2,53 |
| Statik yay kuvveti | 1060 N | 1060 | 1250 | 1250 |
| Ön yük (yaklaşık) | 8 mm | 5 | 5 | 3 |
| Amortisör sönümü, düşük hız ζ 0,65 | ≈4600 N·s/m | ≈5000 | ≈6500 | ≈6900 |

- **Öneri: ön 300 lb/in, arka 450 lb/in.** Arka frekans %6 yüksek: düz ve rahat sürüş.
- Tartı sonucu yaylanan kütle değişirse bir üst/alt yaya geçilir (50 lb adımlar).
- 300 lb'yi 35 mm iç çaplı Fox çelik yay (2,5" strok) karşılar; DNM gövdesine uyumu teyit edilmeli.
- **Roll:** yalnız yaylardan 220 N·m/° → 3,4°/g (0,5 g'de 1,7°). Şasenin burulma rijitliği / roll rijitliği oranı: temel şase **2,1**, B paketiyle **3,0**. B paketinin yararı burada.
- **Amortisör kuvveti:** statik 1,2–1,4 kN, 3g çukurda en çok 4,5 kN (arka). 550 lb'lik standart MTB yayı tam basmada tek başına ≈5 kN taşıdığı için bu yükler ürünün normal çalışma aralığında.
- **Tümsek takozu:** amortisör milinde +20 mm tekerlek hareketine denk gelen noktada (≈8,5 mm amortisör hareketi) poliüretan takoz.

## 5. Yükler ve parça boyutları [Ölçüm]
Yük durumları (köşe başına, temas noktasında):
- statik 1g
- 3g çukur
- 1,2g viraj (dış teker, yük transferiyle)
- 1g fren
- 0,7g fren + 0,7g viraj

| Durum | Alt rotil (N) | Amortisör (N) | Alt pivot maks (N) | Alt salıncak σ (MPa) / SF | Üst salıncak σ |
|---|---|---|---|---|---|
| Ön statik | 499 | 1170 | 760 | 54 / 6,6 | <1 |
| Ön 3g | 1497 | 3307 | 2027 | 146 / **2,44** | <1 |
| Ön viraj 1,2g | 2052 | 2014 | 456 | 95 / 3,74 | 4 |
| Ön fren 1g | 1327 | 1573 | 2191 | 78 / 4,56 | 6 |
| Arka statik | 584 | 1400 | 1100 | 75 / 4,7 | <1 |
| Arka 3g | 1753 | 4475 | **4655** | 179 / **1,98** | <1 |
| Arka viraj 1,2g | 2146 | 2526 | 1574 | 105 / 3,38 | 3 |

**Salıncak boruları:**
- Alt bacaklar Ø25×2,5, ara bağ Ø20×2. Amortisör alt gözü ara bağın ucunda; bacak tek başına eğilmeye çalışmıyor. Ara bağ olmadan Ø20×2 bacak 3g'de akıyordu (SF 0,75).
- Üst bacaklar Ø20×2. Kuvvetler çok küçük (≤725 N), burkulma payı >300.
- Malzeme E355+N (EN 10305-1, ReH ≥355 MPa), TIG kaynak.
- Kütle: köşe başına ≈1,4 kg salıncak, 4 köşe ≈5,6 kg.

**Mafsallar** [Ürün: dağıtıcı verisi, sipariş öncesi SKF kataloğundan teyit]:
| Yer | Parça | C0 | En büyük yük | Statik SF |
|---|---|---|---|---|
| Salıncak iç pivotlar (8 adet/köşe başına 4) | SKF GE 10 E küresel yatak, kaynaklı yuvada, M10 8.8 çift kesme | 40,5 kN | 4,66 kN | 8,7 |
| Alt/üst rotil (upright tarafı) | SKF GE 10 E, upright çatalında | 40,5 kN | 2,15 kN | 18 |
| Rot ve toe kolu uçları | SKF SIKAC 10 M (M10×1,25), bir ucu sol diş | 12,2 kN | <0,5 kN (direksiyon yükü dahil ≈1 kN) | >12 |
| Amortisör gözleri | M8 8.8 cıvata, çift kesme | ≈38 kN | 4,5 kN | 8 |

## 6. Çakışma taraması [Ölçüm]
Tarama aralığı: tekerlek −25 / 0 / +20 mm × direksiyon −50,5 / 0 / +50,5 mm. Parça yarıçapları: alt bacak 12,5, üst 10, rot 8, yay 30 (Ø60 varsayım), gövde/göz 20.
| Çift | Ön | Arka |
|---|---|---|
| Alt/üst salıncak ↔ şase (braket bölgesi hariç) | ≥18,7 mm | ≥18,3 mm |
| Üst salıncak ↔ lastik | 20,7 mm | 26,6 mm |
| Rot / toe kolu ↔ şase | 39,5 mm | 23,7 mm |
| Rot ↔ lastik | lastik bandında en çok r=150 < jant 185 → jant içinden geçer | r=141 |
| Amortisör gövde ↔ şase | 7,3 mm | 5,6 mm |
| **Amortisör yayı ↔ çember dikmesi** | **6,8 mm** | **4,9 mm** |
| Amortisör ↔ üst salıncak | 57 mm | 83 mm |
| Amortisör ↔ aks mili + körük (Ø80 varsayım) | — | 35,8 mm |

**Teyit edilecek:** gerçek yay dış çapı (Ø60 kabul edildi) ve aks mili/CV körük çapı.

## 7. Montaj ayarları ve ayar yöntemi
| Ayar | Değer | Nasıl ayarlanır |
|---|---|---|
| Kamber ön / arka | −0,3° / 0° | Üst rotil yuvasında şim: 1 mm ≈ 0,22° |
| Kaster | 4,0° | Üst salıncak iç pivotlarında ön/arka şim: 4,5 mm ≈ 1° |
| Toe ön / arka | 0 ± 0,1° (teker başına) | Rot/toe kolu sağ-sol dişli: 1/10 tur ≈ 0,1° |
| Sürüş yüksekliği | teker merkezi y=115 (yerden yükseklik 120 mm, sürücü + balast ile) | Amortisör ön yük bileziği |
| Direksiyon stoperi | iç teker 24,5° (kremayer ±50,5 mm) | Kremayer üzerinde mekanik takoz |
| Geri dönüş sönümü | başlangıç: orta konum, fiziksel testle | Amortisör düğmesi |

## 8. Üretimden sonra yapılacak süspansiyon testleri
1. **Kinematik ölçüm:** aracı takozlarla 5 mm adımlarla indirip kaldırarak kamber ve toe ölçümü. Beklenen değerler bölüm 3; toe değişimi ≤0,05°.
2. **Yay hızı:** her coilover kantar + komparatörle; etiket değerinden en fazla %5 sapma.
3. **Statik köşe tartısı:** 4 teker altında tartı; ağırlık dağılımı, yay/ön yük güncellemesi.
4. **Statik yük testi:** her köşeye 3 × statik yük (ön ≈1,5 kN, arka ≈1,8 kN). Kalıcı şekil değişimi ve kaynak çatlağı yok.
5. **Dönüş yarıçapı:** 6 m yay üzerinde iki yönde sürüş (Madde 47).

## 9. Açık konular
1. **Göbek/porya (upright):** sonraki adım. Rot kolu ucu (z=528) ve toe kolu ucu jant içinde; fren diski ve kaliperle yerleşim porya tasarımında kontrol edilecek (kaliper diskin arkasında önerilir).
2. **Lastik/jant seçimi:** R, genişlik ve lastik düşey rijitliği değişirse frekans ve geometri güncellenir.
3. **Motor + diferansiyel ölçüsü:** aks mili boyu ve CV açısı (şimdiki varsayım ≈320 mm, ≈4,5°).
4. **Gerçek kütleler:** tartıdan sonra yay seçimi kesinleşir.

**Şase notu:** B paketi = D5 kuyruk çaprazı, D10b burun arka taban X'i (x 525–770), D13 çatı ön yarı X'i. D10'un ön gözü (x 175–395) çeki kancası borusunun bağlandığı düğüm olduğu için temel şasede kalıyor.
- Temel şase: burulma 487 N·m/°, 3g SF 1,15, 700 N'de en düşük SF 1,8.
- B paketiyle: burulma 669 N·m/°.

## Dosyalar
- `export/suspansiyon_v1.step`: salıncaklar, coiloverler, rotlar, kremayer, tekerler
- `export/arac_sase_suspansiyon.step` / `.glb`: şase + süspansiyon montajı
- Kodlar `src/`:
  - `suspansiyon.py`: kinematik çekirdek
  - `suspansiyon_tasarim.py`: hardpoint, bump steer, Ackermann
  - `susp_yukler.py`: yükler, boru, yay
  - `susp_carpisma.py`: çakışma taraması
  - `suspansiyon_cad.py`: CAD

Kaynaklar (ürün verileri):
- [Cane Creek VALT yayları](https://canecreek.com/products/valt-springs)
- [VALT ürün föyü](https://www.bicycleretailer.com/sites/default/files/downloads/article/VALT%201-sheet.pdf)
- [DNM Burner RCP2S 190×51](https://cyclingdeal.com.au/buy/dnm-burner-rcp-2s-dh-mountain-bike-rear-shock-550l/SK-DNM-P2)
- [DNM kılavuzu (boy/strok tablosu)](https://manuals.plus/m/529c3e3d7ca5a4b09275326bdc4aa82177512b777c71b7d1d3b254457b5f2d9a)
- [Cane Creek Kitsuma Coil 210×55](https://www.performancebike.com/cane-creek-kitsuma-coil-rear-shock-metric-bcd005-p/p1557966)
- [Fox 300 lb çelik yay](https://probikesupply.com/products/fox-steel-rear-shock-coil-spring-300-lb-x-2-5-spring-travel-4-344-tlg-total-spring-length-blk)
- [SKF GE 10 E](https://uk.rs-online.com/web/p/plain-bearings/2131905)
- [SKF SIKAC 10 M](https://ph.rs-online.com/web/p/plain-bearings/2372283)
