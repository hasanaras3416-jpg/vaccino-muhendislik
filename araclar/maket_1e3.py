"""1:3 gösterim maketi: V13 ön sol köşe + LX200 tipi disk/kaliper (1 Ocak 2027). Az parça; disk + göbek + teker döner.
uv run --with numpy,trimesh,manifold3d,scipy,networkx,shapely,mapbox_earcut python3 araclar/maket_1e3.py T.npz CIKTI
T.npz: export/vaccino_v13 tek STEP'in ağı. Kaliper ölçüleri fotoğraftan TEMSİLİ; porya kaliper kulağı ve disk taşıyıcı TASLAK, üretim için değil."""
import sys, os, json, numpy as np, trimesh, manifold3d as mf
from scipy.spatial import ConvexHull
Z = np.load(sys.argv[1]); CIK = sys.argv[2]; O = 1 / 3; X0, Y0 = 475.0, 115.0
os.makedirs(CIK, exist_ok=True); M = mf.Manifold
H = {k: np.array(v, float) for k, v in json.load(open("out/susp_kinematik_v5.json"))["on"]["hardpoint"].items()}
bi = lambda v: np.asarray(v, float) / np.linalg.norm(v)
def al(*ad):
    L = []
    for k in Z.files:
        if k.endswith("|v") and k[:-2].split("#")[0] in ad:
            v = Z[k]
            if v[:, 2].mean() < 0: continue
            t = trimesh.Trimesh(v, Z[k[:-1] + "t"], process=True); t.merge_vertices(digits_vertex=4); m = M(mf.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
            assert m.status() == mf.Error.NoError and m.volume() > 0, (k, m.status(), m.volume()); L.append(m)
    assert L, ad; return M.batch_boolean(L, mf.OpType.Add)
def don(a):
    a = bi(a); q = bi(np.cross(a, [1, 0, 0] if abs(a[0]) < .9 else [0, 1, 0])); return np.c_[q, np.cross(a, q), a]
def cyl(a, b, r, r2=None):
    a, b = np.asarray(a, float), np.asarray(b, float); h = np.linalg.norm(b - a); return M.cylinder(h, r, r if r2 is None else r2, 72).transform(np.c_[don(b - a), a])
def kutu(x0, x1, y0, y1, z0, z1): return M.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def levha(P, z0, z1):                                      # daireler zarfı (x, y, r)
    q = np.vstack([np.c_[x + r * np.cos(t), y + r * np.sin(t)] for x, y, r in P for t in [np.linspace(0, 2 * np.pi, 48, endpoint=False)]]); return mf.CrossSection([q[ConvexHull(q).vertices]]).extrude(z1 - z0).translate((0, 0, z0))
bir = lambda *L: M.batch_boolean(list(L), mf.OpType.Add)
zc = lambda x, y, r, z0, z1: cyl((x, y, z0), (x, y, z1), r)
K = bi(H["UBJ"] - H["LBJ"]); EX = np.array([1.0, 0, 0]); ESH = None
D_PIM, D_DEL = 9.0, 10.2                                   # 1:3'te pim Ø3,0, delik Ø3,4
P = {}
# ---- salıncaklar: yataklar dolu, tek delik
def kol(ad, J, A, B, r):
    s = al(ad); s = bir(s, cyl(J - K * 12.6, J + K * 12.6, 12.0), *[cyl(p - EX * 20.5, p + EX * 20.5, r - 1.5) for p in (A, B)]); return s - bir(cyl(J - K * 40, J + K * 40, D_DEL / 2), *[cyl(p - EX * 60, p + EX * 60, D_DEL / 2) for p in (A, B)])
P["6_ust_salincak"] = kol("ust_salincak_on_sol", H["UBJ"], H["UF"], H["UR"], 13.5); P["7_alt_salincak"] = kol("alt_salincak_on_sol", H["LBJ"], H["LF"], H["LR"], 15.0)
# ---- amortisör: gövde + yay tek parça
sl, su = H["SH_L"], H["SH_U"]; u = bi(su - sl); w = np.cross(u, [0, 0, 1.0]); ESH = bi(w) if w[0] > 0 else -bi(w); ESH = bi(ESH - u * (ESH @ u))
c = bir(al("coilover_on_sol"), al("coilover_yay_on_sol")); L = float(np.linalg.norm(su - sl))
rY = max(np.linalg.norm((v := np.asarray(al("coilover_yay_on_sol").to_mesh().vert_properties)[:, :3]) - sl - np.outer((v - sl) @ u, u), axis=1)); print("yay dış R", rY.round(1), "boy", round(L, 1))
t = np.sort((v - sl) @ u); c = bir(c, cyl(sl + u * (t[0] - 1), sl + u * (t[-1] + 1), rY - 6.0), *[cyl(p - ESH * 9.8, p + ESH * 9.8, 10.0) for p in (sl, su)])
P["8_amortisor"] = c - bir(*[cyl(p - ESH * 60, p + ESH * 60, D_DEL / 2) for p in (sl, su)])
P["7_alt_salincak"] = P["7_alt_salincak"] - cyl(sl - ESH * 60, sl + ESH * 60, D_DEL / 2)
# ---- porya: gövde + iki çatal + rulman tek parça; LX200 kaliper kulağı (taslak)
DK, YK, DP = 51.0, 30.0, 72.0                              # kulak deliği (x, ±y) ve piston merkezi; poryanın teker merkezinden
g = bir(al("porya_govde_on_sol"), al("porya_ust_catal_on_sol"), al("porya_alt_catal_on_sol"), al("rulman_DAC35720033_on_sol"), al("segman_DIN472_72_on_sol"), *[al(f"porya_civata_M8_on_{j}_{i}_sol") for j, n in (("UBJ", 3), ("LBJ", 4)) for i in range(1, n + 1)])
g = bir(g, zc(X0, Y0, 37.0, 510, 544) - zc(X0, Y0, 17, 500, 550)); g = bir(g, *[zc(X0 + 58, Y0 + y, 6, 510, 526) for y in (31.75, -31.75)])
g = bir(g, *[levha([(X0 + DK, Y0 + s * YK, 11.5), (X0 + 34, Y0 + s * 22, 9)], 503, 525) for s in (1, -1)])
g = g - levha([(X0 + DP, Y0, 23.5), (X0 + 130, Y0, 40)], 495, 548) - bir(*[zc(X0 + 92, Y0 + s * 38, 12.5, 495, 560) for s in (1, -1)]) - bir(*[kutu(X0 + 62.5, X0 + 90, Y0 - 60, Y0 + 60, 495, 526)])
g = g - zc(X0, Y0, 18.3, 470, 560) - bir(*[zc(X0 + DK, Y0 + s * YK, D_DEL / 2, 490, 560) for s in (1, -1)]) - cyl(H["LBJ"] - K * 60, H["UBJ"] + K * 60, 0.01)
for J in (H["LBJ"], H["UBJ"]): g = g - cyl(J - K * 45, J + K * 45, D_DEL / 2)
print("GERÇEK TASARIM: porya ↔ V13 diski en yakın", round(g.min_gap(zc(X0, Y0, 88.9, 489.5, 494.3), 10), 2), "mm"); g = g - zc(X0, Y0, 91, 480, 495.8) - bir(*[zc(X0 + DK, Y0 + s * YK, 9.3, 525, 560) for s in (1, -1)])
T = H["TRo"]; g = g - cyl(T - [0, 60, 0], T + [0, 60, 0], D_DEL / 2); P["1_porya"] = max(g.decompose(), key=lambda q: q.volume())
# ---- göbek: flanş + mil + 4 saplama
h = bir(zc(X0, Y0, 17.5, 484, 590), al("gobek_flansi_on_sol"), *[zc(X0 + 40 * np.cos(np.radians(a)), Y0 + 40 * np.sin(np.radians(a)), 4.7, 580, 606) for a in (45, 135, 225, 315)], *[zc(X0 + 40 * np.cos(np.radians(a)), Y0 + 40 * np.sin(np.radians(a)), 6.5, 574, 586.8) for a in (45, 135, 225, 315)]); h = bir(h, zc(X0, Y0, 19.2, 575, 601)) - kutu(X0 - 60, X0 + 60, Y0 - 60, Y0 + 60, 440, 487) - (zc(X0, Y0, 30, 440, 574) - zc(X0, Y0, 17.5, 430, 580))
P["2_gobek"] = bir(h, zc(X0, Y0, 17.5, 487, 560)) - kutu(X0 - 40, X0 + 40, Y0 + 15.5, Y0 + 40, 480, 509.0)            # disk ucunda düz yüz: birlikte döner
# ---- disk + taşıyıcı (LX200: 170 / 48, 4 delik PCD 67,5 [fotoğraftan])
d = zc(X0, Y0, 85, 489.5, 494.3)
for a in range(12):
    for r, q in ((76, 7), (66, -7)): f = np.radians(a * 30 + q); d = d - zc(X0 + r * np.cos(f), Y0 + r * np.sin(f), 3.6, 480, 500)
d = bir(d, zc(X0, Y0, 43, 494.2, 501), zc(X0, Y0, 24, 489.5, 508.2)) - bir(*[zc(X0 + 33.75 * np.cos(f), Y0 + 33.75 * np.sin(f), 4.5, 480, 494.3) for f in np.radians((30, 120, 210, 300))])
P["3_disk"] = d - (zc(X0, Y0, 18.1, 470, 520) - kutu(X0 - 40, X0 + 40, Y0 + 16.0, Y0 + 40, 470, 520))
# ---- kaliper (kayar, tek piston; piston dışta, çene içte) + 2 balata
xk = lambda a: X0 + a
k = bir(zc(xk(DP), Y0, 21, 503.6, 541), zc(xk(DP), Y0, 17, 541, 545), levha([(xk(DP), Y0, 21), (xk(97), Y0 - 22, 7), (xk(97), Y0 + 22, 7)], 504, 528), kutu(xk(90), xk(104), Y0 - 29, Y0 + 29, 463, 528),
        levha([(xk(97), Y0 - 22, 7), (xk(97), Y0 + 22, 7), (xk(60), Y0 - 21, 6), (xk(60), Y0 + 21, 6)], 463, 480.8) - levha([(xk(DP), Y0, 13), (xk(30), Y0, 15)], 460, 485),
        *[zc(xk(92), Y0 + s * 38, 8, 505, 546) for s in (1, -1)], *[levha([(xk(92), Y0 + s * 38, 7), (xk(90), Y0 + s * 20, 7)], 508, 524) for s in (1, -1)], *[zc(xk(92), Y0 + s * 38, 5, 490, 506) for s in (1, -1)],
        cyl((xk(86), Y0 + 12, 530), (xk(100), Y0 + 30, 541), 4.5), cyl((xk(80), Y0 - 6, 541), (xk(80), Y0 - 6, 552), 6.5))
sac = levha([(xk(DK), Y0 + YK, 11), (xk(DK), Y0 - YK, 11), (xk(92), Y0 + 38, 9), (xk(92), Y0 - 38, 9)], 497.2, 502.6) - levha([(xk(DP), Y0, 16), (xk(DP), Y0 - 9, 15.5), (xk(DP), Y0 + 9, 15.5)], 490, 510) - levha([(xk(30), Y0 - 9, 15), (xk(30), Y0 + 9, 15), (xk(DP), Y0, 15)], 490, 510)
k = bir(k, sac, *[zc(xk(92), Y0 + s * 38, 8, 502, 508) for s in (1, -1)], levha([(xk(97), Y0 - 20, 7), (xk(97), Y0 + 20, 7)], 497.2, 505)) - bir(*[zc(xk(DK), Y0 + s * YK, D_DEL / 2, 490, 560) for s in (1, -1)]) - zc(X0, Y0, 87.5, 487.7, 496.1)
P["4_kaliper"] = k
ba = lambda z0, z1: levha([(xk(DP), Y0 - 9, 13.5), (xk(DP), Y0 + 9, 13.5)], z0, z1)
P["5_balata_dis"] = ba(495.5, 503.4); P["5_balata_ic"] = ba(481.0, 488.3)
# ---- teker: jant merkezi + jant + lastik + bijon görünüşü
t = bir(al("kollu_merkez_on"), al("jant_on"), al("lastik_on"), al("civata_M6_jant_on")); t = bir(t, *[zc(X0 + 190 * np.cos(f), Y0 + 190 * np.sin(f), 12, 545, 572) for f in np.radians(np.arange(5) * 72 + 90)])
t = bir(t, zc(X0, Y0, 212, 512, 568) - zc(X0, Y0, 198, 500, 580)); t = bir(t, *[mf.Manifold.cylinder(8, 9.8, 9.8, 6).translate((X0 + 40 * np.cos(np.radians(a)), Y0 + 40 * np.sin(np.radians(a)), 601.5)) for a in (45, 135, 225, 315)])
P["9_teker"] = max((t - zc(X0, Y0, 20.2, 580, 620) - bir(*[zc(X0 + 40 * np.cos(np.radians(a)), Y0 + 40 * np.sin(np.radians(a)), 5.7, 580, 620) for a in (45, 135, 225, 315)])).decompose(), key=lambda q: q.volume())
# ---- rot: iç uç şase bloğuna girer, dış göz poryaya
Ti = H["TRi"]; r = bi(T - Ti); P["10_rot"] = bir(cyl(Ti + r * 6, T - r * 8, 8.5), cyl(Ti + r * 70, Ti + r * 105, 11.5), cyl(T - [0, 12.6, 0], T + [0, 12.6, 0], 12)) - cyl(T - [0, 40, 0], T + [0, 40, 0], D_DEL / 2) 
# ---- stand: şase duvarı + taban (sırt üstü basılır)
ZW = 212.0; s = bir(kutu(250, 590, -180, 300, ZW - 18, ZW), kutu(190, 760, -180, -166.5, ZW - 18, 620))
for a in (250, 572): s = bir(s, M.hull_points(np.array([(x, y, z) for x in (a, a + 18) for y, z in ((-167, ZW - 1), (-167, ZW + 130), (-50, ZW - 1))], float)))
def kulak(p, e, ic, kal, r, zb):                            # iki kulak: p merkez, e eksen; duvara uzanır
    L = []
    for sg in (1, -1):
        a = p + e * sg * ic; b = p + e * sg * (ic + kal); q = np.array([0, 0, -1.0]); uz = (p[2] - zb); L.append(M.batch_hull([cyl(a, b, r), cyl(a + q * uz, b + q * uz, r + 3)]))
    return bir(*L)
for p in ("LF", "LR", "UF", "UR"): s = bir(s, kulak(H[p], EX, 22.0, 9.0, 13.0, ZW - 8))
s = bir(s, kulak(su, ESH, 11.8, 8.0, 12.0, ZW - 8)); s = bir(s, M.batch_hull([cyl(Ti + r * 2, Ti + r * 40, 17), zc(Ti[0] - 2, Ti[1], 22, ZW - 10, ZW)]))
s = s - bir(*[cyl(H[p] - EX * 60, H[p] + EX * 60, D_DEL / 2) for p in ("LF", "LR", "UF", "UR")]) - cyl(su - ESH * 60, su + ESH * 60, D_DEL / 2) - cyl(Ti + r * 5, Ti + r * 60, 9.6)
YN = [f * np.array(q) / np.linalg.norm(q) for f in (.5, 1.1) for q in np.ndindex(3, 3, 3) for q in [np.array(q) - 1] if np.any(q)]
P["11_stand"] = s - cyl(su - u * 14, su - u * 120, 29.5) - cyl(su - ESH * 10.9, su + ESH * 10.9, 17) - bir(*[P['8_amortisor'].translate(tuple(q)) for q in YN])
# ---- iç boşlukları doldur (borular dolu basılır)
def dolu(m):
    q = m.to_mesh(); t = trimesh.Trimesh(np.asarray(q.vert_properties, float)[:, :3], np.asarray(q.tri_verts), process=False); L = [c for c in t.split(only_watertight=False) if c.volume > 1]
    return bir(*[M(mf.Mesh(np.asarray(c.vertices, np.float32), np.asarray(c.faces, np.uint32))) for c in L])
P = {a: dolu(m) for a, m in P.items()}
# ---- denetim
ad = list(P); print("hacim cm3 (1:3) / parça sayısı"); 
for a in ad: print("  ", a, round(P[a].volume() * O ** 3 / 1000, 1), len(P[a].decompose()), P[a].status(), np.round((np.array(P[a].bounding_box()[3:]) - np.array(P[a].bounding_box()[:3])) * O).tolist())
IZIN = {("4_kaliper", "5_balata_dis"), ("4_kaliper", "5_balata_ic")}
for i, a in enumerate(ad):
    for b in ad[i + 1:]:
        q = P[a] ^ P[b]
        if q.volume() > .5: bb = np.round(q.bounding_box(), 1); print("  İÇ İÇE", a, b, round(q.volume()), bb.tolist())
        else:
            m = P[a].min_gap(P[b], 6.0)
            if m < 1.0: print("  dar", a, b, round(m * O, 2), "mm (1:3)")
# dönme: göbek + disk + teker 360°
don_ = bir(P["2_gobek"], P["3_disk"], P["9_teker"]); sab = {a: P[a] for a in ad if a not in ("2_gobek", "3_disk", "9_teker")}; kot = []
for f in range(0, 360, 6):
    q = don_.translate((-X0, -Y0, 0)).rotate((0, 0, f)).translate((X0, Y0, 0))
    for a, m in sab.items():
        v = (q ^ m).volume()
        if v > 1: kot.append((f, a, round(v)))
print("dönmede değen:", kot or "YOK (6° adım)")
yaz = lambda f, K: np.savez(f, **{f"{a}|{e}": x for a, m in K.items() for e, x in (("v", np.asarray(m.to_mesh().vert_properties)[:, :3]), ("t", np.asarray(m.to_mesh().tri_verts)))})
# ---- pimler (1:3 ölçüsünde mm): Ø3,0, başlı, altı düz (yatık basılır)
def pim(L): return bir(cyl((0, 0, 0), (L, 0, 0), D_PIM / 6), cyl((-1.6, 0, 0), (0.01, 0, 0), 2.5)) - kutu(-5, L + 5, -5, 5, -5, -1.2)
PB = {"pim_uzun_21": (pim(21.5), 4), "pim_orta_15": (pim(15.5), 5), "pim_kisa_9": (pim(9.2), 2)}
def pimler():                                               # montajdaki yerleri (araç koordinatı, 1:1)
    L = []
    def k(p, e, l): e = bi(e); L.append(bir(cyl(p - e * l / 2, p + e * l / 2, D_PIM / 2), cyl(p - e * (l / 2 + 4.8), p - e * l / 2, 7.5)))
    for q in ("LF", "LR", "UF", "UR"): k(H[q], EX if q.endswith("F") else -EX, 64.5)
    k(H["UBJ"], -K, 46.5); k(H["LBJ"], K, 46.5); k(T, (0, -1, 0), 46.5); k(sl, ESH, 46.5); k(su, ESH, 46.5)
    for y in (1, -1): L.append(bir(zc(X0 + DK, Y0 + y * YK, 4.5, 497.4, 525), zc(X0 + DK, Y0 + y * YK, 7.5, 525, 529.8)))
    return L
PM = pimler(); 
for i, q in enumerate(PM):
    for a in ad:
        v = (q ^ P[a]).volume()
        if v > 2: print("  pim", i, "↔", a, round(v), np.round((q ^ P[a]).bounding_box()).tolist())
P2 = dict(P); P2["12_pim"] = bir(*PM); yaz(f"{CIK}/montaj.npz", P2)
# ---- baskı yönü ve tablalar
def koy(m): b = m.bounding_box(); return m.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]))
def yon(a, m):
    m = m.scale((O, O, O))
    if a in ("6_ust_salincak", "7_alt_salincak"): m = m.rotate((90, 0, 0))
    if a == "8_amortisor": R = np.c_[u, ESH, np.cross(u, ESH)].T; m = m.transform(np.c_[R, np.zeros(3)])
    if a == "10_rot": R = np.c_[r, bi(np.cross((0, 1, 0), r)), np.cross(r, bi(np.cross((0, 1, 0), r)))].T; m = m.transform(np.c_[R, np.zeros(3)])
    if a in ("1_porya", "4_kaliper", "5_balata_dis", "2_gobek"): m = m.rotate((180, 0, 0)) if a != "2_gobek" else m
    return koy(m)
B = {a: yon(a, P[a]) for a in ad} | {a: koy(m) for a, (m, _) in PB.items()}
def stl(m, f):
    for e in (.004, .01, .02, .03, .05, .08):
        q = m.simplify(e).to_mesh(); t = trimesh.Trimesh(np.round(np.asarray(q.vert_properties, float)[:, :3], 4), np.asarray(q.tri_verts), process=True); t.update_faces(t.nondegenerate_faces()); t.export(f); t = trimesh.load(f)
        if t.is_watertight and abs(t.volume - m.volume()) < .002 * m.volume(): return t
    raise SystemExit(("kapalı değil", f, t.is_watertight, t.volume, m.volume()))
os.makedirs(f"{CIK}/tek_tek", exist_ok=True)
for a, m in B.items(): stl(m, f"{CIK}/tek_tek/{a}{'_%dADET' % PB[a][1] if a in PB else ''}.stl")
TB = {"TABLA_1_stand": [("11_stand", 0, 0, 0)], "TABLA_2_teker": [("9_teker", 0, 0, 0)],
      "TABLA_3_salincak_porya_rot": [("1_porya", -62, 0, 0), ("6_ust_salincak", 8, -45, 0), ("7_alt_salincak", 8, 45, 0), ("10_rot", 55, 0, 90)],
      "TABLA_4_gobek_disk_pim": [("2_gobek", -45, 30, 0), ("3_disk", 20, 30, 0)] + [(k, -50 + 30 * i, -25 - 8 * j, 0) for i, (k, (m, n)) in enumerate(PB.items()) for j in range(n + 1)],
      "TABLA_5_kaliper_amortisor_balata": [("4_kaliper", -35, 0, 0), ("8_amortisor", 20, 15, 0), ("5_balata_dis", 5, -22, 0), ("5_balata_ic", 28, -22, 0)]}
for n, L in TB.items():
    K_ = [B[a].rotate((0, 0, f)) for a, _, _, f in L]; K_ = [koy(m).translate((x, y, 0)) for m, (_, x, y, _) in zip(K_, L)]
    for i in range(len(K_)):
        for j in range(i): assert (K_[i] ^ K_[j]).volume() == 0, (n, L[i], L[j])
    t = stl(bir(*K_), f"{CIK}/{n}.stl"); print(n, np.round(t.extents).tolist(), "hacim cm3", round(t.volume / 1000, 1))
