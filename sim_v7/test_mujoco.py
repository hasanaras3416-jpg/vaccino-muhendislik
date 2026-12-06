"""sim_v7 sağlamlık testi (MuJoCo ≥3): oturma, hızlanma, tam direksiyon dönüşü, 15 km/sa frenleme. Çalıştır: cd sim_v7 && python3 test_mujoco.py"""
import mujoco, numpy as np, json
m = mujoco.MjModel.from_xml_path("scene.xml"); d = mujoco.MjData(m)
A = {mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_ACTUATOR, i): i for i in range(m.nu)}
J = lambda n: m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, n)]
def adim(t):
    for _ in range(int(t / m.opt.timestep)): mujoco.mj_step(m, d)
R = {}
mujoco.mj_resetData(m, d); adim(3.0)
R["oturma_mm"] = {k: round(1000 * d.qpos[J(k + "_suspension")], 2) for k in ("fl", "fr", "rl", "rr")}
R["govde_z_m"] = round(float(d.qpos[2]), 4)
R["toplam_kutle_kg"] = round(float(sum(m.body_mass)), 1)
# hızlanma: 20 N·m/teker, 6 s
d.ctrl[A["motor"]] = 20.0; adim(6.0); v = np.linalg.norm(d.qvel[:2]); R["hiz_6s_kmh"] = round(3.6 * v, 1)
# dönüş: tam direksiyon, sabit düşük hız
d.ctrl[A["motor"]] = 6.0; d.ctrl[A["fl_steer"]] = d.ctrl[A["fr_steer"]] = 0.38; adim(4.0)
P = []
for _ in range(400): adim(0.02); P.append(d.qpos[:2].copy())
P = np.array(P); c = P.mean(0); R["donus_yaricapi_govde_m"] = round(float(np.mean(np.linalg.norm(P - c, axis=1))), 2)
# frenleme: düz, 15 km/sa civarından
mujoco.mj_resetData(m, d); adim(2.0); d.ctrl[A["motor"]] = 20.0
while np.linalg.norm(d.qvel[:2]) < 15 / 3.6 and d.time < 30: adim(0.01)
v0 = np.linalg.norm(d.qvel[:2]); x0 = d.qpos[:2].copy(); d.ctrl[A["motor"]] = 0
for n in ("fl_fren", "fr_fren", "rl_fren", "rr_fren"): d.ctrl[A[n]] = -60.0 * np.sign(d.qvel[m.jnt_dofadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, n.replace("fren", "wheel"))]] or 1)
t0 = d.time
while np.linalg.norm(d.qvel[:2]) > 0.05 and d.time - t0 < 10: adim(0.005)
R["fren"] = dict(v0_kmh=round(3.6 * v0, 1), durma_m=round(float(np.linalg.norm(d.qpos[:2] - x0)), 2), sure_s=round(d.time - t0, 2), not_="60 N·m/teker, filtre τ 0,2 s; ölü zaman yok")
R["kararli"] = bool(np.all(np.isfinite(d.qpos)))
print(json.dumps(R, ensure_ascii=False, indent=1))
