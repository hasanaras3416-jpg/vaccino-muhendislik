"""Ön köşe v11 rotil yükleri [Hesap]: 3 g çukur + 0,8 g fren birlikte (görev: 08 madde 5). v5 sert noktaları, v11 kütlesi
(out/kutle_v11.json, 3 mm monolitik = kötü durum). Dikme dengesi src/susp_yukler.py ile aynı yöntem (LBJ 3 bileşen, üst salıncak
iki eksenel çubuk, rot eksenel). Çıktı: out/fea_v11/rotil_yukleri.json (dikmeye etkiyen kuvvetler, N)."""
import json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src")); import suspansiyon as S
D = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text()); K = json.loads((ROOT / "out/kutle_v11.json").read_text())
s = next(x for x in K["senaryolar"] if "monolitik" in x["senaryo"])
g = 9.81; m = s["toplam_kg"]; H = s["AM_zeminden_mm"]; L = 2000.0
Fz0 = s["on_aks_kg"] * g / 2; dFx = m * g * 0.8 * H / L / 2; Fzb = Fz0 + dFx
DUR = {"3g_cukur_0.8g_fren": [0.8 * Fzb, 3 * Fzb, 0.0], "3g_cukur": [0.0, 3 * Fz0, 0.0], "fren_0.8g": [0.8 * Fzb, Fzb, 0.0]}
hp = D["on"]["hardpoint"]; h = {k: np.array(v, float) for k, v in hp.items()}
k = S.Kose(hp, "on"); p = k.poz(0.0); CP = p["CP"]
re = h["TRo"] - [0, 13.0, 0]
u_uf = (h["UF"] - h["UBJ"]) / np.linalg.norm(h["UF"] - h["UBJ"]); u_ur = (h["UR"] - h["UBJ"]) / np.linalg.norm(h["UR"] - h["UBJ"])
u_tr = (h["TRi"] - re) / np.linalg.norm(h["TRi"] - re)
cols = [(h["LBJ"], np.eye(3)[0]), (h["LBJ"], np.eye(3)[1]), (h["LBJ"], np.eye(3)[2]), (h["UBJ"], u_uf), (h["UBJ"], u_ur), (re, u_tr)]
M = np.zeros((6, 6))
for j, (pt, d) in enumerate(cols): M[:3, j] = d; M[3:, j] = np.cross(pt - h["LBJ"], d)
out = dict(aciklama=__doc__.split("\n")[0], kutle_kg=m, AM_zeminden_mm=H, Fz0_N=round(Fz0, 1), Fz_fren_N=round(Fzb, 1), durumlar={})
for ad, F in DUR.items():
    F = np.array(F); rhs = np.r_[-F, -np.cross(CP - h["LBJ"], F)]; x = np.linalg.solve(M, rhs)
    L_ = x[:3]; U = x[3] * u_uf + x[4] * u_ur; R = x[5] * u_tr
    out["durumlar"][ad] = dict(teker_N=F.round(1).tolist(), LBJ_dikmeye_N=L_.round(1).tolist(), LBJ_buyukluk_N=round(float(np.linalg.norm(L_)), 1),
                               UBJ_dikmeye_N=U.round(1).tolist(), UBJ_buyukluk_N=round(float(np.linalg.norm(U)), 1), rot_dikmeye_N=R.round(1).tolist())
(ROOT / "out/fea_v11/rotil_yukleri.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(json.dumps(out["durumlar"], ensure_ascii=False, indent=1))
