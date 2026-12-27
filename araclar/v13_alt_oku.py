# cad run --with meshio --with scipy araclar/v13_alt_oku.py M1_halka_ayagi_3g_cukur_s ...  kaynak bölgesi 3–25 mm + kesit başlıklarından ≥12 mm içerisi
import meshio, numpy as np, json, sys, re
from scipy.spatial import cKDTree
for n in sys.argv[1:]:
    J = json.load(open(f"out/v13/dugum/{re.match(r'M\d_[a-zA-Z_]+?(?=_3g|_700N)', n)[0]}.json")); m = meshio.read(f"out/v13/dugum/{n}/result.vtu"); X = m.points; s = m.point_data["von_mises"]
    ic = np.all((X > np.array(J["lo"]) + 12) & (X < np.array(J["hi"]) - 12), 1); d, _ = cKDTree(np.array(J["kaynak"])).query(X); h = ic & (d >= 3) & (d <= 25); u = ic & (d > 25)
    i, k = np.where(h, s, 0).argmax(), np.where(u, s, 0).argmax(); print(n, "| kaynak bölgesi", round(float(s[i]), 1), X[i].round(0).tolist(), "| uzak", round(float(s[k]), 1), X[k].round(0).tolist() if u.any() else "", "| tekillik tepesi", round(float(s[ic].max()), 0))
