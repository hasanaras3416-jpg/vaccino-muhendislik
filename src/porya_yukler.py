"""Porya FEA yükleri: dikme (porya+teker) statiğinden mafsal kuvvet vektörleri (poryaya etkiyen).
Fren: tork kaliperden; pad yarıçapı 68 mm, kaliper +x tarafında, kuvvet +y (ileri giderken disk orada yukarı döner)."""
import json, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("s", "src/suspansiyon.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
src = open("src/susp_yukler.py").read().split("def coz(")[0]
ns = {"__name__": "y"}; exec(compile(src, "y", "exec"), ns)
D = json.load(open("out/susp_kinematik.json"))
H_CG = 0.418    # Michelin lastikle +24 mm
ns["H_CG"] = H_CG
out = {}
for ad in ("on", "arka"):
    hp = D[ad]["hardpoint"]; h = {k: np.array(v, float) for k, v in hp.items()}; k = S.Kose(hp, ad); p = k.poz(0.0)
    CP, LBJ, UBJ, TRo = p["CP"], h["LBJ"], h["UBJ"], h["TRo"]
    u_uf = (h["UF"]-UBJ)/np.linalg.norm(h["UF"]-UBJ); u_ur = (h["UR"]-UBJ)/np.linalg.norm(h["UR"]-UBJ); u_tr = (h["TRi"]-TRo)/np.linalg.norm(h["TRi"]-TRo)
    out[ad] = {}
    for nm, Fcp in ns["durumlar"](ad).items():
        if nm not in ("3g çukur", "viraj 1.2g (dış teker)", "fren 1g"): continue
        Fcp = np.array(Fcp, float)
        M = np.zeros((6, 6)); rhs = np.zeros(6)
        cols = [(LBJ, np.eye(3)[0]), (LBJ, np.eye(3)[1]), (LBJ, np.eye(3)[2]), (UBJ, u_uf), (UBJ, u_ur), (TRo, u_tr)]
        for j, (pt, d) in enumerate(cols): M[:3, j] = d; M[3:, j] = np.cross(pt - LBJ, d)
        rhs[:3] = -Fcp; rhs[3:] = -np.cross(CP - LBJ, Fcp); x = np.linalg.solve(M, rhs)
        F_lbj = x[:3]; F_ubj = x[3]*u_uf + x[4]*u_ur; F_tr = x[5]*u_tr
        kal = np.zeros(3)
        if Fcp[0] != 0:   # fren: tork = Fx * R_yüklü
            T = Fcp[0]*S.R_T; kal = np.array([0, T/68.0, 0])
        out[ad][nm] = dict(Fcp=Fcp.round(1).tolist(), LBJ=F_lbj.round(1).tolist(), UBJ=F_ubj.round(1).tolist(), TRo=F_tr.round(1).tolist(), kaliper=kal.round(1).tolist())
        print(ad, nm, out[ad][nm])
json.dump(out, open("out/porya_yukler.json", "w"), ensure_ascii=False, indent=1)
