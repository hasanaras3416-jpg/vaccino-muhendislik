"""46d kapı şablonu (500×800, köşe R50) – kesin pay: şase yan izdüşümü (|z|>400) ve kapı çizgisi ayrı ayrı. python3 araclar/v13_kapi_sablon.py ref.glb|- alt.npz ust.npz"""
import numpy as np, sys, trimesh
KAPI = np.array([(1166.25, 101.25), (1166.25, 545), (1235, 658.75), (1888.75, 923.75), (1903.75, 610.75), (2078.75, 598.75), (2093.75, 101.25)])
P = []; AD = []
def ekle(ad, m):
    q = trimesh.sample.sample_surface(m, int(m.area / 60) + 60, seed=1)[0]; q = np.vstack([q, m.vertices]); q = q[(abs(q[:, 2]) > 400) & (q[:, 0] > 1000) & (q[:, 0] < 2300)]; P.append(q[:, :2]); AD.extend([ad] * len(q))
if sys.argv[1] != "-":
    s = trimesh.load(sys.argv[1]); 
    for n in s.graph.nodes_geometry:
        if n.startswith("sase"): t, g = s.graph[n]; m = s.geometry[g].copy(); m.apply_transform(t); m.apply_scale(1000 if m.extents.max() < 20 else 1); ekle(n, m)
else:
    for f in sys.argv[2:]:
        z = np.load(f, allow_pickle=True)
        for k in sorted({k.rsplit("|", 1)[0] for k in z.files}): ekle(k, trimesh.Trimesh(z[k + "|v"], z[k + "|t"], process=False))
P = np.vstack(P); AD = np.array(AD); a, b = KAPI, np.roll(KAPI, -1, 0); t = b - a; n = np.c_[t[:, 1], -t[:, 0]] / np.linalg.norm(t, axis=1)[:, None]
def sd(c, w, h, q): d = abs(q - c) - np.array([w / 2 - 50, h / 2 - 50]); return np.linalg.norm(np.maximum(d, 0), axis=1) + np.minimum(d.max(1), 0) - 50      # yuvarlatılmış dikdörtgene işaretli uzaklık
yan = [a_ + (b_ - a_) * u for a_, b_ in zip(KAPI, np.roll(KAPI, -1, 0)) for u in np.linspace(0, 1, 120)]; yan = np.array(yan)
for w, h in ((800, 500), (500, 800)):
    R = []
    for cx in np.arange(1450, 1850, 10.0):
        for cy in np.arange(300, 620, 10.0): R.append((sd((cx, cy), w, h, P).min(), sd((cx, cy), w, h, yan).min(), cx, cy))
    R = np.array(R)
    for ad, k in (("yalnız şase", R[:, 0]), ("şase + kapı çizgisi", np.minimum(R[:, 0], R[:, 1]))):
        i = k.argmax(); c = R[i, 2:]; q = sd(c, w, h, P); j = np.argsort(q)[0]; print(f"{w}x{h} {ad}: pay {k[i]:.1f} (şase {R[i,0]:.1f}, kapı çizgisi {R[i,1]:.1f}) merkez {c} en yakın {AD[j]} {P[j].round()}")
