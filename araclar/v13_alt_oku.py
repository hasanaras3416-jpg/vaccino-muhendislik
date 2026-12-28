# cad run --with meshio --with scipy araclar/v13_alt_oku.py M1_halka_ayagi_3g_cukur_s ...  kaynak bölgesi 3–25 mm + kesit başlıklarından ≥12 mm içerisi
import meshio, numpy as np, json, sys, re, os
from scipy.spatial import cKDTree
for n in sys.argv[1:]:
    J = json.load(open(f"{os.environ.get('CIK', 'out/v13/dugum')}/{re.match(r'M\d+_[a-zA-Z_]+?(?=_3g|_700N)', n)[0]}.json")); m = meshio.read(f"{os.environ.get('CIK', 'out/v13/dugum')}/{n}/result.vtu"); X = m.points; s = m.point_data["von_mises"]
    ic = np.all((X > np.array(J["lo"]) + 12) & (X < np.array(J["hi"]) - 12), 1); d, _ = cKDTree(np.array(J["kaynak"])).query(X); h = ic & (d >= 3) & (d <= 25); u = ic & (d > 25)
    q = np.where(h, s, 0).copy(); tp = []
    for _ in range(4): z = q.argmax(); tp.append((round(float(q[z]), 1), X[z].round(0).tolist())); q[np.linalg.norm(X - X[z], axis=1) < 15] = 0
    print("   ayrık tepeler", tp); i, k = np.where(h, s, 0).argmax(), np.where(u, s, 0).argmax(); print(n, "| kaynak bölgesi", round(float(s[i]), 1), X[i].round(0).tolist(), "| uzak", round(float(s[k]), 1), X[k].round(0).tolist() if u.any() else "", "| tekillik tepesi", round(float(s[ic].max()), 0))
