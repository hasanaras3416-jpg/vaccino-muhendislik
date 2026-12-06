# Vaccino simülasyon modeli — v7 (iz 1080 + GT kabuk + gerçek sensör çerçeveleri)

> Önceki model (`sim/`): v3.2 geometrisi, iz 1010, kabuk yok, tek bir genel sensör noktası (`adc_sensor_mount`).
> Bu klasör, aracın 5 Aralık 2026 itibarıyla güncel hâline (v7) göre üretildi. Üretici betikler:
> - `src/sim_uret_v7.py`: URDF, MJCF ve parametreler.
> - `src/sim_meshes_v7.py --stl`: Meshler.

## Dosyalar
| Dosya | Ne için |
|---|---|
| `vaccino.urdf` | ROS 2 / RViz / Gazebo |
| `vaccino_mjcf.xml` + `scene.xml` | MuJoCo |
| `arac_parametreleri.json` | Planlayıcı ve kontrolcü parametreleri. **Sensör konumları, aktüatör dinamiği ve kütle burada** |
| `meshes/*.stl` | `govde` (şase + iç donanım + süspansiyon), **`kabuk`** (v7 dış kabuk + camlar + sensörler; ayrı görsel), 4 teker, 4 dingil |

Çerçeve, eski modelle aynı:
- REP-103: x ileri, y sol, z yukarı. Birimler SI.
- `base_link`: Arka aks ortasının zemine izdüşümü.
- Şaseden ROS'a dönüşüm: x = (2475 − X)/1000, y = Z/1000, z = (Y + 159)/1000.

## v3.2 → v7 değişiklikleri
| Konu | v3.2 (`sim/`) | **v7 (`sim_v7/`)** |
|---|---|---|
| İz (ön/arka) | 1,010 m | **1,080 m** |
| Süspansiyon noktaları | v1 | **v5** (salıncaklar 230/199 mm, bump steer ≈0) |
| Yay / teker oranı | 250/350 lb/in → 8,5 / 11,2 kN/m | **350/475 lb/in (öneri) → 8,5 / 11,2 kN/m** (iz büyüdü, amortisör oranı düştü; teker oranı aynı tutuldu) |
| Dönüş | dış 21,6°, R ≈ 5,4 m | Kremayer ±48 mm'de iç 23,6° / dış 20,7°, **dış teker R = 5,65 m**. Stoper ±24,5° |
| Dış ölçüler | 2,83 × 1,23 × 1,14 m (şase) | **3,232 × 1,222 × 1,210 m** (kabuklu, LiDAR dahil). Burun x = +2,599, kuyruk x = −0,630 |
| Sensörler | tek nokta | **lidar_link, zed2i_link, ayna_kamera_sol/sag_link, gps_anten_link, imu_link** (aşağıda) |
| Aktüatörler | anlık | **Direksiyon ve fren birinci derece gecikmeli** (MJCF filtre dinamiği) |
| Aerodinamik | CdA 0,25 (kabuk yok) | **CdA 0,30** [VARSAYIM; ön alan ≈1,0 m², Cd ≈0,30] |
| Görsel | şase | Şase + **kabuk mesh'i** (ayrı dosya) |

## Sensör çerçeveleri (`base_link`'e göre, m)
| Çerçeve | x | y | z | Kaynak |
|---|---|---|---|---|
| `lidar_link` (Hesai JT128, pencere merkezi) | 0,705 | 0 | **1,178** | v7 CAD, tavan sensör tacı |
| `zed2i_link` (ZED 2i, ileri bakar) | 0,872 | 0 | 1,103 | v7 CAD, tavanın önü |
| `ayna_kamera_sol_link` / `_sag_link` | 1,348 | ±0,584 | 0,719 | v7 CAD, A direği dibi |
| `gps_anten_link` | 0,475 | 0 | 1,099 | **VARSAYIM:** tavanın arkası |
| `imu_link` | 0,775 | 0 | 0,199 | **VARSAYIM:** taban, ağırlık merkezine yakın |

**Yazılım ekibi için önemli:**
- LiDAR tavanda ~1,18 m yükseklikte. Kaputun ve kabuk kenarlarının LiDAR'ın alt görüş alanına girip girmediğini `meshes/kabuk.stl` ile Gazebo'da test edin. Gerekirse öz-görüş maskesi ya da kırpma kutusu kullanın.
- GPS ve IMU konumları tahmini. Gerçek montaj yeri belli olunca `src/sim_uret_v7.py` içindeki `SENSOR` sözlüğü güncellenip betik yeniden çalıştırılmalı.

## Aktüatör dinamiği [VARSAYIM; donanım gelince ölçülecek]
| | Değer | Nerede uygulanır |
|---|---|---|
| Direksiyon zaman sabiti | 0,10 s | MJCF `position timeconst` |
| Direksiyon en yüksek hız | 60 °/s (teker) | **Kontrolcü / köprü düğümü** (MuJoCo'da hız sınırı yok) |
| Fren ölü zamanı | 0,15 s | **Kontrolcü / köprü düğümü** |
| Fren zaman sabiti | 0,20 s | MJCF `general dyntype=filter` |
| Motor tork zaman sabiti | 0,03 s | Bilgi amaçlı |

**Neden önemli:** "Çizgiden önceki 3,5 m'de tam dur" görevi bu gecikmelere doğrudan bağlı. Simülasyonda tekerlere anında tork uygulanırsa sahada durma mesafesi kayar. Örnek: 15 km/sa'da 0,15 s ölü zaman ≈0,6 m ek mesafe.

## Değişmeyenler ve bilinçli basitleştirmeler
Eski modelle aynı:
- Çift salıncak, düşey kayar mafsal olarak modellendi.
- Direksiyon ekseni düşey; Ackermann kontrolcüde hesaplanıyor.
- Lastik viraj rijitliği (Cα) bilinmiyor.
- Motor devir sınırı kontrolcüde uygulanmalı: 47 rad/s, ≈46 km/sa.
- Kütle tablosu v3.2'den; kabuk 20 kg tahminle içinde. v7 kabuk kütlesi henüz kesin değil.

## Sağlamlık testi (`test_mujoco.py`, 6 Aralık 2026, MuJoCo 3)
| Kontrol | Sonuç |
|---|---|
| Statik oturma (3 s) | Dört süspansiyonda −0,27 … −0,37 mm ✓ |
| Hızlanma (20 N·m/teker, 6 s) | 13,3 km/sa |
| Tam direksiyonda dönüş (gövde merkezi) | R ≈ 5,45 m (dış teker ≈5,65 m ile tutarlı) |
| Frenleme 15 km/sa → 0 (60 N·m/teker, τ 0,2 s, ölü zaman yok) | 3,04 m, 1,29 s |
| Sayısal kararlılık | ✓ |

**Düzeltme:** `meshes/govde.stl` 339.583 üçgendi. MuJoCo mesh başına en fazla 200.000 üçgen kabul ettiği için model yüklenmiyordu. 150.000'e seyreltildi (`araclar/stl_seyrelt.py`); `src/sim_meshes_v7.py` artık bunu otomatik yapıyor.
