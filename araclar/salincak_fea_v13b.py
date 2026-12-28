"""V13 salıncak FEA (src/salincak_v13.py). python3 araclar/salincak_fea_v13b.py {on|arka} {alt|ust} [mesh_mm] [durum sırası]   Önce: cad run --with scipy src/salincak_v13.py
Yük: araclar/porya_yuk_revh.py; GE 10 E oturma bantları (Ø19, segmanlar arası 6 mm) iç pivotta sabit, rotilde kuvvet; amortisör kuvveti pivot ekseni moment dengesinden. E355+N / S355: 355 MPa."""
import sys, json, subprocess, os, re, numpy as np
ad, ki = sys.argv[1:3]; ms = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0; O = "out/v13/salincak"; D = json.load(open("out/susp_kinematik_v5.json")); h = {k: np.array(v, float) for k, v in D[ad]["hardpoint"].items()}; Y = json.load(open("out/v13/porya/yukler.json")); F = f"{O}/{ki}_{ad}.step"
yz = json.loads(subprocess.run(["cad", "step", "solve", F, "--json"], capture_output=True, text=True).stdout)["faces"]; sl = [(x["ref"], x["area_mm2"], np.array(x["center_mm"])) for x in yz if x["surface"] == "cylinder"]
yak = lambda p, r, a, b: [x[0] for x in sl if np.linalg.norm(x[2] - p) < r and a < x[1] < b]
P1, P2, J = ("LF", "LR", "LBJ") if ki == "alt" else ("UF", "UR", "UBJ"); piv = yak(h[P1], 1, 340, 375) + yak(h[P2], 1, 340, 375); lb = yak(h[J], 1, 340, 375); sh = yak(h["SH_L"], 25, 185, 215) if ki == "alt" else []
assert len(piv) == 2 and len(lb) == 1 and (ki == "ust" or len(sh) == 2), (piv, lb, sh, [(x[1], x[2].round().tolist()) for x in sl])
e = h[P2] - h[P1]; e /= np.linalg.norm(e); us = h["SH_U"] - h["SH_L"]; us /= np.linalg.norm(us); dl = ("3g_cukur+0.8g_fren", "3g+1.2g_yanal", "1g_fren") if ki == "alt" else ("1g_fren", "1.2g_viraj_dis")
for du in (dl if len(sys.argv) < 5 else [dl[int(sys.argv[4])]]):
    Fk = -np.array(Y[f"{ad}|{du}"][J]); L = [dict(faces=lb, type="force", vector_N=Fk.round(1).tolist())]; c = 0
    if ki == "alt": c = -np.dot(np.cross(h[J] - h[P1], Fk), e) / np.dot(np.cross(h["SH_L"] - h[P1], us), e); L.append(dict(faces=sh, type="force", vector_N=(c * us).round(1).tolist()))
    st = dict(material=dict(name="E355+N", E_MPa=210000, nu=.3, yield_MPa=355), margin=1.01, fixtures=[dict(faces=piv, type="fixed")], loads=L, mesh=dict(size_mm=ms)); o = f"{O}/fea_{ki}_{ad}_{re.sub('[^0-9a-z.]', '_', du)}"; os.makedirs(o, exist_ok=True); json.dump(st, open(o + "/c.json", "w"))
    r = subprocess.run(["cad", "step", "solve", F, "--study", o + "/c.json", "--out", o, "--json"], capture_output=True, text=True); d = json.loads(r.stdout or "{}"); m = d.get("measurements", {})
    print(ad, ki, du, "amortisör", round(c), (str(d.get("error") or "") + r.stderr)[:300] if not m else "", {k: m.get(k) for k in ("max_von_mises_MPa", "max_von_mises_at_mm", "safety_factor", "max_displacement_mm")}, flush=True)
