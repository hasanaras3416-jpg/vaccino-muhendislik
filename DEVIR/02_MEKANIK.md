# 02 — Mekanik (şase, süspansiyon, direksiyon, göbek, tahrik, fren, koltuk)

Ayrıntılı raporlar `belgeler/` klasöründe:
- RAPOR_sase_analiz.md
- RAPOR_sase_konfigurasyon.md
- RAPOR_suspansiyon.md
- RAPOR_gobek.md
- RAPOR_tahrik.md
- RAPOR_surucu_oturma.md
- RAPOR_v32_kapi_ic_sim.md
- Sase_Uretim_Malzeme_ve_Kaynak.md
- Sase_B_Plani.md
- Dis_Goz_Inceleme.md
- Fren_ve_Elektrik_Mimari_v0.md

PDF raporlar `Vaccino_Belgeler_Girdiler_Gorseller.zip` içinde `rapor/` klasöründe:
- Cilt 1 Mekanik
- Cilt 2 Elektronik
- Göbek CNC sipariş
- Malzeme şartnamesi

## 1. Şase
- **Malzeme:** 6061-T6 alüminyum boru **Ø30×2 mm**. Kaptanın ilk notundaki "30×30×2 kare" bir yazım hatasıydı; boru yuvarlak. Taban sacı 1 mm alüminyum; tabanı tamamen kaplıyor.
- **Sürümler:**
  - **v3.1:** Dingil 2000, iz 1010. Kütle 27,0 kg. Burulma 591–669 N·m/°.
  - **B paketi** (D5, D10b, D13 çaprazları): Burulmayı %37 artırıyor, +1,4 kg. **v3.2'de D6 kaldırılıp yerine D16 ayak yanı çaprazı eklendiği için B paketi zorunlu hâle geldi.**
  - **Plan B** (yuvarlatılmış hatlı şase, yönetimin "köşeler sert" yorumu üzerine): Yalnızca alternatif olarak çizildi (`belgeler/Sase_B_Plani.md`).
  - **v4** (4 Aralık): Kabin kafesi GT kabuğa uyduruldu. 25 düğüm taşındı:
    - Kabin yan boruları z=±600 → **±505** (x 1100–2200).
    - Ön çember beli y=557 → 540.
    - Çatı düğümleri alçaltılıp içeri alındı: (1560, 850, ±300), (1800, 892, ±300), (2150, 885, ±250).
    - Arka üst düğüm (2680, 722, ±225).
    - Kaynak: `src/sase_v4_graf.py` → `out/v4_graph.json`. Montajda `sase_v3.X` bu düğümlerle değiştiriliyor (`src/arac_v7.py` başı).
- **FEM** (Timoshenko kiriş, `src/fem_v4.py`; çözücü PyNite ile 10⁻¹¹ mm farkla doğrulandı):

| Durum | v3.1 | v4 |
|---|---|---|
| Kütle | 27,01 kg | 25,65 kg |
| 1 g SF | 3,77 | 3,93 |
| 3 g çukur SF | 1,26 | 1,31 |
| Burulma | 591 N·m/° | 706 N·m/° |
| 700 N çatı, en kötü SF | 1,29 | 1,70 |
| Koltuk çökmesi | 3,69 mm | 2,82 mm |

- **Kask boşluğu** (Madde 26b): Kask–boru 115 mm, kask–kabuk 115 mm ✓.
- **Kritik düğüm katı FEA'sı:** Altı borunun birleştiği köşelerde yerel yığılma var. Köşebentle %67 azalıyor; köşebent öneriliyor (`fea/`).
- **Üretim:** Kesim listesi `export/kesim_listesi_v32.csv`. Kaynak yöntemi (okulda MIG/TIG ya da dış atölye) değerlendirildi: `belgeler/Sase_Uretim_Malzeme_ve_Kaynak.md`.

## 2. Süspansiyon (çift salıncak) ve direksiyon
- **v1 (iz 1010):**
  - Coilover: DNM Burner RCP2S 190×51; yay ön 300, arka 450 lb/in. Alternatif: Cane Creek Kitsuma. **(19 Ara güncel: dört köşe 550 lb/in, ürünle gelen yay; sürüş frekansı ön 2,13 / arka 2,04 Hz (monolitik; sandviç 2,17 / 2,11) — 19 Ara coilover A ile (alt kulak pivota, MR 0,297/0,341), statik çökme ön 12,5 / arka 15,8 mm [Hesap].)**
  - Salıncak boruları: Alt Ø25×2,5 + ara bağ Ø20×2, üst Ø20×2; E355+N dikişsiz çelik.
  - Mafsallar: SKF GE 10 E rotil, SKF SIKAC 10 M rot başı.
- **v5 (iz 1080, 5 Aralık)**, `src/suspansiyon_tasarim_v5.py` → `out/susp_kinematik_v5.json`:
  - **Neden:** v4'te izi 1160'a çıkarınca araç 1295 mm genişliğe vardı (kurala 5 mm pay). İz 1080'e indirildi, dış hardpointler +35 mm. Şaseye dokunulmadı.
  - **Salıncak boyları:** Alt 230, üst 199 mm (v1'de 195 / 165).
  - **Sabit kalanlar:** KPI 7,15°, kaster 4°, scrub 6,2 mm, mekanik iz 17,2 mm. Pivotlar (z=282) değişmedi.
  - **Kinematik:** Bump steer ≈0° (±25 mm). Kamber −25 / +25 mm'de +0,62° / −0,71°.
  - **Amortisör oranı (MR):** Ön 0,372, arka 0,367 (v1'de 0,44 / 0,43). **Aynı tekerlek sertliği için yaylar ≈×1,38 sertleşmeli (yapılacak).** Alt kulağı dışa almak denendi; amortisör fazla yatıyordu, vazgeçildi.
  - **Rot dış ucu:** Porya kolunun konumuyla eşleştirildi, v3 noktası +35 mm.
  - **Dönüş:** Kremayer ±48 mm'de iç 23,6° / dış 20,7°, dış teker R = 5,65 m.
- **Direksiyon:** Kolon tam ortadan geliyor, önde tek mafsalla yön değiştiriyor. Kremayer ve pinyon. Ackermann ≈%70 (kol açısı ×2). Direksiyon simidi Ø320.

## 3. Göbek, teker, fren diski (v2), `belgeler/RAPOR_gobek.md`
- **Lastik ve jant:** Michelin 95/80 R16 (SEM UC), 16×2.15 alüminyum jant ve CNC 5 kollu merkez. Telli jant, Ackermann'ı bozduğu için bırakıldı.
- **Göbek:** Rulman DAC35720033; porya 7075-T6; 4×M10 PCD80 flanş.
- **Fren diski:** Ø160×3,5.
- **Köşe başına yaysız kütle:** ≈7,1 kg.
- **CNC sipariş paketi hazır:** `cizim/Gobek_CNC_Siparis.pdf`, `gobek_cnc_parcalari.pdf`.

## 4. Arka tahrik, `belgeler/RAPOR_tahrik.md`
- **Motor + diferansiyel ünitesi:** 48 V, 1000 W, 450 dev/dk (büyük olasılıkla diferansiyel çıkışı); fırçasız, hall sensörlü. Aks ağzı Ø20, içte kamalı.
- **Ölçüler:** Kutu 122 mm; motor kutunun sağından 65 mm taşıyor. Kaptanın ölçümleri: a=12,2, b=6,8, c=12,5, e=9,8, f=11,4 cm.
- **Aks milleri:** İki kardan mafsal ve kayar ara mil. Mafsal merkezleri arası 354 mm; en büyük açı 3,9°.
- **v5:** Dış parçalar +35 mm kaydırıldı, kayar ara mil (P6) uzatıldı. Arka saplama ucu taç somunla aynı hizada kırpıldı (genişlik için).
- Ünitedeki mekanik disk fren sökülecek (Madde 51).

## 5. Fren
- **Kural:** 4 disk, tek pedal, pedal ana silindiri rijit bağlantıyla sürmeli. Brake-by-wire 2027'de yasak.
- **Seçilen mimari (Rev D):**
  - Pedal → tandem ana silindir **MC1** (manuel).
  - Otonom → motorlu ana silindir **MC2**.
  - İki hat bir **mekik (shuttle) valf bloğunda** birleşiyor. Kaptan bu valf mekanizmasını beğendi.
  - Pedal potansiyometresi + hat basınç sensörü (IV-412c için).
  - İlk düşünülen "ABS pompası" fikri kurala aykırı bulundu ve elendi.
- **Boyutlandırma:**
  - Tasarım yavaşlaması 0,8 g; toplam tork 473 N·m.
  - Hat basıncı ön ≈53 / arka ≈36 bar.
  - Park freni de hesaplandı (%20 eğim için toplam 116 N·m).
- **Arka fren hattı** kabin tabanının **altından** geçiyor (kaptanın isteği, Rev D).

## 6. Sürücü, koltuk, kemer, kapı
- **Sürücü modeli:** Ekibin Blender modeli (174 cm, 70 kg). ADC duruşu: eller kucakta. Mileage duruşu: eller simitte.
- **Koltuk:**
  - Kaptan Drive'dan iki model gönderdi; **PFD seçildi** (`input/koltuk_drive/pfd/pfd_seat.xbf`, montajda `koltuk_pfd`).
  - Önceki kendi koltuk denemelerimiz "kaydırak gibi" bulunup reddedildi.
  - Koltuk oturak–sırt birleşimi x≈1490, sırt ~48°.
- **Kemer:** 5 noktalı; kulakları şasede. Omuz kulağı D8 borusunda (v4'te y=540).
- **Kapı:**
  - Menteşe ekseni x=1150 dikmesi, kilit x=2150 dikmesi.
  - D6 kaldırıldı, D16 eklendi.
  - Kapı kabukta: `kabuk_kapi_sol/sag`, iki menteşe ve kilit. Kapı ölçüsü ≥500×800.
- **Gösterge:** 7" Nextion ekran, göğüs paneli. Ø20 alüminyum kirişte; v4'te dikme z=505, kiriş y=490.

## 7. Kütle ve ağırlık merkezi (v3.2, `out/kutle_tablosu.json`)
| | Değer |
|---|---|
| Toplam (70 kg sürücü dahil) | 202,8 kg |
| Sürücüsüz | 132,8 kg |
| Ağırlık dağılımı | Ön %45,1 / arka %54,9 |
| Ağırlık merkezi yerden | 411 mm |
| Yaysız kütle | 34,6–38,3 kg |

**Not:** Kabuk kütlesi bu tabloya ~20 kg tahminle girmişti. v7'de 3 mm karbon kabuk + camlar ayrıca hesaplanmalı (açık iş).

## 8. Bilinen mekanik açık noktalar
→ `08_ACIK_ISLER.md`
