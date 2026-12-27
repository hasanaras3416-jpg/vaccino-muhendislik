"""V12 kabuk panelleri (değişmeden) ↔ V13 şasesi (alt + üst): parça başına en küçük yüzey aralığı ve kesişme.
python3 araclar/v13_kabuk_uyum.py kabuk.npz cikti.json sase.npz ust.npz"""
import sys, json, numpy as np, trimesh
from scipy.spatial import cKDTree
def oku(f): z = np.load(f); return {k[:-2]: trimesh.Trimesh(z[k], z[k[:-1] + "t"], process=True) for k in z.files if k.endswith("|v")}
def icinde(m, q):                                          # +z ışını ile tek/çift sayımı (yz-xy izdüşümü, hafif eğik)
    A = np.array([[1, 0, .00137], [0, 1, .00211], [0, 0, 1.0]]); V = m.vertices @ A.T; P = q @ A.T; t = V[m.faces]; o = np.zeros(len(P), int)
    for a, b, c in t:
        u, v, w = b[:2] - a[:2], c[:2] - a[:2], P[:, :2] - a[:2]; D = u[0] * v[1] - u[1] * v[0]
        if abs(D) < 1e-12: continue
        g = (w[:, 0] * v[1] - w[:, 1] * v[0]) / D; h = (u[0] * w[:, 1] - u[1] * w[:, 0]) / D
        o += (g >= 0) & (h >= 0) & (g + h <= 1) & (a[2] + g * (b[2] - a[2]) + h * (c[2] - a[2]) > P[:, 2])
    return o % 2 == 1
kb = oku(sys.argv[1]); rs = np.random.default_rng(0); KP, KA = [], []; ADIM = 5.0
for a, m in kb.items():
    if m.area < 1: continue
    n = int(m.area / ADIM ** 2) + 50; p, _ = trimesh.sample.sample_surface(m, n, seed=1); KP.append(p); KA += [a.rsplit("_", 1)[0]] * len(p)
KP = np.vstack(KP); KA = np.array(KA); T = cKDTree(KP); R = []
print("kabuk: genişlik", KP[:, 2].min().round(1), KP[:, 2].max().round(1), "x", KP[:, 0].min().round(), KP[:, 0].max().round(), "nokta", len(KP))
for f in sys.argv[3:]:
    for a, m in oku(f).items():
        p, _ = trimesh.sample.sample_surface(m, int(m.area / 25) + 50, seed=1); d, i = T.query(p, distance_upper_bound=80.0, workers=2); d = np.minimum(d, 80.0); i = np.minimum(i, len(KP) - 1); j = int(d.argmin())
        bb = m.bounds; ic = np.all((KP > bb[0]) & (KP < bb[1]), axis=1); q = KP[ic]; ad = KA[ic]
        n = 0; kim = {}
        if len(q) and d[j] < 4.0:
            c = icinde(m, q); n = int(c.sum()); u, s = np.unique(ad[c], return_counts=True); kim = dict(zip(u.tolist(), s.tolist()))
        R.append((float(d[j]), a, KA[i[j]], p[j].round(0).tolist(), n, kim))
R.sort(key=lambda r: -r[4]); k = [r for r in R if r[4]]; print("kabuğun içinden geçtiği parça:", len(k)); [print("  ", r[1], r[4], r[5], r[3]) for r in k[:30]]
print("en yakın (kesişmeyen):"); [print("  ", round(r[0], 1), r[1], r[2], r[3]) for r in sorted([r for r in R if not r[4]])[:14]]
json.dump([dict(parca=r[1], aralik=round(r[0], 1), panel=str(r[2]), nokta=r[3], kesisim=r[5]) for r in sorted(R)], open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
