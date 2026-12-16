# 03 — Elektrik, elektronik, yazılım

Kaynaklar:
- `belgeler/Fren_ve_Elektrik_Mimari_v0.md` (v0 + v1 eki)
- `elektrik/` klasörü: mimari_v1 ve fren_v1 şemaları (.dot/.pdf/.png), `hesap_fren_aku.py`, `nextion/`
- PDF: `rapor/Vaccino_Teknik_Rapor_Cilt2_Elektronik.pdf`

## Akü
- **Hücre:** HDA Power 32700, 6000 mAh. Büyük olasılıkla **LiFePO₄** (3,2 V nominal, 3,65 V en fazla).
  - **[VARSAYIM]** Doğrulamak için dolu ve dinlenmiş bir hücreyi ölçün: LFP ≈3,3–3,4 V, NMC 4,0–4,2 V gösterir.
- **Dizilim:** **15s3p** (kaptanın planı).
  - Li-ion (NMC) olsaydı 15s tam dolu 63 V eder ve 60 V sınırını aşardı. v0'da bu yüzden 14s önerilmişti.
  - LFP olduğu anlaşılınca 15s3p kurala uygun kabul edildi: en fazla ≈54,75 V, ≈864 Wh (≤1000 Wh ✓).
- **BMS:** Metal kasalı (Çin üretimi). Paketin **içinde** olmalı. Paketten yalnızca bir (+) ve bir (−) çıkmalı (57a-i). Hücre dengeleme yapmalı ve kendiliğinden ayırabilmeli.
- **Kütle:** Kaptanın tahmini 10 kg. Hesap 5–7,5 kg + zorunlu çelik tepsi ≈1,5 kg.
- **Yerleşim:** Arka bölmede, çelik tepside (x 2575–2795, z ±158).

## Güç zinciri
Akü (BMS içeride) → ana sigorta → **acil durdurma kontaktörü** → **joulemetre** → sigortalı 48 V dağıtım barası.

- **Kontaktör:** Normalde açık. Bobini iç acil durdurma + dış acil durdurma + dead-man seri döngüsünden besleniyor; araya mantık devresi yok (Madde 37).
- **Aksesuar aküsü yok.** Her şey çekiş aküsünden besleniyor ve joulemetreden geçiyor.
- **DC-DC dönüştürücüler:**
  - 48→19 V: Jetson.
  - 48→12 V: Aktüatörler, sensörler.
- **Korna:** Kontaktör öncesi, ayrı sigortalı hattan.

## Motor sürücü: SEM-G4 (takımın kendi tasarımı)
- Shell Eco-marathon kurallarına uygun, **tamamen takım tarafından tasarlanıyor**. Ayrı bir sohbette yürüyor; yalnızca küçük düzeltmeler kaldı.
- **Mekanik veriler:** `girdiler/MECHANICAL.md`. Kutu 150×110×40 mm, sürücü modülü ≈300 g ayrıldı.
- **Belgeler:** `SEM-G4_Muhendis_Degerlendirme_Rehberi.pdf`, `SEM-G4_Yonetici_Ozeti.pdf`, `SEM-G4_Surucu_rev0.2.zip` (`Vaccino_Belgeler_Girdiler_Gorseller.zip` içinde `girdiler/` klasöründe).
- **CAD:** `src/surucu_karti.py`. Şasede yerleştirildi; montajda `semg4_*` parçaları.

## Otonom donanım (öneri ve mimari v1)
| Bileşen | Seçim / not |
|---|---|
| Bilgisayar | **Jetson AGX Orin 64 GB** önerildi. i7 + RTX 5060, yaklaşık 180 W fazla çektiği için verimlilik açısından elendi. Orin'de yerleşik CAN var, giriş 9–20 V |
| LiDAR | Hesai JT128, tavanda sensör tacının üstünde. Altında turuncu "otonom" lamba bandı |
| Kamera | ZED 2i, tavanın önünde |
| Ayna kameraları | A direği diplerinde, iki adet |
| Mikrodenetleyiciler | 3× STM32 (model belirlenmedi: F4 mü G4 mü?), ortak CAN hattında |
| STM32 #1 | Gaz: pedal potansiyometresi → CAN → SEM-G4 |
| STM32 #2 | Fren: motorlu MC2 aktüatörü. Geri besleme: pedal potansiyometresi + 0–100 bar basınç sensörü |
| STM32 #3 | Direksiyon: NEMA 34 step motor, kolona kayış + elektromanyetik kavrama (enerjisizken açık) |
| Ekran | 7" Nextion, göğüs paneli. Arayüz taslağı `elektrik/nextion/` |

## Elektronik rapor için ekipten istenen bilgiler (bir kısmı hâlâ eksik)
`belgeler/Elektronik_Rapor_Bilgi_Talebi.md` — güç, SEM-G4, kontrol/haberleşme, otonom sistem, kural belgeleri.

Eksik olanlar:
- STM32 modeli.
- SEM-G4 konnektör listesi.
- BMS'nin kesin modeli. (16 Ara, kaptan: BMS akünün içinde hazır gelecek, gösterilen tipte; fotoğraftaki JK BMS 8S, belgedeki 15s3p ile teyit edilmeli.)
- Hücre kimyasının doğrulanması.

## Simülasyon modeli (yazılım ekibi için), `sim/README.md`
- **Dosyalar:**
  - `vaccino.urdf`: ROS 2 / RViz / Gazebo için. 14 link, 13 joint.
  - `vaccino_mjcf.xml` + `scene.xml`: MuJoCo için. Yay ve sönüm, açık diferansiyel, direksiyon ve fren aktüatörleri, IMU.
  - `arac_parametreleri.json`: Araç parametreleri.
- **Doğrulama:** Statik oturma 0 ± 0,1 mm; ön aks yük payı %42,6.
- **Bilinçli basitleştirmeler:** Süspansiyon düşey kayar mafsal; direksiyon ekseni düşey; kabuk şekli yok. Lastik viraj rijitliği (Cα) bilinmiyor.
- **Not:** Simülasyon v3.2 geometrisinde. **İz 1080 (v5) ve kabuk v7 için güncellenmeli** (açık iş).
