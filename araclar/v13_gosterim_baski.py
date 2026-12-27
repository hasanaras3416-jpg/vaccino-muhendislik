"""Gösterim baskı seti (kaptan 27 Ara: 'baskı tamamen gösterim için, şasenin tam hali lazım, parça çok fazla').
cad run araclar/v13_gosterim_baski.py {sase|kose|porya}  → export/v13_RevD/4_BASKI_3B
sase: alt + üst şase TEK gövde (profil/boru dolu, 0,8 mm şişirilip birleştirildi) 1:12 tek parça + 1:5 üç parça (Ø2 pim delikli) · kose: ön/arka teker köşesi toplu 1:2 · porya: Rev H 1:1"""
import sys, os, re, numpy as np, trimesh, manifold3d as m3, build123d as bd; sys.path[:0] = ["src"]
D = "export/v13_RevD/4_BASKI_3B"; N = sys.argv[1]; os.makedirs(D, exist_ok=True)
def uc(s, tol=.1): v, t = s.tessellate(tol, .25); m = trimesh.Trimesh([[q.X, q.Y, q.Z] for q in v], t, process=True); m.merge_vertices(); return m
def sisir(m, e):                                         # her yüzü normali yönünde e kadar taşı (köşede yüz düzlemlerinin kesişimi)
    V = m.vertices.copy(); F = m.face_normals
    for i, L in enumerate(m.vertex_faces):
        n = np.unique(np.round(F[L[L >= 0]], 3), axis=0); d = np.linalg.lstsq(n, np.full(len(n), e), rcond=None)[0]; b = np.linalg.norm(d); V[i] += d * min(1, 2.5 * e / b) if b else 0
    return trimesh.Trimesh(V, m.faces, process=False)
def man(m): x = m3.Manifold(m3.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32))); assert x.status() == m3.Error.NoError, x.status(); return x
def topla(L): return m3.Manifold.batch_boolean(L, m3.OpType.Add)
def yaz(x, f, ol=1.0, don=None):                        # don: 3×3 (baskı konumu)
    r = x.to_mesh(); q = trimesh.Trimesh(np.asarray(r.vert_properties)[:, :3], r.tri_verts, process=False); q.merge_vertices(); k = sorted(q.split(only_watertight=False), key=lambda y: -abs(y.volume)); dis = [y for y in k if y.volume > 1]
    print('  kabuk', len(k), 'kapalı iç boşluk (dolduruldu)', sum(y.volume <= 1 for y in k), 'dış gövde', [round(y.volume) for y in dis][:5]); x = topla([man(y) for y in dis]); r = x.to_mesh(); v = np.asarray(r.vert_properties)[:, :3] * ol; v = v @ np.asarray(don).T if don is not None else v; v = v - [*(v.min(0) + v.max(0))[:2] / 2, v[:, 2].min()]
    t = trimesh.Trimesh(v, r.tri_verts, process=True); f = f"{D}/{f}.stl"; os.makedirs(os.path.dirname(f), exist_ok=True); t.export(f); b = trimesh.load(f); print(os.path.basename(f), "mm", t.extents.round(1).tolist(), "kapalı", b.is_watertight, "gövde", len(b.split(only_watertight=False)), "cm3", round(abs(b.volume) / 1000, 1)); return t
YUK = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)                                # araç Y yukarı → tabla Z yukarı
if N == "sase":
    import alt_sase_v13 as A, ust_sase_v13 as U; L = []; P = {p.ad: p for p in A.profiller()}; kotu = []
    for a, s, t in A.sase():
        for q in s.solids():
            if t == "profil": q = bd.Solid(q.wrapped); m = uc(q); k = m.split(only_watertight=True); m = max(k, key=lambda x: abs(x.volume)) if len(k) else m
            else: m = uc(q)
            if t == "profil":                            # boş kutu profil → dolu: uç kesitleri düzlem, dış zarf dışbükey
                m = trimesh.convex.convex_hull(m)
            try: L.append(man(sisir(m, .8)))
            except AssertionError: kotu.append(a); L.append(man(trimesh.convex.convex_hull(m)))
    n0 = len(L); U.ET = 14.0
    for a, s, *_ in U.kati():
        for q in s.solids():
            try: L.append(man(sisir(uc(q), .8)))
            except AssertionError: kotu.append(a); L.append(man(uc(q)))
    for q in U.kati():
        if q[0] == '46h_sokulur_boru': b = q[1].bounding_box(); L.append(m3.Manifold.cylinder(b.size.Z + 60, 15.8, 15.8, 32, True).translate([b.center().X, b.center().Y, 0]))   # flanş boşluğu gösterimde kapalı
    x = topla(L); k = sorted(x.decompose(), key=lambda y: -y.volume()); print("alt", n0, "üst", len(L) - n0, "şişmeyen", kotu, "ayrı gövde", [(round(y.volume()), np.round(y.bounding_box()).tolist()) for y in k[:6]]); x = k[0]
    yaz(x, "1_SASE/SASE_TAM_1e12_TEK_PARCA", 1 / 12, YUK)
    bb = np.array(x.bounding_box()); X = [bb[0] - 1, *KES, bb[3] + 1] if (KES := [900.0, 1890.0]) else 0
    for i in range(3):
        kutu = m3.Manifold.cube([X[i + 1] - X[i], 3000, 3000]).translate([X[i], -1000, -1500]); y = x ^ kutu
        for c in X[1:3]:                                  # Ø2 (1:5) pim delikleri: kesit alanlarının ortası, 10 mm derin
            if abs(c - X[i]) < 1 or abs(c - X[i + 1]) < 1:
                kes = (x ^ m3.Manifold.cube([1, 3000, 3000]).translate([c - .5, -1000, -1500])).decompose()
                for q in kes:
                    b = np.array(q.bounding_box())
                    if min(b[4] - b[1], b[5] - b[2]) > 22: y = y - m3.Manifold.cylinder(100, 5.25, 5.25, 24).rotate([0, 90, 0]).translate([c - 50, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2])
        yaz(y, f"1_SASE/SASE_BUYUK_1e5_parca{i + 1}_{('on', 'orta', 'arka')[i]}", .2, YUK)
if N == "porya":
    import porya_revh as P
    for ad in ("on", "arka"): m = uc(P.govde(ad), .03); yaz(man(m), f"3_PORYA_1e1/porya_{ad}_govde", 1, np.array([[np.cos(a := np.pi / 4), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]))
    for s in (P.ust_catal(), P.alt_catal()): yaz(man(uc(s, .03)), f"3_PORYA_1e1/{s.label}", 1, YUK)
if N == "kose":                                        # python: npz ağları (KLASOR porya_yeni.npz)
    KL, YE = sys.argv[2:4]; oku = lambda f: (lambda z: {k[:-2]: trimesh.Trimesh(z[k], z[k[:-1] + "t"], process=True) for k in z.files if k.endswith("|v")})(np.load(f))
    G = oku(f"{KL}/m_01b_suspansiyon_direksiyon_teker.npz") | oku(f"{KL}/m_01c_tahrik_fren_enerji.npz"); Y = oku(YE)
    for ad, xm in (("on", 475), ("arka", 2475)):
        al = ("rulman", "gobek_flansi", "disk_tasiyici", "fren_diski", "kaliper"); L = {a: m for a, m in G.items() if a.startswith(al) and m.bounds[0][2] > 300 and abs(m.bounds.mean(0)[0] - xm) < 150}
        L |= {a: m for a, m in G.items() if m.bounds[0][2] > 100 and abs(m.bounds.mean(0)[0] - xm) < 200 and (a.startswith(("alt_salincak_v11_on_sol", "ust_salincak_v11_on_sol", "rotil_", "rot_on_sol", "rot_ara_burc", "rot_basi_ic")) if ad == "on" else a.startswith(("toe_",)))}
        L |= {a: m for a, m in Y.items() if a.endswith("_sol") and abs(m.bounds.mean(0)[0] - xm) < 250}; M = []; atla = []
        for a, m in L.items():
            m = max(m.split(only_watertight=False), key=lambda q: abs(q.volume)) if a.startswith(("fren_diski",)) else m
            try: M.append(man(sisir(m, .4)))
            except AssertionError:
                try: M.append(man(m))
                except AssertionError: atla.append(a)
        x = topla(M); k = sorted(x.decompose(), key=lambda q: -q.volume()); print(ad, len(L), "atlanan", atla, "ayrı", [(round(q.volume()), np.round(q.bounding_box()).tolist()) for q in k[:5]]); yaz(k[0], f"2_TEKER_KOSESI_1e2/{'ON' if ad == 'on' else 'ARKA'}_KOSE_TOPLU_1e2", .5, YUK)
