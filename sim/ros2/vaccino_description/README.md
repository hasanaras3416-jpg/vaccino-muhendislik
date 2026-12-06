# vaccino_description — RViz'de sürüş (ROS 2 Humble / Jazzy)

Araç RViz'de `odom` çerçevesinde sürülür:
- arka tekerler ve ön tekerler kendi yarıçaplarındaki hızla döner,
- ön tekerler Ackermann geometrisiyle döner (iç teker en çok 24,5°),
- süspansiyon eklemleri hızlanma, fren ve virajda yük aktarımıyla basar.

## Kurulum
```bash
mkdir -p ~/vaccino_ws/src && cp -r vaccino_description ~/vaccino_ws/src/
cd ~/vaccino_ws && colcon build --symlink-install && source install/setup.bash
```

## Çalıştırma
| Komut | Ne yapar |
|---|---|
| `ros2 launch vaccino_description surus.launch.py` | Hazır tur, döngüde (≈40 sn): kalkış → 25 km/sa → sola geniş viraj → yavaşlama → sağa keskin dönüş → fren, dur |
| `ros2 launch vaccino_description surus.launch.py mod:=cmd_vel` | `/cmd_vel` ile sürüş. Örnek: `ros2 run teleop_twist_keyboard teleop_twist_keyboard` |
| `ros2 launch vaccino_description display.launch.py` | Model + `joint_state_publisher_gui` kaydırıcıları (eklemleri elle oynatma) |

Yayımlanan konular:
- `/joint_states`: 10 hareketli eklem, 50 Hz.
- `/odom` (`nav_msgs/Odometry`).
- TF `odom → base_link` ve `robot_state_publisher` ile tüm link TF'leri.
- `/robot_description`.

## Model
- `urdf/vaccino.urdf`: REP-103 (x ileri, y sol, z yukarı). `base_link` = arka aks ortasının zemin izdüşümü.
- Hareketli eklemler:
  - `{fl,fr,rl,rr}_suspension`: prismatic, z, −25…+20 mm.
  - `{fl,fr}_steering`: revolute, z, ±24,5°.
  - `{fl,fr,rl,rr}_wheel`: continuous, y.
- Meshler `package://vaccino_description/meshes/…` yolunda (mm, ölçek 0,001).

## Sürüş çekirdeği
`vaccino_description/surus_cekirdek.py` ROS'tan bağımsızdır:
- bisiklet modeli ve Ackermann,
- motor/fren, yuvarlanma ve hava direnci,
- yük aktarımı ve tutunma sınırı (0,9 g).

Test: `python3 -m pytest test`. Aynı senaryo gerçek dinamikle MuJoCo'da `sim/mujoco_surus.py` ile koşar; RViz ile sonuçlar tutarlıdır (v_max 26 / 27 km/sa).

Parametreler `sim/arac_parametreleri.json` ile aynıdır: L 2,0 m, iz 1,01 m, r 0,274 m, 219 kg.
