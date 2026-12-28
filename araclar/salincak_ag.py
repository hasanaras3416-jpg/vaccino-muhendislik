"""Yeni salıncakları (src/salincak_v13.py) ve amortisör alt cıvatasını porya ağ dosyasına katar. cad run --with scipy araclar/salincak_ag.py ESKI.npz YENI.npz"""
import sys, numpy as np, build123d as bd; sys.path[:0] = ["src"]
import salincak_v13 as V, suspansiyon_cad as SC
E = np.load(sys.argv[1]); O = {k: E[k] for k in E.files if "salincak" not in k}
def ekle(ad, s):
    for sg, y in ((1, "sol"), (-1, "sag")):
        v, t = s.tessellate(0.05, 0.2); v = np.array([[q.X, q.Y, q.Z] for q in v], np.float32) * [1, 1, sg]; t = np.array(t, np.uint32); O[f"{ad}_{y}|v"] = v.astype(np.float32); O[f"{ad}_{y}|t"] = t if sg > 0 else t[:, ::-1]
for a in ("on", "arka"):
    for k in ("alt", "ust"): ekle(f"{k}_salincak_{a}", V.kol(a, k))
    h = V.HP[a]; e = SC.goz_ekseni(h["SH_U"], h["SH_L"]); b = h["SH_L"]; g = 11.5 + V.T_K
    ekle(f"civata_M10x50_amortisor_alt_{a}", SC.cyl(b - e * (g + 10), b - e * g, 8.0) + SC.cyl(b - e * (g + 1), b + e * (g + 14), 5.0) + SC.altigen(b + e * g, e, 17.0, 10.0))
np.savez(sys.argv[2], **O); print(len(O) // 2)
