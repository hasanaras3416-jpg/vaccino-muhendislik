"""Yüz listesinden (cad step solve <step>) çalışma dosyası üretir: pivot delikleri (Ø19, LF/LR) sabit, rotil deliği LBJ yükü,
amortisör kulak delikleri (Ø10,4, SH_L yakını) amortisör kuvveti. Kullanım: python3 calisma_yap.py liste.txt calisma_X.json"""
import re, json, sys, numpy as np
Y = json.load(open("yukler.json"))["durumlar"]["3g_cukur_0.8g_fren_zarf"]
H = json.load(open("../../susp_kinematik.json"))["arka"]["hardpoint"]
F = []
for l in open(sys.argv[1]):
    m = re.search(r"(alt_salincak_arka/face \d+)\s+([\d.]+) mm\^2\s+at \(([-\d.]+), ([-\d.]+), ([-\d.]+)\)\s+cylinder", l)
    if m: F.append((m[1], float(m[2]), np.array([float(m[3]), float(m[4]), float(m[5])])))
yak = lambda p, r: [f for f in F if np.linalg.norm(f[2] - p) < r]
piv = [f[0] for k in ("LF", "LR") for f in yak(np.array(H[k]), 6) if 2000 < f[1] < 2300]
lbj = [f[0] for f in yak(np.array(H["LBJ"]), 6) if 380 < f[1] < 440]
sh = [f[0] for f in yak(np.array(H["SH_L"]), 25) if 120 < f[1] < 140]
assert len(piv) == 2 and len(lbj) == 1 and len(sh) == 2, (piv, lbj, sh)
c = dict(material=dict(name="E355+N / S355", E_MPa=210000, nu=0.3, yield_MPa=355, density_t_per_mm3=7.85e-09), margin=2,
         fixtures=[dict(faces=piv, type="fixed")],
         loads=[dict(faces=lbj, type="force", vector_N=Y["LBJ_salincaga_N"]), dict(faces=sh, type="force", vector_N=Y["amortisor_salincaga_N"])],
         mesh=dict(size_mm=4))
json.dump(c, open(sys.argv[2], "w"), indent=1); print(piv, lbj, sh)
