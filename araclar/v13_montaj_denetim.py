"""V13 tam montaj denetimi: (1) parça–parça girişim hacmi, (2) boşta kalan (hiçbir parçaya ≤0,6 mm yaklaşmayan) parça.
python3 araclar/v13_montaj_denetim.py KLASOR CIKTI.json   (KLASOR: A.npz … E.npz)"""
import sys, json, glob, re, itertools, numpy as np, manifold3d as m3
from scipy.spatial import cKDTree
K, CI = sys.argv[1:3]; P = {}
for f in sorted(glob.glob(K + "/[A-E].npz")):
    z = np.load(f)
    for k in z.files:
        if k.endswith("|v"): P.setdefault(k[:-2].split("#")[0], []).append((z[k], z[k[:-1] + "t"]))
def man(v, t): m = m3.Mesh(np.asarray(v, np.float32), np.asarray(t, np.uint32)); m.merge(); x = m3.Manifold(m); return x if x.status() == m3.Error.NoError and abs(x.volume()) > 0 else None
M = {}; B = {}; N = {}; acik = []
for a, L in P.items():
    m = [man(*q) for q in L]; V = np.vstack([v for v, _ in L]); B[a] = np.r_[V.min(0), V.max(0)]
    if any(x is None for x in m): acik.append(a)
    M[a] = [x for x in m if x is not None]
    S = []                                                  # yüzey örnekleri (~4 mm)
    for v, t in L:
        A_, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; ar = np.linalg.norm(np.cross(b - A_, c - A_), axis=1) / 2; n = int(np.clip(ar.sum() / 12, 60, 12000)); r = np.random.default_rng(1); i = r.choice(len(t), n, p=ar / ar.sum()); u, w = r.random((2, n)); k = u + w > 1; u[k], w[k] = 1 - u[k], 1 - w[k]
        S += [v[np.unique(t)][:4000], A_[i] + u[:, None] * (b - A_)[i] + w[:, None] * (c - A_)[i]]
    N[a] = np.vstack(S)
ad = list(P); R = []; komsu = {a: 99.0 for a in ad}; T = {a: cKDTree(N[a]) for a in ad}
for a, b in itertools.combinations(ad, 2):
    p, q = B[a], B[b]
    if np.any(p[:3] > q[3:] + 4) or np.any(q[:3] > p[3:] + 4): continue
    if a.startswith("SASE") and b.startswith("SASE"): komsu[a] = komsu[b] = 0; continue
    v = sum((x ^ y).volume() for x in M[a] for y in M[b] if not (np.any(np.array(x.bounding_box())[:3] > np.array(y.bounding_box())[3:]) or np.any(np.array(y.bounding_box())[:3] > np.array(x.bounding_box())[3:])))
    if v > 3: R.append((round(v, 1), a, b))
    d = 0.0 if v > .01 else T[a].query(N[b], distance_upper_bound=6)[0].min(); d = min((x.min_gap(y, 6.0) for x in M[a] for y in M[b]), default=d) if 0 < d < 6 and M[a] and M[b] else d
    komsu[a] = min(komsu[a], d); komsu[b] = min(komsu[b], d)
R.sort(reverse=True); bos = sorted((round(float(d), 2), a) for a, d in komsu.items() if d > .6)
json.dump(dict(parca=len(P), girisim=R, bosta=bos, agi_acik=acik), open(CI, "w"), ensure_ascii=False, indent=0)
print("parça", len(P), "ağı açık", acik); print("GİRİŞİM", len(R)); [print(" ", *r) for r in R]; print("BOŞTA", len(bos)); [print(" ", *r) for r in bos]
