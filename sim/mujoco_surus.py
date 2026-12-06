# /// script
# dependencies = ["mujoco", "numpy"]
# ///
"""MuJoCo sürüş: RViz düğümüyle aynı tur senaryosu (kalkış, geniş viraj, yavaşlama, keskin dönüş, fren) gerçek dinamikle.
Aktüatörler: motor (teker başına N·m, açık diferansiyel), fl/fr_steer (Ackermann, rad), {c}_fren (−N·m).
Kullanım:  python sim/mujoco_surus.py            # başsız, sim/surus_iz.csv yazar
           python sim/mujoco_surus.py --izle     # mujoco.viewer ile canlı izleme (ekran gerekir)"""
import sys, math, csv
from pathlib import Path
import numpy as np, mujoco
KOK = Path(__file__).resolve().parent
sys.path.insert(0, str(KOK / "ros2" / "vaccino_description"))
from vaccino_description.surus_cekirdek import ackermann, senaryo_komutu, SENARYO, P as PC

m = mujoco.MjModel.from_xml_path(str(KOK / "scene.xml")); d = mujoco.MjData(m)
A = {n: m.actuator(n).id for n in ("motor", "fl_steer", "fr_steer", "fl_fren", "fr_fren", "rl_fren", "rr_fren")}
mujoco.mj_resetDataKeyframe(m, d, 0)
for _ in range(1500): mujoco.mj_step(m, d)               # oturma
T = sum(s[0] for s in SENARYO); dt = m.opt.timestep
def kontrol(t):
    tork, fren_g, delta = senaryo_komutu(t)
    dl, dr = ackermann(delta)
    d.ctrl[A["motor"]] = min(32.0, tork / 2)                # teker başına
    d.ctrl[A["fl_steer"]], d.ctrl[A["fr_steer"]] = dl, dr
    Tf = fren_g * PC["m"] * 9.81 * PC["r"] / 4               # teker başına fren torku
    for c in ("fl", "fr", "rl", "rr"):                        # yalnız ileri dönen tekere, durunca sıfır (geri itmez)
        w = d.qvel[m.jnt_dofadr[m.joint(f"{c}_wheel").id]]
        d.ctrl[A[f"{c}_fren"]] = -min(150.0, Tf) * float(np.clip(w * 5, 0, 1)) if w > 0 else 0.0
iz = []
def adim(t):
    kontrol(t); mujoco.mj_step(m, d)
    v = float(np.linalg.norm(d.qvel[:2]))
    yaw = math.atan2(2 * (d.qpos[3] * d.qpos[6] + d.qpos[4] * d.qpos[5]), 1 - 2 * (d.qpos[5] ** 2 + d.qpos[6] ** 2))
    return v, yaw
if "--izle" in sys.argv:
    import mujoco.viewer, time
    with mujoco.viewer.launch_passive(m, d) as w:
        t = 0.0
        while w.is_running():
            t0 = time.time(); adim(t % T); t += dt; w.sync()
            time.sleep(max(0.0, dt - (time.time() - t0)))
else:
    t = 0.0; k = 0
    while t < T:
        v, yaw = adim(t); t += dt; k += 1
        if k % int(0.1 / dt) == 0: iz.append((round(t, 2), round(d.qpos[0], 3), round(d.qpos[1], 3), round(math.degrees(yaw), 1), round(v * 3.6, 2)))
    with open(KOK / "surus_iz.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["t_s", "x_m", "y_m", "yaw_derece", "hiz_kmh"]); w.writerows(iz)
    vmax = max(r[4] for r in iz)
    print(f"senaryo {T:.0f} s: v_max {vmax:.1f} km/sa, son hız {iz[-1][4]:.2f} km/sa, son konum ({iz[-1][1]:.1f}, {iz[-1][2]:.1f}) m, yaw {iz[-1][3]:.0f}°")
