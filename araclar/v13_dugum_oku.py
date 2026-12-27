# cad run --with meshio --with scipy araclar/v13_dugum_oku.py N1_arka_LF ...
import meshio, numpy as np, json, sys
from scipy.spatial import cKDTree
for n in sys.argv[1:]:
    O = "out/v13/dugum"; m = meshio.read(f"{O}/{n}_sonuc/result.vtu"); X = m.points; s = m.point_data["von_mises"]; J = json.load(open(f"{O}/{n}.json"))
    d, _ = cKDTree(np.array(J["kaynak"])).query(X); print("==", n, "tepe", round(s.max(), 1), "@", X[s.argmax()].round(1), "sehim", round(float(np.linalg.norm(m.point_data["displacement"], axis=1).max()), 3))
    haz = (d >= 3) & (d <= 25); par = d > 25; i = np.where(haz, s, 0).argmax()
    print("  kaynak bölgesi (3–25 mm):", round(s[haz].max(), 1), "@", X[i].round(1), "| kaynaktan uzak:", round(s[par].max(), 1) if par.any() else "-")
    for a, (lo, hi) in J["kutular"].items():
        k = haz & np.all((X >= np.array(lo) - .02) & (X <= np.array(hi) + .02), 1)
        if k.any(): q = np.where(k, s, 0).argmax(); print("   ", a, round(s[k].max(), 1), "@", X[q].round(1))
