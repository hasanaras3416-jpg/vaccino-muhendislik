"""Salıncak FEA, küresel mafsallı: iç pivotlar GE 10 E gibi üç yönde konumu tutar, dönmeyi serbest bırakır (LF/UF'de yalnız x dönmesi tutulur, tepkisi ≈0 olmalı).
Rotil yuvası bandı rijit, kuvvet merkezinden. python3 araclar/salincak_mafsal_fea.py ad ki sıra [mesh]  Önce salincak_fea_v13b mantığıyla ağ/deck üretir."""
import sys, json, subprocess, os, re, numpy as np
ad, ki, i = sys.argv[1], sys.argv[2], int(sys.argv[3]); ms = sys.argv[4] if len(sys.argv) > 4 else "4"; O = "out/v13/salincak"
D = json.load(open("out/susp_kinematik_v5.json")); h = {k: np.array(v, float) for k, v in D[ad]["hardpoint"].items()}; Y = json.load(open("out/v13/porya/yukler.json")); F = f"{O}/{ki}_{ad}.step"; ESKI = os.environ.get("ESKI_STEP"); F = ESKI or F
dl = ("3g_cukur+0.8g_fren", "3g+1.2g_yanal", "1g_fren") if ki == "alt" else ("1g_fren", "1.2g_viraj_dis"); du = dl[i]; P1, P2, J = [h[k] for k in (("LF", "LR", "LBJ") if ki == "alt" else ("UF", "UR", "UBJ"))]; Jn = "LBJ" if ki == "alt" else "UBJ"
o = f"{O}/{'eski_' if ESKI else ''}mafsal_{ki}_{ad}_{re.sub('[^0-9a-z.]', '_', du)}"; os.makedirs(o, exist_ok=True)
yz = json.loads(subprocess.run(["cad", "step", "solve", F, "--json"], capture_output=True, text=True).stdout)["faces"]; sl = [(x["ref"], x["area_mm2"], np.array(x["center_mm"])) for x in yz if x["surface"] == "cylinder"]
yak = lambda p, r, a, b: [x[0] for x in sl if np.linalg.norm(x[2] - p) < r and a < x[1] < b]
piv = (yak(P1, 6, 1900, 2400) + yak(P2, 6, 1900, 2400)) if ESKI else yak(P1, 1, 340, 375) + yak(P2, 1, 340, 375); sh = yak(h["SH_L"], 25, *((100, 145) if ESKI else (185, 215))) if ki == "alt" else []; assert len(piv) == 2 and (ki == "ust" or len(sh) == 2), (piv, sh)
Fk = -np.array(Y[f"{ad}|{du}"][Jn]); c = 0; L = []; e = np.array([1.0, 0, 0])
if ki == "alt":
    us = h["SH_U"] - h["SH_L"]; us /= np.linalg.norm(us); c = -np.dot(np.cross(J - P1, Fk), e) / np.dot(np.cross(h["SH_L"] - P1, us), e); L = [dict(faces=sh, type="force", vector_N=(c * us).tolist())]
else: L = [dict(faces=yak(J, 1, 340, 375), type="force", vector_N=[0, 0, 1.0])]
json.dump(dict(material=dict(name="E355", E_MPa=210000, nu=.3, yield_MPa=355), margin=1.0, fixtures=[dict(faces=piv, type="fixed")], loads=L, mesh=dict(size_mm=float(ms))), open(o + "/c.json", "w"))
r = subprocess.run(["cad", "step", "solve", F, "--study", o + "/c.json", "--deck", "--out", o, "--json"], capture_output=True, text=True); assert os.path.exists(o + "/ccx.inp"), r.stdout[:500] + r.stderr[:500]
T = open(o + "/ccx.inp").read().split("\n"); b = {}; bas = None; xyz = {}; cl = []; cur = ""
for ln in T:
    if ln.startswith("*"): cur = ln.split(",")[0]; continue
    if cur == "*NODE": q = ln.split(","); xyz[int(q[0])] = [float(v) for v in q[1:4]]
    elif cur == "*CLOAD": cl.append(ln)
ids = np.array(list(xyz)); X = np.array([xyz[k] for k in ids]); K = h["UBJ"] - h["LBJ"]; K /= np.linalg.norm(K)
def bant(p, ek): d = X - p; ax = d @ ek; rr = np.linalg.norm(d - np.outer(ax, ek), axis=1); return ids[(abs(ax) < 3.01) & (abs(rr - 9.5) < .06)]
n0 = int(ids.max()); g = [T[k] for k in range(len(T))]; k0 = next(k for k, l in enumerate(g) if l.startswith("*STEP")); ks = next(k for k, l in enumerate(g) if l.startswith("*NSET, NSET=NHELD")); on = g[:ks]; ek = []; BC = []
for m, (p, a) in enumerate(((P1, e), (P2, e), (J, K))):
    q = bant(p, a); assert len(q) > 20, (m, len(q)); R, Z = n0 + 2 * m + 1, n0 + 2 * m + 2
    ek += ["*NODE", f"{R}, {p[0]}, {p[1]}, {p[2]}", f"{Z}, {p[0]}, {p[1]}, {p[2]}", f"*NSET, NSET=RB{m}"] + [", ".join(map(str, q[t:t + 12])) + "," for t in range(0, len(q), 12)] + [f"*RIGID BODY, NSET=RB{m}, REF NODE={R}, ROT NODE={Z}"]
    if m < 2: BC.append(f"{R}, 1, 3, 0.")
    if m == 0: BC.append(f"{Z}, 1, 1, 0.")
Rj = n0 + 5; cl2 = ([l for l in cl if l.strip()] if ki == "alt" else []) + [f"{Rj}, {t + 1}, {Fk[t]:.6e}" for t in range(3)]
s = "\n".join(on + ek + [f"*NSET, NSET=NR", f"{n0 + 1}, {n0 + 2}, {n0 + 3}", "*STEP", "*STATIC", "*BOUNDARY"] + BC + ["*CLOAD"] + cl2 + ["*NODE FILE", "U", "*EL FILE", "S", "*NODE PRINT, NSET=NR", "RF", "*END STEP", ""]); open(o + "/m.inp", "w").write(s)
r = subprocess.run(["cad", "run", "ccx", "-i", "m"], cwd=o, capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": "1"}); assert os.path.exists(o + "/m.frd"), r.stdout[-800:]
S, U, m = {}, {}, None
for l in open(o + "/m.frd"):
    if l.startswith(" -4"): m = l.split()[1]
    elif l.startswith(" -3"): m = None
    elif l.startswith(" -1") and m in ("STRESS", "DISP"): n = int(l[3:13]); (S if m == "STRESS" else U)[n] = [float(l[13 + 12 * t:25 + 12 * t]) for t in range(6 if m == "STRESS" else 3)]
n = np.array([k for k in S if k <= n0]); s = np.array([S[k] for k in n]); vm = np.sqrt(.5 * ((s[:, 0] - s[:, 1]) ** 2 + (s[:, 1] - s[:, 2]) ** 2 + (s[:, 2] - s[:, 0]) ** 2) + 3 * (s[:, 3:] ** 2).sum(1)); x = np.array([xyz[k] for k in n]); np.savez(o + "/vm.npz", x=x, vm=vm)
print(ad, ki, du, "amortisör", round(c), "sehim", round(max(np.linalg.norm(U[k]) for k in n), 3), "| tepe", round(vm.max(), 1), "SF", round(355 / vm.max(), 2)); q = np.argsort(-vm); al = []
for t in q:
    if all(np.linalg.norm(x[t] - x[z]) > 12 for z in al): al.append(t); print("    ", round(vm[t], 1), x[t].round(1).tolist())
    if len(al) == 7: break
print("   tepki", [l.split() for l in open(o + "/m.dat") if l.strip() and l.split()[0].isdigit()])
for a in ("m.frd", "m.inp", "ccx.inp", "m.dat", "m.sta", "m.cvg", "spooles.out", "m.12d", "result.glb"):
    if os.path.exists(f"{o}/{a}"): os.remove(f"{o}/{a}")
