"""V12 tam araç GLB'sinden eski şaseyi çıkar, V13 Rev C şasesini koy → V13 GLB + şase ↔ bütün donanım çakışma listesi.
python3 araclar/v13_tam_arac.py v12.glb alt.npz ust.npz cikti.glb out/v13/donanim_cakisma.json"""
import sys, json, numpy as np, trimesh
ESKI = ("sase", "salincak_kulagi", "amortisor_ust_braketi", "P2_kulak", "kremayer_braketi", "toe_kulagi")     # V13'te karşılığı alt/üst şase dosyasında olanlar
V, ALT, UST, CIK, JS = sys.argv[1:6]
sc = trimesh.load(V); ad_v = {}
for n in sc.graph.nodes_geometry:
    T, g = sc.graph[n]; m = sc.geometry[g].copy(); m.apply_transform(T); v = m.vertices * 1000; q = n.split("#")[0]; ad_v.setdefault(q, []).append((np.c_[v[:, 0], -v[:, 2], v[:, 1]], m.faces))
s = 1.0 if ad_v["ayna_kamerasi_sol"][0][0][:, 2].mean() > 0 else -1.0
P = {}
for q, L in ad_v.items():
    if q.startswith(ESKI): continue
    m = trimesh.util.concatenate([trimesh.Trimesh(np.c_[v[:, :2], s * v[:, 2]], f) for v, f in L]); m.merge_vertices(); P[q] = m
SA = {}
for f, on in ((ALT, "sase/"), (UST, "sase/")):
    z = np.load(f)
    for k in z.files:
        if k.endswith("|v"): SA[on + k[:-2]] = trimesh.Trimesh(z[k], z[k[:-1] + "t"], process=True)
def icinde(m, q):
    A = np.array([[1, 0, .00137], [0, 1, .00211], [0, 0, 1.0]]); W = m.vertices @ A.T; p = q @ A.T; t = W[m.faces]; o = np.zeros(len(p), int)
    for a, b, c in t:
        u, v, w = b[:2] - a[:2], c[:2] - a[:2], p[:, :2] - a[:2]; D = u[0] * v[1] - u[1] * v[0]
        if abs(D) < 1e-12: continue
        g = (w[:, 0] * v[1] - w[:, 1] * v[0]) / D; h = (u[0] * w[:, 1] - u[1] * w[:, 0]) / D
        o += (g >= 0) & (h >= 0) & (g + h <= 1) & (a[2] + g * (b[2] - a[2]) + h * (c[2] - a[2]) > p[:, 2])
    return o % 2 == 1
# profilin dış zarfı: kutu profilde iç boşluk da "dolu" sayılır (içinden parça geçmesi de çakışmadır)
def zarf(ad, m):
    return m.convex_hull if not ad.startswith("sase/plk") else m
Z = {a: zarf(a, m) for a, m in SA.items()}; R = []
for q, m in P.items():
    if q.startswith(("kabuk_", "cam_", "surucu_Hel")): continue
    lo, hi = m.bounds; n = int(np.clip(m.area / 9, 400, 60000)); pt = None
    for a, h in Z.items():
        l2, h2 = h.bounds
        if np.any(l2 > hi - .3) or np.any(h2 < lo + .3): continue
        if pt is None: pt = trimesh.sample.sample_surface(m, n, seed=1)[0]
        ic = np.all((pt > l2 + .3) & (pt < h2 - .3), axis=1)
        if not ic.any(): continue
        qq = pt[ic]; c = icinde(h, qq)
        if c.sum() >= 3:
            w = qq[c]; R.append(dict(parca=q, sase=a[5:], alan_mm2=round(float(c.sum() * m.area / n), 0), lo=w.min(0).round(1).tolist(), hi=w.max(0).round(1).tolist()))
R.sort(key=lambda r: (r["parca"], -r["alan_mm2"])); json.dump(R, open(JS, "w"), ensure_ascii=False, indent=0)
print("parça", len(P), "şase", len(SA), "çakışan çift", len(R)); [print(r["parca"], "|", r["sase"], r["alan_mm2"], r["lo"], r["hi"]) for r in R]
out = trimesh.Scene()
for q, m in list(P.items()) + list(SA.items()):
    v = m.vertices; k = trimesh.Trimesh(np.c_[v[:, 0], s * v[:, 2], -v[:, 1]] / 1000, m.faces, process=False); out.add_geometry(k, node_name=q, geom_name=q)
out.export(CIK)
