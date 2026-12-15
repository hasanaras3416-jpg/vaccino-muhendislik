# 16 — Hazır kremayer + kısa porya direksiyon kolu: Kaz ve Pegasus karşılaştırması (13 Aralık 2026, Hesap A)

> **Kaptan kararı (13 Ara):** Kremayeri kendimiz yapmıyoruz. Hazır kremayer kullanılacak, porya direksiyon kolu kısaltılacak (`DEVIR/15` §3, ikinci yol).
> **SEÇİM (13 Ara akşam, kaptan): Kaz (82,6 mm).** Kol 113,9 mm olarak tasarıma işlendi: `out/susp_kinematik_v5.json` TRo = (373,81; 100; 551,75), `out/susp_kinematik.json` (z − 35), tarama aralıkları ±40,27 mm, göbek CNC paketi porya sayfası Rev C, tam araç zinciri. Ürün şartı (uç mafsal ≥16,7°): `DEVIR/15` §3. Aşağıdaki karşılaştırma kayıt için duruyor.
> **15 Ara GÜNCELLEME (kaptan: "Mafsalı Kaz'a göre taşı"):** bu belgedeki karşılaştırma kremayer boyunu kontrol etmemişti. Kaz uç yüzleri arası 386,7 mm → iç mafsal (çatal pimi) z ±213,68; TRi (330; 86,81; 213,68) (x 20 mm öne: rot–fren diski boşluğu). Kol 113,9 aynı; dış/iç 20,52°/22,62°, R 5,71 m ✓, Ackermann %45, bump steer ±0,239° (hedef 0,15, kabul), rot göz–pim 341 mm. Ayrıntı `DEVIR/15` §3, `out/kaz_tri_v11.json`.
> Etiketler: [Hesap] kinematik · [Ölçüm, FEA] katı FEA · [Ölçüm, mesh] çakışma taraması · [VARSAYIM] · [Ürün] katalog.

## 0. Önce bir düzeltme
`DEVIR/15`'te bugünkü kol için "≥103 mm strok" yazmıştım. **Bu yanlıştı.** Rakam, mafsal taramasının iki dönüş yönünü de iç teker açısıyla (23,6°) taramasından geliyordu.
- Gerçek ihtiyaç: dış teker 20,7° (R 5,65 m) için **±48,0 mm = 96 mm** [Hesap].
- Sonuç değişmiyor: iki aday da 96 mm'nin altında (82,6 / 76,2 mm). Bugünkü kolla Kaz R ≈ 6,65 m, Pegasus R ≈ 7,19 m verir; ikisi de madde 47'yi sağlamaz.

## 1. Yöntem (kısa)
- **Kural, madde 47:** Dönüş yarıçapı, dönüş çemberinin merkeziyle dış tekerlek arasındaki uzaklıktır ve ≤6 m olmalıdır.
  - R = dingil / sin δ_dış. Dingil 2000 mm olduğu için dış teker en az **19,47°** dönmeli.
  - Hedef bugünkü değer: 20,7° (R 5,65 m).
- **Kısaltma:** Rot gözü (TRo), kingpin ekseninin aynı yükseklikteki noktasına doğru, kol vektörü boyunca çekildi.
  - Kol açısı korunuyor. Kremayer konumu (TRi) değişmiyor.
  - `araclar/kol_kisalt_v11.py` → `out/kol_kisalt_v11.json`.
- **Kullanılabilir strok:** katalog stroku − 2 mm (her uçta 1 mm stoper payı) [VARSAYIM].
- **Kontroller ve kaynakları:**
  - Mafsal açıları: `araclar/mafsal_aci.py`, gerçek strok aralığında.
  - Köşe yaylanma × direksiyon taraması: `araclar/kose_tarama_v11.py`.
  - Varyant CAD: `araclar/kol_varyant_cad.py`. Sert nokta yaması `out/kol_yama_{kaz,pegasus}.json`; asıl tasarım dosyaları değişmedi.
- **Simit kuvveti:** sanal iş ile hesaplandı, F_kremayer = M_kingpin · dδ/dx. Kingpin momenti iki durumda [VARSAYIM]:
  - yerinde çevirme: μ = 1, lastik 5 bar, Fz 501 N → 5,3 N·m;
  - yürürken 0,5 g yanal, iz 27 mm → 6,8 N·m.

## 2. Karşılaştırma tablosu

| | **Kaz** (82,6 mm, 4,71"/tur) | **Pegasus** (76,2 mm, 9 diş 2,54"/tur) | Bugün (kol 140, ±48 mm) |
|---|---|---|---|
| Kullanılabilir yarım strok | ±40,3 mm | ±37,1 mm | ±48 |
| **Kol boyu (kingpin–göz)** | **113,9 mm (−%19)** | **103,5 mm (−%26)** | 140,0 |
| Rot gözü TRo (x, y, z) | 373,8 / 100 / 551,8 | 383,1 / 100 / 547,2 | 350,4 / 100 / 563,3 |
| Rot boyu | 220,2 mm | 216,8 mm | 230,5 |
| Dış / iç teker tam dönüşte | 20,7° / 22,6° | 20,7° / 22,3° | 20,7° / 23,6° |
| **Dönüş yarıçapı (madde 47)** | **5,66 m ✓** | **5,66 m ✓** | 5,65 m |
| Kural sınırındaki en uzun kol (R = 6,00 m, pay yok) | 122,6 mm | 111,3 mm | — |
| Ackermann (tam dönüşte) | %41 | %33 | %61 |
| Bump steer ±25 mm | 0,054° ✓ | 0,084° ✓ | 0,001° |
| Bump steer, kremayer +0,4 / +0,5 mm yükseltilirse | 0,031° | 0,048° | — |
| Ön rotiller (GE 10 E, sınır 12°) | 5,74 / 6,72° ✓ | 5,73 / 6,71° ✓ | 5,76 / 6,74° |
| Rot dış ucu (SIKAC 10 M, sınır 13° [VARSAYIM]) | 10,97° ✓ | 11,10° ✓ | 10,58° |
| **Rot iç mafsalı (kremayer ucu) gereken sapma** | **16,7°** | **18,3°** | 13,2° |
| Köşe taraması (110 poz) | **çakışma 0 ✓** | **rot ↔ fren diski 11,5 mm³** (−25 mm, tam iç dönüş) ✗ | 1,1 mm³ (model artığı) |
| Simit dönüşü kilitten kilide | 242° (±121°) | 414° (±207°) | ürün yoktu |
| Direksiyon oranı (ortada) | 5,7 : 1 (çok hızlı) | 9,8 : 1 | — |
| Kremayer kuvveti, yerinde / yürürken (iki teker) [VARSAYIM M] | 102 / 126 N (+%19 / +%17) | 109 / 136 N (+%27 / +%26) | 86 / 108 N |
| **Simit çevre kuvveti** (Ø320), yerinde / yürürken | **12 / 15 N** | **7 / 9 N** | — |
| Aynı kingpin momentinde rot kuvveti (etkin kol 126 → …) | +%17 (etkin kol 108 mm) | +%26 (etkin kol 100 mm) | taban |

Not: simit kuvvetleri, kingpin momenti varsayımına doğrudan bağlı. Mutlak değerleri değil, adaylar arasındaki farkı esas alın. İki aday da hafif tarafta.

## 3. Porya kolu FEA [Ölçüm, FEA]
- **Model:** 7075-T651, akma 503 MPa [VARSAYIM]. Rulman yuvası sabit. Rot kuvveti rot doğrultusunda çatal deliklerine veriliyor. 3 mm ağ, 1000 N ile çözülüp doğrusal ölçeklendi.
- **Dosyalar:** `out/fea_v11/kol/ozet.json` ve `sonuc_{taban,kaz,pegasus}/`.
- **Temsili gerilme:** gerçek eğilme bölgesindeki değer. Keskin iç köşe tepeleri ayrıca verildi; bunlar 4–8 mm uzakta 20–33 MPa'ya düşüyor, yani tekil.

| Yük durumu | Kaz kısa kol | Pegasus kısa kol | (Bugünkü kol, aynı kremayerle) |
|---|---|---|---|
| **D: teker bloke, simite 250 N** [VARSAYIM] → rot kuvveti = T / c | 2101 N → 124 MPa, **SF 4,1** | 3895 N → 171 MPa, **SF 2,9** | Kaz 153 MPa SF 3,3 · Pegasus 284 MPa SF 1,8 |
| Aynı durumda keskin köşe tepesi (CAD'de radyüs yok) | 155 MPa (SF 3,2) | **642 MPa (> akma)** | — |
| K: aynı kingpin momenti 100 N·m | 927 N → 55 MPa, SF 9,2 | 998 N → 44 MPa, SF 11,5 | 794 N → 58 MPa |
| 3 g çukur + 0,8 g fren | Rot kuvveti 17 → ≈21 N, ihmal edilebilir. Rotil çatal plakaları değişmedi; önceki FEA geçerli (SF ≈4,2) | aynı | — |

- **Okuma:**
  - Kol kısalınca aynı rot kuvvetinde kökteki eğilme azalıyor (1 kN başına bugün ≈73, Kaz ≈59, Pegasus ≈44 MPa).
  - Ama Pegasus'un pinyonu küçük (c 10,3 mm/rad, Kaz'da 19,0). Aynı simit kuvveti rota 1,85 kat daha fazla kuvvet olarak gidiyor.
- **Pegasus'ta çatal kökü rulman yuvasına dayanıyor.** Birleşim keskin iç köşe. CAD'deki haliyle 642 MPa tepe çıkıyor; tekil olsa da gerçek bir çentik.
  - Bu kol imalata ancak çatal kökü yeniden şekillendirilip köşeye R ≥ 3 radyüs verilirse girer.
  - Kaz'da kökte yer var (köşe 155 MPa); yine de R ≥ 2 radyüs önerilir.

## 4. Hangisinde ne kaybediyoruz

| Ölçüt | **Kaz ile kaybımız** | **Pegasus ile kaybımız** |
|---|---|---|
| Ortak (iki aday) | Ackermann %61 → %41. Rot iç mafsalı 13,2° yerine 16,7° istiyor. Bump steer 0,001 → 0,05° (hedefin altında). Kremayer kuvveti +%19. | Aynısı daha fazla: Ackermann → %33, rot iç 18,3°, bump steer 0,08°, kremayer kuvveti +%27. |
| Paket / çakışma | Yok: tarama temiz. | **Rot tam iç dönüş + −25 mm'de fren diskine değiyor.** Rot şekli, disk/kaliper yeri ya da ~1° kilit kaybıyla çözülmeli. |
| Porya kolu imalatı | Kök rahat, normal radyüs yeter. | Kol çok kısa: çatal kökü yuvaya dayanıyor, köşe yeniden tasarlanmalı. |
| Sürüş hissi | **Çok hızlı direksiyon** (5,7 : 1, kilitten kilide 242°). Küçük el hareketi büyük açı. SEM şehir parkurunda hassasiyet zorlaşabilir; madde 32e manevra parkuru hassasiyeti ölçebilir. | Daha sakin (9,8 : 1, 414°). Simit daha hafif (7–9 N). |
| Kötüye kullanım yükü | Rot ve kremayere 2,1 kN, kolda SF 4,1. | Rot ve kremayere 3,9 kN, kolda SF 2,9. Rot başı ve kremayer kapasitesi ürün sayfasından doğrulanmalı. |
| Kural payı | Kural sınırına kadar kol 122,6 mm'ye uzatılabilir (R tam 6 m). | Sınır kol 111,3 mm. |
| Otonom sürüş (Robotaksi) | Direksiyon aktüatörü kısa açıyla ama daha yüksek pinyon torkuyla çalışır (≈2,4 N·m [VARSAYIM M]). | Daha düşük tork (≈1,4 N·m), daha uzun dönüş (±207°). |

**Özet:**
- **Kaz:** paket temiz, kol rahat ve kötüye kullanım yükü daha düşük. Bedeli çok hızlı direksiyon ve biraz daha ağır simit.
- **Pegasus:** simit hafif, oran sakin. Bedeli daha fazla Ackermann kaybı, daha büyük rot iç açısı, fren diskiyle temas ve yeniden tasarlanması gereken çok kısa kol kökü.

## 5. Denenip elenen yol: kremayeri geri almak
Kremayer, rot gözüyle aynı x'e alınırsa (Kaz +20 mm, Pegasus +29 mm geri) Ackermann bugünkü değere döner (iç teker 23,8°) ve rot iç mafsalı 12,6–12,8°'ye iner [Hesap].
- **Ama uygulanamıyor:** kremayer x 395'teki ön dikme borularının (B049–B052, z ±250) önünden geçiyor ve bugün borulara yalnız 7,6 mm boşluğu var.
- 20 mm geri alınınca borulara giriyor (−13 / −21 mm) [Hesap, `out/v4_graph.json`].
- Bu yol ancak şase değişikliğiyle açılır. Kaptan isterse ayrıca değerlendirilir.

## 6. Açık kalanlar (seçimden sonra)
1. Seçilen kremayerin gerçek ölçüleri doğrulanmalı: strok, rot ucu dişi, gövde boyu, montaj, iç mafsalın izin verdiği sapma (Kaz 16,7° / Pegasus 18,3° gerekiyor).
   - Hazır rot başı bu açıyı vermiyorsa yüksek açılı rot başı ya da ara burç gerekir.
2. ✅ (13 Ara akşam, Kaz) CAD'e işlendi: sert noktalar, tarama aralıkları, CNC porya Rev C (çatal kökü iç köşeleri R ≥ 2 notu), tam araç zinciri. CAD'de köşe radyüsü modellenmedi (pafta notu).
3. (Pegasus seçilmedi.)
4. ✅ Göbek CNC paketi: ön porya artık v11 porya (rotil çatalları + B1 + Kaz kolu), arka porya B1 toe çatalı; Rev C. Ayrıca çizim fontu dönüşümünde "±" işaretinin "+" basılması düzeltildi (önceki revizyonlarda da vardı).
