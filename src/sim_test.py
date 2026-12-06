"""Vaccino MJCF dinamik testleri: oturma (statik denge), düz çekiş (hız/ivme), sabit direksiyonla dönüş, frenleme.
cad run src/sim_test.py"""
import json, math, numpy as np, mujoco
m = mujoco.MjModel.from_xml_path("sim/scene.xml"); d = mujoco.MjData(m)
P = json.load(open("sim/arac_parametreleri.json"))
def j(n): return m.joint(n)
def q(n): return d.qpos[m.jnt_qposadr[j(n).id]]
def act(n): return m.actuator(n).id
mujoco.mj_resetDataKeyframe(m, d, 0)
sonuc = {}
# 1) oturma
for _ in range(3000): mujoco.mj_step(m, d)
oturma = {c: round(q(f"{c}_suspension") * 1000, 1) for c in ("fl", "fr", "rl", "rr")}
govde_z = d.qpos[2]
sonuc["1_oturma_susp_mm (0 = tasarım konumu)"] = oturma
sonuc["1_govde_cokmesi_mm"] = round(govde_z * 1000, 1)
tz = sum(d.sensordata[:0]) if False else None
# tekerlek normal kuvvetleri → aks dağılımı
F = {}
for i in range(d.ncon):
    c = d.contact[i]; f6 = np.zeros(6); mujoco.mj_contactForce(m, d, i, f6)
    b = m.body(m.geom_bodyid[c.geom1] if m.geom_bodyid[c.geom1] != 0 else m.geom_bodyid[c.geom2]).name
    F[b[:2]] = F.get(b[:2], 0) + f6[0]
on = (F.get("fl", 0) + F.get("fr", 0)); top = sum(F.values())
sonuc["1_on_aks_yuzde (tablo %.1f)" % (100 * P["kutle"]["on_aks_kg"] / P["kutle"]["toplam_kg"])] = round(100 * on / top, 1)
sonuc["1_toplam_tepki_N (beklenen %.0f)" % (P["kutle"]["toplam_kg"] * 9.81)] = round(top, 1)
# 2) düz çekiş: tam tork 10 s
d.ctrl[act("motor")] = 32.0
v = []
for k in range(10000):
    mujoco.mj_step(m, d)
    if k % 1000 == 999: v.append(round(d.qvel[0] * 3.6, 1))
sonuc["2_hiz_kmh_her_saniye (tam tork 2x32 N·m, sınırsız devir)"] = v
a_bek = 64 / P["geometri"]["teker_yaricapi_yuklu_m"] / P["kutle"]["toplam_kg"]
sonuc["2_ilk_saniye_ivme_m_s2 (beklenen ≈ %.2f, dönen kütle hariç)" % a_bek] = round(v[0] / 3.6, 2)
# 3) sabit hız ~20 km/h'de sabit direksiyon (Ackermann) → dönüş yarıçapı
mujoco.mj_resetDataKeyframe(m, d, 0)
for _ in range(2000): mujoco.mj_step(m, d)
L, t = P["geometri"]["dingil_mesafesi_m"], P["geometri"]["iz_on_m"]; Rh = 10.0
di, do = math.atan(L / (Rh - t / 2)), math.atan(L / (Rh + t / 2))   # sola dönüş: sol iç
d.ctrl[act("fl_steer")] = di; d.ctrl[act("fr_steer")] = do
hedef = 20 / 3.6; xs = []
for k in range(15000):
    vx = math.hypot(d.qvel[0], d.qvel[1]); d.ctrl[act("motor")] = float(np.clip(60 * (hedef - vx), -32, 32))
    mujoco.mj_step(m, d)
    if k > 9000: xs.append(d.qpos[:2].copy())
xs = np.array(xs); c = xs.mean(0)
A_ = np.c_[2 * xs, np.ones(len(xs))]; bb = (xs ** 2).sum(1); sol = np.linalg.lstsq(A_, bb, rcond=None)[0]
r = math.sqrt(sol[2] + sol[0] ** 2 + sol[1] ** 2)
sonuc[f"3_donus_yaricapi_m (hedef arka aks {Rh} m, 20 km/sa)"] = round(r, 2)
sonuc["3_yanal_ivme_g"] = round(hedef ** 2 / r / 9.81, 3)
sonuc["3_govde_yalpa_derece"] = round(math.degrees(math.asin(2 * (d.qpos[3] * d.qpos[4] + d.qpos[5] * d.qpos[6]))), 2)
# 4) frenleme 30 km/sa → 0
mujoco.mj_resetDataKeyframe(m, d, 0); d.ctrl[:] = 0
for _ in range(1000): mujoco.mj_step(m, d)
d.qvel[0] = 30 / 3.6
for c_ in ("fl", "fr", "rl", "rr"): d.qvel[m.jnt_dofadr[j(f"{c_}_wheel").id]] = -30 / 3.6 / 0.274 * 0 + (30 / 3.6) / 0.274
tt = 0
while d.qvel[0] > 0.05 and tt < 10:
    for c_ in ("fl", "fr", "rl", "rr"):
        w = d.qvel[m.jnt_dofadr[j(f"{c_}_wheel").id]]
        d.ctrl[act(f"{c_}_fren")] = -150 * float(np.clip(w * 5, 0, 1)) if w > 0 else 0.0
    mujoco.mj_step(m, d); tt += m.opt.timestep
sonuc["4_fren_30kmh_durma_suresi_s"] = round(tt, 2); sonuc["4_ortalama_yavaslama_g"] = round(30 / 3.6 / tt / 9.81, 2)
print(json.dumps(sonuc, ensure_ascii=False, indent=1))
json.dump(sonuc, open("sim/test_sonuclari.json", "w"), ensure_ascii=False, indent=1)
