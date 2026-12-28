> **KAPTAN KARARI (28 Ara, akşam): Rev E rafa kalktı, Rev D üretilir** ("revD daha iyiydi, çok daha sağlam olacak gibi; eksiği yoksa üretime geçelim"). Rev E kaynakları `src/arsiv_revE/`. Düğüm gerilmeleri iki sürümde aynı düzeyde: Rev D ≤104, Rev E ≤103 MPa.
> **Rev D'ye eklenenler:** `D-L41` kremayer levhası (blok D-T01 çıktı; enine D-P17 x 290 → 243,6), `D-P29` + `D-B01` motor kızağı (D-L30 çıktı), `D-L42/43` toe tabanı + 8 mm kulak (D-L32 çıktı; 2 kN'da 42 MPa), kemer kulakları D-L07/21 çıktı. 104 ortak parçanın STEP'i eski paketle hacim/ölçü olarak birebir (kodlar `araclar/v13_poz_kodlari.json` ile kilitli). Alt şase 213 parça, 25,83 kg; şase 34,63 kg. İç içe 0, tarama 42 poz çakışma 0, 700 N 57 MPa, burulma 860 N·m/°. M1–M10 düğümleri Rev D'den değişmedi, yeniden çözülmedi.
> Aşağıdaki kremayer bilgisi ve "Açık" listesindeki motor/koltuk/kolon maddeleri Rev D için de geçerli.

# 26 — V13 Rev E şase (28 Ara 2026)
**Kaptan:** kulaklar tek parça değil, kötü duruyor; alt–üst şase arasındaki lama zorunlu mu; kemer noktalarından emin misin, eski çizimde yoktu; kremayer kutusu yuvaya nasıl girecek (kremayerin kendi delikleri var, üretimden sonra biz sabitleriz); motor kulakları bitsin, taşıyan profillere destek; toe güçlensin.
**Durum:** model, STEP ve hesap tamam; **kesim paketi henüz üretilmedi, kaptan onayı bekliyor.** `export/v13_RevD` geçersiz.

| Konu | Rev D | Rev E |
|---|---|---|
| Pivot kulağı | 6 parça (kanat, şerit, kulak) × 16 | Tek parça 6061-T6 CNC, 16 yerde **aynı** (`K1`, 86×69×31, 0,126 kg). Sırtı düz; rayın 5–14 mm üst/altına taşar, kaynak oraya |
| Amortisör üst kulağı | Ortak plaka + 2 kulak + 1–3 yan plaka | Tek parça (`K2` ön, `K3` arka; sol + ayna sağ) + 1 iç plaka (dikme dibi takviyesiyle birleşik) |
| Ayak lamaları | 10 adet 5 mm | **Yok.** Kabin yan rayı ve arka basamak 30×50×**4** |
| Kemer kulakları | 3 kaynaklı (yeri varsayım) | Çıktı. Madde 29a beş bağlantı ister, nokta koltukla belli olur: x 1450 enineden burçlu cıvata [tasarlanmadı] |
| Kremayer | Kapalı Ø39 delikli 2 blok (**montajı imkânsızdı**) | Tek 6 mm levha, 4 × Ø6,6; enine x 290 → 243,6 |
| Motor | 4 küçük kulak | 2 boyuna kızak 30×30×2 (z ±82), 4 burç; P1 cıvatalanır. P1 delik çemberi PCD 62 [VARSAYIM] |
| Toe | 2 kulak, 6 mm | Tek parça (`K4`), 8 mm kulak, 40×72 taban |
| Dikme x550, x2410 ve enine x2385 | 2 mm | 30×30×4 |

Alt şase 214 → **103 parça**. Kütle 34,65 → **36,12 kg** (motor plakaları 0,49 ayrıca).

## Dayanım [Hesap, katı FEA, lineer; kaynaktan ≥3 mm; sınır 105 MPa [VARSAYIM]]
| Düğüm | Yük | MPa |
|---|---|---|
| M6 arka üst + amortisör | 3 g + 0,8 g fren | **103** (pay yok) |
| M9 ön alt LR | aynı | 96 |
| M7 arka alt LF | aynı | 90 |
| M1 ana halka ayağı, lamasız | 3 g | 87 |
| M8 ön üst + amortisör | 3 g + 0,8 g fren | 83 |
| M5 arka ayak / M3 A direği, lamasız | 3 g | 64 / 43 |
| M2 ön çapraz ayağı, lamasız | 3 g + 0,8 g fren | 9 |
| M11 toe | 2 kN çekme [VARSAYIM] | 44 |

- Ana halka denemesi: lamasız 2 mm ray 214, 3 mm 136, 4 mm 87–94; boruyu 3 mm yapmak işe yaramadı (138).
- Ağ 4 mm; M3 ve M5'te boru FEA için Ø29,8. Kaynak hattındaki tekillik tepeleri (M6'da 252) sayılmadı. Yorulma ve çarpma çözülmedi.
- 26d: 700 N → 57 MPa, 2,24 mm (kiriş modeli). Burulma 895 N·m/°.
- Hareket taraması 42 poz, çakışma 0 (`out/v13/tarama_RevE.json`). En dar: salıncak–kulak yanı 1,0 mm (çatal boşluğu).
- CNC: K1, K2, K4 hata 0; K3 eğik kulak (17°) açılı bağlama ister.

## Kremayer [Ürün: Kaz ETG-0215 ölçü resmi ve üretici IGES'i, kaztechnologies.com]
- İki kelepçe, her birinde 47,6 mm arayla 2 × 1/4"; yatay aralık 133–267 mm ayarlı (biz 266,7). Oturma yüzü eksenden 25,4 mm. IGES modele oturtuldu: yüz levhaya 0, enineye 10,4 mm.
- **Pinyon kremayerin ALTINDA kalmalı.** Ters takılırsa direksiyon ters yöne çevirir.
- Pinyon ucu (x 341, y ~61) V12 kolon alt mafsalından (420, 124) farklı → kolon alt ucu yeniden çizilecek (kolon ~27,6°).

## Açık
P1 için motor flanşı ölçümü · koltuk → kemer noktaları · kolon alt ucu · 30×50×4 ve 30×30×4 6061-T6 bulunabilirliği · cıvata boyları (pivot M10×80, toe M10×60) · kulak tabanının altına gelen dikişler taşlanacak · onaydan sonra kesim paketi (E- kodları), mastar, markalama, 3B baskı şasesi, şartname tablosu Rev E'ye.

Betikler: `src/alt_sase_v13.py`, `src/ust_sase_v13.py`, `araclar/v13_tam_sase_step.py`, `araclar/v13_kulak_cnc.py`, `araclar/v13_alt_model.py` (CIK=out/v13/dugumRevE). Görsel: `rapor/v13_revE_*.png`.
