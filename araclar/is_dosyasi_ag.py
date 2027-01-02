"""V13 tam araç ağında poryayı Rev H2, freni LX200 tipi (TEMSİLİ ölçü) yapar; yalnız tanıtım görselleri için. T.npz ve PORYA.npz → CIKTI/T.npz
uv run --with numpy,scipy,manifold3d python3 araclar/is_dosyasi_ag.py T.npz PORYA.npz CIKTI"""
import sys, re, numpy as np, manifold3d as mf; from scipy.spatial import ConvexHull
T, P = np.load(sys.argv[1]), np.load(sys.argv[2]); M = mf.Manifold
CIK = r"^porya|^fren_diski|^kaliper|5_16_disk|M8x20_kaliper"; O = {k: T[k] for k in T.files if not re.search(CIK, k)} | {k: P[k] for k in P.files if k.startswith("porya")}
zc = lambda x, y, r, a, b: M.cylinder(b - a, r, r, 96).translate((x, y, a)); bir = lambda *L: M.batch_boolean(list(L), mf.OpType.Add)
def lv(L, a, b): q = np.vstack([np.c_[x + r * np.cos(t), y + r * np.sin(t)] for x, y, r in L for t in [np.linspace(0, 2 * np.pi, 48, endpoint=False)]]); return mf.CrossSection([q[ConvexHull(q).vertices]]).extrude(b - a).translate((0, 0, a))
for ad, X0, s in (("on", 475.0, 1), ("arka", 2475.0, -1)):
    Y0 = 115.0; k = lambda a: X0 + s * a; d = zc(X0, Y0, 85, 488.3, 492.3) - zc(X0, Y0, 24, 480, 500)
    for a in range(12):
        for r, q in ((76, 7), (66, -7)): f = np.radians(a * 30 + q); d = d - zc(X0 + r * np.cos(f), Y0 + r * np.sin(f), 3.6, 480, 500)
    br = lv([(k(56), Y0 + 36, 12), (k(56), Y0 - 36, 12), (k(92), Y0 + 38, 11), (k(92), Y0 - 38, 11)], 507, 513) - lv([(k(72), Y0, 26), (k(20), Y0, 40)], 500, 520)
    kl = bir(zc(k(72), Y0, 21, 501.6, 541), zc(k(72), Y0, 17, 541, 545), lv([(k(72), Y0, 21), (k(97), Y0 - 22, 7), (k(97), Y0 + 22, 7)], 513.2, 528), lv([(k(97), Y0 - 22, 7), (k(97), Y0 + 22, 7)], 461, 528),
             lv([(k(97), Y0 - 22, 7), (k(97), Y0 + 22, 7), (k(60), Y0 - 21, 6), (k(60), Y0 + 21, 6)], 461, 479), *[zc(k(92), Y0 + q * 38, 8, 513.2, 544) for q in (1, -1)], *[lv([(k(92), Y0 + q * 38, 7), (k(90), Y0 + q * 20, 7)], 513.2, 524) for q in (1, -1)]) - zc(X0, Y0, 87.5, 485.5, 495)
    cv = bir(*[zc(k(56), Y0 + q * 36, 6.5, 525, 533) for q in (1, -1)], *[zc(k(92), Y0 + q * 38, 6.5, 544, 549) for q in (1, -1)])
    for n, g in (("fren_diski", d), ("SASE D-L_braket", br), ("kaliper", kl), ("civata_kaliper", cv)):
        m = g.to_mesh(); v, t = np.asarray(m.vert_properties)[:, :3], np.asarray(m.tri_verts)
        for sg, y in ((1, "sol"), (-1, "sag")): O[f"{n}_{ad}_{y}|v"] = (v * [1, 1, sg]).astype(np.float32); O[f"{n}_{ad}_{y}|t"] = (t if sg > 0 else t[:, ::-1]).astype(np.uint32)
np.savez(f"{sys.argv[3]}/T.npz", **O); print(len(O) // 2)
