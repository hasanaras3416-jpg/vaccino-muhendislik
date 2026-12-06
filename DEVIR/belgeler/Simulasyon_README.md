# Vaccino simülasyon modeli (yazılım ekibi için)

Üretim: `python3 src/sim_uret.py` (URDF, MJCF, parametreler) ve `cad run src/sim_meshes.py --stl` (meshler).
Dosyaları elle düzenlemeyin. CAD ya da kütle değişince bu iki komut yeniden çalıştırılır.

| Dosya | Ne için |
|---|---|
| `vaccino.urdf` | ROS 2 / RViz / robot_state_publisher / Gazebo. 14 link, 13 joint (10 hareketli) |
| `vaccino_mjcf.xml` + `scene.xml` | MuJoCo: yay/sönüm, açık diferansiyel, direksiyon ve fren aktüatörleri, IMU ve teker hızı sensörleri |
| `arac_parametreleri.json` | Planlayıcı/kontrolcü parametreleri: geometri, kütle, AM, eylemsizlik, direksiyon, süspansiyon, motor, fren, lastik |
| `meshes/*.stl` | Görsel meshler (mm; dosyalarda ölçek 0,001) |
| `test_sonuclari.json` | MuJoCo dinamik test çıktısı (`cad run src/sim_test.py`) |

## Çerçeve
- REP-103: x ileri, y sol, z yukarı; SI birimleri.
- `base_link` orijini: **arka aks ortasının zemindeki izdüşümü** (Autoware kuralı). Ön aks x = 2,000 m.
- Sabit çerçeveler: `adc_sensor_mount` (çatı, sensör paketi), `cg_link` (yaylanan kütle AM), `on_aks`.
  - Kamera ve LiDAR'ın gerçek yerleri belli olunca buraya link olarak eklenecek.

## Joint'ler
| Joint | Tip | Sınır | Not |
|---|---|---|---|
| `{fl,fr,rl,rr}_suspension` | prismatic, z | −0,025…+0,020 m | + = teker yukarı (basma). MJCF'de yay + sönüm var |
| `{fl,fr}_steering` | revolute, z | ±24,5° | **Ackermann kontrolcüde:** δ_iç = atan(L/(R−t/2)), δ_dış = atan(L/(R+t/2)) |
| `{fl,fr,rl,rr}_wheel` | continuous, y | — | + = ileri yuvarlanma |

MJCF aktüatörleri:
- `motor`: arka iki tekere eşit tork, açık diferansiyel. Değer teker başına N·m, en çok ±32.
- `fl_steer`, `fr_steer`: konum, rad.
- `{c}_fren`: teker başına −150…0 N·m. Kontrolcü dönüş yönüne ters uygular.

## Basitleştirmeler (bilinçli)
- **Süspansiyon:** çift salıncak, düşey kayar mafsal olarak modellendi; teker oranı yay ve sönüm bu mafsalda. Kamber ve toe değişimi, roll merkezi yok.
  - Gerçek kinematik: `out/susp_kinematik.json`. Roll merkezi 49 mm, tümsek direksiyonu ≈0.
- **Direksiyon ekseni:** düşey. Gerçekte 4° kaster ve KPI var.
- **Lastik:** MuJoCo temas sürtünmesi μ = 0,9 ve yuvarlanma direnci Crr = 0,0013. Viraj rijitliği (Cα) bilinmiyor; Michelin'den veri ya da test gerekli. Gazebo/CARLA için bu değer ayrıca girilmeli.
- **Motor devir sınırı modelde yok.** Çıkış en çok 450 dev/dk (47 rad/s ≈ 46 km/sa); kontrolcü tork komutunu bu devirde sıfırlamalı.
- **Gövde (dış kabuk) yok.** 20 kg'lık tahmini kütlesi var, şekli yok; çarpışma yalnız tekerlerde.
- **Sürücü:** gövde mesh'inde ekibin 174 cm Blender modeli (ADC duruşu); kütlesi 70 kg segment modeliyle.
- **Kütleler:** "VARSAYIM" kalemleri `out/kutle_tablosu.json` içinde. Araç tartılınca güncellenecek. Sürücü 70 kg dahil.

## Doğrulama (2 Ara 2026)
`cad urdf validate` ve `cad mujoco check` temiz. MuJoCo testleri (`test_sonuclari.json`):

| Test | Sonuç | Beklenen |
|---|---|---|
| Statik oturma (süspansiyon) | 0 ± 0,1 mm | 0 |
| Ön aks yük payı | %42,6 | %42,6 (kütle tablosu) |
| Tam tork, ilk saniye ivme | 1,03 m/s² | ≈1,09 (dönen kütle hariç) |
| 20 km/sa, Ackermann R = 10 m | R = 10,15 m (hafif önden kayma) | 10 |
| Bu dönüşte yalpa | 1,10° @ 0,31 g | — |
| 30 km/sa'dan fren | 0,86 g | μ ile sınırlı (0,9) |

## Hangi simülatör?
- **ROS 2 / Gazebo:** URDF doğrudan yüklenir. Sürüş için `gz-sim` Ackermann sistemi ya da ros2_control eklentisi eklenmeli. Eklenti ve kontrolcü seçimi kullanılacak yığına bağlı; ekip hangisini kullanıyorsa ona göre eklenir.
- **MuJoCo:** `scene.xml` doğrudan çalışır.
