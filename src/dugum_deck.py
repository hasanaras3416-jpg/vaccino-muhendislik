"""cad'in ürettiği CalculiX girdisini (kuvvet-yalnız) alır, 6 saplama ucunu *RIGID BODY ile referans düğümlere bağlar,
taban rayı ucunu tam sabitler, diğer 5 uca kiriş modelinden gelen kuvvet + momenti uygular.
Kullanım: python3 dugum_deck.py base.inp out.inp"""
import sys, json, re, numpy as np
base, out = sys.argv[1], sys.argv[2]
L = json.load(open("out/dugum_yukleri.json"))["saplama"]
C = np.array([1150.0, 0, 600.0])
DIRS = {"gecis_capraz": [-0.736, 0, -0.677], "enine": [0, 0, -1], "taban_rayi": [1, 0, 0],
        "dikme": [0, 1, 0], "x_capraz": [0.64, 0, -0.768], "esik_capraz": [0.857, 0.514, 0]}
txt = open(base).read().split("\n")
i_node = txt.index("*NODE, NSET=NALL"); i_el = next(i for i, l in enumerate(txt) if l.startswith("*ELEMENT"))
ids, xyz = [], []
for l in txt[i_node+1:i_el]:
    p = l.split(","); ids.append(int(p[0])); xyz.append([float(v) for v in p[1:4]])
ids = np.array(ids); xyz = np.array(xyz); nmax = ids.max()
sets = {}
for k, d in DIRS.items():
    d = np.array(d) / np.linalg.norm(d); e = C + d * 150.0
    on = np.abs((xyz - e) @ d) < 1e-3
    rad = np.linalg.norm((xyz - e) - np.outer((xyz - e) @ d, d), axis=1)
    sel = ids[on & (rad < 15.05)]; assert len(sel) > 20, (k, len(sel)); sets[k] = (sel, e)
i_step = txt.index("*STEP")
head = txt[:i_step]
# ek düğümler
extra = ["*NODE, NSET=NREF"]; ref = {}
for j, (k, (sel, e)) in enumerate(sets.items()):
    r, q = nmax + 1 + 2*j, nmax + 2 + 2*j; ref[k] = (r, q)
    extra += [f"{r}, {e[0]:.6f}, {e[1]:.6f}, {e[2]:.6f}", f"{q}, {e[0]:.6f}, {e[1]:.6f}, {e[2]:.6f}"]
for k, (sel, e) in sets.items():
    extra.append(f"*NSET, NSET=U_{k.upper()}")
    extra += [", ".join(map(str, sel[i:i+10])) for i in range(0, len(sel), 10)]
    extra.append(f"*RIGID BODY, NSET=U_{k.upper()}, REF NODE={ref[k][0]}, ROT NODE={ref[k][1]}")
step = ["*STEP", "*STATIC, SOLVER=ITERATIVE CHOLESKY", "*BOUNDARY"]
r, q = ref["taban_rayi"]; step += [f"{r}, 1, 3, 0.", f"{q}, 1, 3, 0."]
step.append("*CLOAD")
for k, (r, q) in ref.items():
    if k == "taban_rayi": continue
    F, Mo = L[k]["F_N"], L[k]["M_Nmm"]
    step += [f"{r}, {i+1}, {F[i]:.6e}" for i in range(3)] + [f"{q}, {i+1}, {Mo[i]:.6e}" for i in range(3)]
step += ["*NODE PRINT, NSET=NREF, TOTALS=NO, GLOBAL=YES", "RF", "*EL PRINT, ELSET=PART0", "S", "*END STEP"]
open(out, "w").write("\n".join(head + extra + step) + "\n")
print("yazıldı", out, {k: len(v[0]) for k, v in sets.items()})
