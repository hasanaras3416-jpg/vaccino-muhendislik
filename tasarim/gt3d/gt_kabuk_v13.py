# /// script
# dependencies = ["scipy"]
# ///
"""Vaccino GT — Blender v13 eskizi (27 Ara 2026): v10 + 1230 mm alt şase (DEVIR/22). Argüman: etek (öneri: geniş marşpiyel) | genis (bütün gövde yanları genişler).
Önceki: Blender v9 eskizi (7 Ara 2026): v8b + A direği (ön cam yanlara sarılmaz), silecek, ön sinyal, sıralı arka sinyal, gömme kapı kolu.
Argüman: siyahdirek → A direği parlak siyah (varsayılan: gövde mat karbon). Ayrıntı: DEVIR/12_V9_KABUK_TASARIM_NOTU.md
Önceki başlık: Vaccino GT — 3B kabuk v3 (gömülü ızgara/girişler/far ve stop cepleri, arka panel, keskin omuz). Önceki: v2 (tekerler dışa: iz 1160, gövde 20 mm alçak, sıkı davlumbaz) (Blender). Eskiz v3 oranları: uzun kaput, kaputtan cama akan ön cam, alçak tavan, fastback + kesik
kuyruk, pençe farlar, XE esinli geniş örgü ızgara, gömülü pençe stoplar, altın kılıç çizgisi.
Yüzey: istasyon tablosu → 24 noktalı halka kafesi → Subdivision (3) ; karakter çizgisi kenar kırımı (crease).
Detaylar ön/yan/arka görünüş çokgenlerinin yüzeye ışın izdüşümüyle yerleşir (çıkartma).
Birimler: Blender m; araç önü +X, sol +Y, zemin Z=0. Şase koord.: Xv geri, Yv yukarı (zemin −164), Zv sola (mm).
Çalıştır: cad run tasarim/gt3d/gt_kabuk.py [hizli]"""
import sys, math
from pathlib import Path
import numpy as np
import bpy, bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from scipy.spatial import Delaunay

HIZLI = "hizli" in sys.argv
TEKER_Z = 540.0      # teker merkezi yarı iz (mm); v5: iz 1080
YUVA_R = 0.312       # davlumbaz yarıçapı (m): lastik 279 + yaylanma 25 + 8
KOYU = "koyu" in sys.argv                     # koyu stüdyo (kapak/sunum görselleri): render/v10/koyu/
ALTG = 634.0                                                # seçenek 2 alt kafes yarı genişliği (Subdivision içeri çeker; gerçek yüzey aşağıda ölçülür)
VAR = "genis" if "genis" in sys.argv else "etek"
OUT = Path(__file__).resolve().parent / "render" / "v13" / VAR; OUT.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def B(Xv, Yv, Zv):                       # şase mm → Blender m
    return Vector((-Xv / 1000.0, Zv / 1000.0, (Yv + 164.0) / 1000.0))

# ------------------------------------------------------------------ istasyon tablosu (mm, şase koord.)
#        X     zb   Wsill Wmax  zsh  Wbelt zbelt  Wre   zre  ztop
IST = np.array([
    [-110,   55,  380, 470, 250,  440,  272,  340,  288,  302],
    [ -82,   -5,  500, 560, 282,  520,  306,  420,  326,  342],
    [   0,  -30,  560, 615, 312,  580,  342,  470,  362,  377],
    [ 150,  -45,  585, 643, 362,  612,  386,  498,  400,  410],
    [ 475,  -45,  590, 648, 440,  622,  456,  505,  441,  446],
    [ 700,  -45,  585, 646, 450,  608,  474,  480,  470,  482],
    [ 900,  -45,  575, 640, 460,  590,  505,  470,  515,  532],   # v7 eskiz: cowl yükseldi (çöküntü yok)
    [1000,  -45,  570, 635, 465,  578,  530,  480,  570,  586],
    [1200,  -45,  565, 628, 470,  562,  560,  468,  702,  714],
    [1450,  -45,  565, 625, 480,  556,  576,  455,  842,  866],
    [1700,  -45,  565, 625, 490,  556,  590,  445,  902,  932],
    [1900,  -45,  565, 628, 505,  556,  606,  425,  917,  952],
    [2150,  -45,  570, 635, 530,  560,  626,  395,  897,  935],   # v6: tumblehome — cam evi geriye doğru daralır
    [2475,  -45,  585, 640, 575,  560,  652,  385,  832,  858],   # v6: cam evi daralır (omuz rafı)
    [2750,  -45,  575, 625, 575,  545,  660,  350,  722,  748],   # v6b: kalça → cam evi tek sürekli eğri
    [2900,  -35,  560, 610, 555,  530,  622,  335,  640,  655],
    [2990,   10,  545, 595, 535,  515,  598,  400,  600,  606],   # güverte (hafif çukur → dudak kalkar)
    [3050,   70,  520, 572, 500,  495,  605,  415,  642,  650],   # v7 eskiz: belirgin ducktail dudağı
    [3085,  165,  450, 505, 430,  465,  560,  330,  580,  588],   # dudak altı kısa, alttan içe dönen kuyruk
], float)
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import kabuk_profil as KP
IST = KP.v10(IST)                                           # v10: yumuşak kaput–ön cam–tavan profili (src/kabuk_profil.py)
IST[:, [5, 7]] *= 0.973                                     # v5/v6 genişlik (CAD ile aynı)
_k = (IST[:, 0] >= 1300) & (IST[:, 0] <= 2800)               # v6: kabin + arka kalça bölgesinde bel hattı içeri (≥ şase dikmesi 478+18+5)
IST[_k, 5] = np.minimum(IST[_k, 5], 530.0)                  # v6b: hafif içe (basamak oluşturmadan)
IST[:, 2] = np.minimum(IST[:, 2] * 0.973, 560.0)
IST[:, 3] = np.minimum(IST[:, 3] * 0.973, 600.0)
KOSE = {}                                                    # seçenek 2 ("genis"): yalnız alt gövde açılır; omuz (Wmax), bel, camlar, tavan aynı
if VAR == "genis":
    ek = [np.array([x] + [np.interp(x, IST[:, 0], IST[:, j]) for j in range(1, 10)]) for x in (800.0, 1090.0, 1145.0, 2090.0, 2178.0, 2300.0)]
    IST = np.array(sorted([*IST, *ek], key=lambda r: r[0]))
    for r in IST:
        t = float(np.interp(r[0], [700, 800, 900, 1000, 1090, 1145, 2178, 2300, 2475, 2750], [0, .10, .32, .66, .92, 1, 1, .80, .45, 0])); KOSE[round(r[0], 1)] = t
        r[2] += t * (ALTG - r[2]); r[1] = min(r[1], -45 - 5 * t) if t > 0 else r[1]; r[3] += t * (612 - r[3])
def kose(X):
    k = sorted(KOSE); return float(np.interp(X, k, [KOSE[i] for i in k])) if k else 0.0
KOLON = 13          # yarım kesit nokta sayısı (alt orta → üst orta)

def kesit(r):
    X, zb, Ws, Wm, zsh, Wb, zbe, Wr, zre, zt = r; q = kose(X)
    return [(0, zb), (0.5 * Ws, zb), ((0.93 + 0.115 * q) * Ws, zb + 8 - 8 * q), (Ws + 3 * q, zb + 70 - 12 * q),
            (Ws + 0.38 * (Wm - Ws), zb + 0.58 * (zsh - zb)), (Wm, zsh),
            (Wm - 0.25 * (Wm - Wb), zsh + 0.5 * (zbe - zsh)), (Wb, zbe),
            (Wb + 0.45 * (Wr - Wb), zbe + 0.55 * (zre - zbe)), (Wr, zre),
            (0.62 * Wr, zt - 0.25 * (zt - zre)), (0.3 * Wr, zt - 0.04 * (zt - zre)), (0, zt)]

def halka(r, olcek=1.0, dx=0.0):
    yar = kesit(r); X = r[0] + dx
    cz = 0.5 * (yar[0][1] + yar[-1][1])
    tam = yar + [(-w, z) for w, z in reversed(yar[1:-1])]
    return [B(X, cz + (z - cz) * olcek, w * olcek) for w, z in tam]

def ara_istasyonlar():
    rows = []
    for i in range(len(IST) - 1):
        a, b = IST[i], IST[i + 1]
        rows.append(a)
        if b[0] - a[0] > 240: rows.append(0.5 * (a + b))
    rows.append(IST[-1]); return np.array(rows)

def govde():
    R = ara_istasyonlar()
    halkalar = [halka(R[0], s, -d) for s, d in ((0.25, 14), (0.62, 10), (0.88, 5))]          # ön kapak
    halkalar += [halka(r) for r in R]
    halkalar += [halka(R[-1], s, d) for s, d in ((0.9, 4), (0.62, 8), (0.25, 10))]           # kuyruk kapağı
    n = len(halkalar[0]); bm = bmesh.new()
    V = [[bm.verts.new(p) for p in h] for h in halkalar]
    F = []
    for i in range(len(V) - 1):
        for j in range(n):
            f = bm.faces.new((V[i][j], V[i][(j + 1) % n], V[i + 1][(j + 1) % n], V[i + 1][j])); F.append((i, j, f))
    bm.faces.new(list(reversed(V[0]))); bm.faces.new(V[-1])
    bm.normal_update()
    # malzeme bölgeleri (kafes yüzleri): 0 gövde, 1 alt karbon, 2 cam, 3 tavan siyah
    xs = [-(h[0].x * 1000) for h in halkalar]
    for i, j, f in F:
        k = j if j <= 12 else 24 - j                  # yarım kesitteki şerit indeksi (j..j+1)
        x0, x1 = xs[i], xs[i + 1]; xm = 0.5 * (x0 + x1)
        m = 0
        if k <= 3 and xm < 3000: m = 1                                                # kuyruk yüzünde alt karbon şerit yok (valans çıkartması var)
        if k >= 7 and 1000 <= xm <= 1650: m = 2                                      # ön cam
        elif k in (7, 8) and 1150 <= xm <= 2700: m = 2                               # yan camlar
        elif k >= 8 and 2200 <= xm <= 2955: m = 2                                    # fastback cam (güverteye kadar)
        elif k >= 9 and 1650 < xm < 2200: m = 3                                      # parlak siyah tavan
        f.material_index = m
    # karakter çizgisi kırımı: k=5 halkası (omuz), X 600–2950
    cr = bm.edges.layers.float.get("crease_edge") or bm.edges.layers.float.new("crease_edge")
    for i in range(len(V) - 1):
        xm = 0.5 * (xs[i] + xs[i + 1])
        if 600 <= xm <= 3040:
            for j in (5, n - 5):
                e = bm.edges.get((V[i][j], V[i + 1][j]))
                if e: e[cr] = 0.95
    me = bpy.data.meshes.new("govde"); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("govde", me); sc.collection.objects.link(ob)
    sd = ob.modifiers.new("subd", "SUBSURF"); sd.levels = sd.render_levels = 3
    return ob

def uygula(ob):
    bpy.context.view_layer.objects.active = ob
    for m in list(ob.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)

# ------------------------------------------------------------------ malzemeler
def mat(ad, renk, metal=0.0, puruz=0.4, kaplama=0.0, yay=0.0, ilet=0.0, alfa=1.0):
    m = bpy.data.materials.new(ad); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*renk, 1); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = puruz
    if kaplama: b.inputs["Coat Weight"].default_value = kaplama; b.inputs["Coat Roughness"].default_value = 0.02
    if yay: b.inputs["Emission Color"].default_value = (*renk, 1); b.inputs["Emission Strength"].default_value = yay
    if ilet: b.inputs["Transmission Weight"].default_value = ilet
    return m
def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)
M = dict(
    boya=mat("mat_karbon", srgb("#1e2023"), metal=0.3, puruz=0.48, kaplama=0.15),
    karbon=mat("karbon_parlak", srgb("#101113"), metal=0.2, puruz=0.25, kaplama=0.8),
    cam=mat("cam_koyu", srgb("#0b1016"), metal=0.0, puruz=0.03, kaplama=1.0),
    tavan=mat("tavan_parlak_siyah", srgb("#0a0b0c"), metal=0.1, puruz=0.15, kaplama=1.0),
    altin=mat("sampanya_altin", srgb("#d9c48f"), metal=1.0, puruz=0.16),
    led=mat("led_beyaz", (1, 1, 1), yay=18.0),
    led_kirmizi=mat("led_kirmizi", (1.0, 0.02, 0.02), yay=12.0),
    lens=mat("lens_koyu", srgb("#060708"), metal=0.3, puruz=0.05, kaplama=1.0),
    stop_cam=mat("stop_cam", (0.35, 0.01, 0.01), metal=0.0, puruz=0.06, kaplama=1.0, yay=1.2),
    izgara=mat("izgara", srgb("#0d0e10"), metal=0.6, puruz=0.3),
    lastik=mat("lastik", srgb("#0c0c0c"), puruz=0.9),
    jant=mat("jant_kapak", srgb("#1a1c20"), metal=0.7, puruz=0.28, kaplama=0.5),
    derz=mat("derz", (0.004, 0.004, 0.005), puruz=0.6),
    amber=mat("sinyal_amber", (1.0, 0.42, 0.02), yay=10.0),
    turuncu=mat("otonom_turuncu", (1.0, 0.35, 0.02), yay=6.0),
    lidar=mat("lidar", srgb("#2b2e33"), metal=0.4, puruz=0.2, kaplama=0.6),
    teker_yuvasi=mat("teker_yuvasi", (0.006, 0.006, 0.007), puruz=0.9),
)

# ------------------------------------------------------------------ izdüşüm araçları
GOV = None; BVH = None
def bvh_kur():
    global BVH
    dg = bpy.context.evaluated_depsgraph_get(); BVH = BVHTree.FromObject(GOV, dg)

def isin(gorunus, u, v, sz=1):
    """gorunus: 'on' (u=Zv,v=Yv), 'arka' (u=Zv,v=Yv), 'yan' (u=Xv,v=Yv; sz=+1 sol, −1 sağ)."""
    if gorunus == "on":   o, d = B(-600, v, u), Vector((-1, 0, 0))
    elif gorunus == "arka": o, d = B(3600, v, u), Vector((1, 0, 0))
    else: o, d = B(u, v, sz * 1500), Vector((0, -sz, 0))
    loc, nrm, idx, dist = BVH.ray_cast(o, d)
    if loc is None: return None, None
    if gorunus == "on" and (nrm.x < 0.12 or loc.x < -0.60): return None, None   # kaput üstüne / yana, v13: genişleyen kapı önüne (X > 600) taşmasın
    if gorunus == "arka" and nrm.x > -0.12: return None, None
    return loc, nrm

def pip(P, poly):
    x, y = P[:, 0], P[:, 1]; ins = np.zeros(len(P), bool); n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        c = ((y1 > y) != (y2 > y)) & (x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-12) + x1)
        ins ^= c
    return ins

def yumusat(poly, n=200, kapali=True):
    """Catmull-Rom yeniden örnekleme (2B)."""
    P = np.asarray(poly, float)
    if kapali: Q = np.vstack([P[-1], P, P[0], P[1]])
    else: Q = np.vstack([P[0], P, P[-1]])
    out = []
    seg = len(Q) - 3; per = max(2, n // seg)
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        for t in np.linspace(0, 1, per, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    if not kapali: out.append(P[-1])
    return np.array(out)

def cikartma(ad, gorunus, poly, malz, ofset=1.5, adim=10.0, sz=1, yumusak=True, kalin=1.5, yon=1):
    """2B çokgeni yüzeye ışınla izdüşürüp ofset (mm) kadar dışarıda ince kabuk (çıkartma) üretir."""
    P = yumusat(poly, 160) if yumusak else np.asarray(poly, float)
    lo, hi = P.min(0), P.max(0)
    gx, gy = np.meshgrid(np.arange(lo[0], hi[0], adim), np.arange(lo[1], hi[1], adim))
    G = np.c_[gx.ravel(), gy.ravel()]; G = G[pip(G, P)]
    if len(G):
        d = np.min(np.linalg.norm(G[:, None, :] - P[None, ::2, :], axis=2), axis=1); G = G[d > adim * 0.45]
    pts = np.vstack([P, G]); tri = Delaunay(pts).simplices
    c = pts[tri].mean(1); tri = tri[pip(c, P)]
    bm = bmesh.new(); vm = {}
    for i, (u, v) in enumerate(pts):
        loc, nrm = isin(gorunus, u, v, sz)
        if loc is None: continue
        vm[i] = bm.verts.new(loc + nrm * (ofset / 1000.0))
    for t in tri:
        if all(k in vm for k in t):
            try: bm.faces.new([vm[k] for k in t])
            except ValueError: pass
    me = bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(ad, me); sc.collection.objects.link(ob); ob.data.materials.append(malz)
    for p in ob.data.polygons: p.use_smooth = True
    so = ob.modifiers.new("kal", "SOLIDIFY"); so.thickness = kalin / 1000.0; so.offset = yon
    return ob

def cizgi(ad, gorunus, pts, malz, kalin=2.0, ofset=1.0, sz=1, kapali=False, n=120):
    P = yumusat(pts, n, kapali)
    cu = bpy.data.curves.new(ad, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = kalin / 1000.0; cu.bevel_resolution = 3
    sp = cu.splines.new("POLY"); L = []
    for u, v in P:
        loc, nrm = isin(gorunus, u, v, sz)
        if loc is not None: L.append(loc + nrm * (ofset / 1000.0))
    if len(L) < 2: return None
    sp.points.add(len(L) - 1)
    for p, l in zip(sp.points, L): p.co = (*l, 1)
    sp.use_cyclic_u = kapali
    ob = bpy.data.objects.new(ad, cu); sc.collection.objects.link(ob); ob.data.materials.append(malz); return ob

CEPLER = []
def cep(ad, gorunus, poly, derin, sz=1, yumusak=True, adim=8):
    """Gövdede derin (mm) cep: yüzeye oturan kesici (dışa 3 mm taşar) en sonda boolean ile çıkarılır."""
    k = cikartma("kesici_" + ad, gorunus, poly, M["derz"], ofset=3.0, adim=adim, sz=sz, yumusak=yumusak, kalin=derin + 3.0, yon=-1)
    if k: CEPLER.append(k)
    return k

def ayna2(f, poly, *a, **k):           # ön/arka görünüşte sol çokgenden sağ kopya
    f(*a[:1], a[1], poly, *a[2:], **k)

# ------------------------------------------------------------------ gövde ve teker yuvaları
GOV = govde()
for m in ("boya", "karbon", "cam", "tavan"): GOV.data.materials.append(M[m])
uygula(GOV)
for p in GOV.data.polygons: p.use_smooth = True
for x in (475, 2475):
    for sz in (1, -1):
        bpy.ops.mesh.primitive_cylinder_add(radius=YUVA_R, depth=0.40, vertices=96, location=B(x, 115, sz * 690), rotation=(math.pi / 2, 0, 0))
        k = bpy.context.active_object
        bo = GOV.modifiers.new("yuva", "BOOLEAN"); bo.object = k; bo.solver = "EXACT"; uygula(GOV)
        bpy.data.objects.remove(k, do_unlink=True)
        # yuva içi (koyu iç çamurluk)
        bpy.ops.mesh.primitive_cylinder_add(radius=YUVA_R + 0.004, depth=0.24, vertices=96, end_fill_type="NOTHING", location=B(x, 115, sz * 560), rotation=(math.pi / 2, 0, 0))
        y = bpy.context.active_object; y.name = "ic_camurluk"; y.data.materials.append(M["teker_yuvasi"])
        so = y.modifiers.new("k", "SOLIDIFY"); so.thickness = 0.003
        bo = y.modifiers.new("kes", "BOOLEAN"); bo.operation = "INTERSECT"; bo.object = GOV; bo.solver = "EXACT"
        uygula(y); bo = None
bpy.ops.object.select_all(action="DESELECT")
GOV.data.shade_smooth() if hasattr(GOV.data, "shade_smooth") else None
bvh_kur()

# ------------------------------------------------------------------ ön: ızgara, farlar, hava girişleri, splitter
IZ = [(-300, 330), (300, 330), (380, 270), (400, 140), (330, 60), (-330, 60), (-400, 140), (-380, 270)]
iz = cikartma("izgara", "on", IZ, M["izgara"], ofset=-40.0, adim=8, yumusak=False)
cep("izgara", "on", IZ, 44, yumusak=False)
# izgara örgü dokusu: Voronoi kenarı → metalik bant
nt = M["izgara"].node_tree; vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.feature = "DISTANCE_TO_EDGE"; vo.inputs["Randomness"].default_value = 0.0; vo.inputs["Scale"].default_value = 110
tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], vo.inputs["Vector"])
rmp = nt.nodes.new("ShaderNodeValToRGB"); rmp.color_ramp.elements[0].position = 0.05; rmp.color_ramp.elements[0].color = (0.32, 0.28, 0.2, 1)
rmp.color_ramp.elements[1].position = 0.08; rmp.color_ramp.elements[1].color = (0.006, 0.006, 0.007, 1)
nt.links.new(vo.outputs["Distance"], rmp.inputs["Fac"]); nt.links.new(rmp.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
cizgi("izgara_cerceve", "on", IZ, M["altin"], kalin=5.0, ofset=-1.0, kapali=True, n=80)
for j in range(1, 6):   # yatay altın çıtalar (yele)
    yy = 60 + j * 45; cizgi(f"izgara_cita_{j}", "on", [(-390 + 25 * (j in (1, 5)), yy), (390 - 25 * (j in (1, 5)), yy)], M["altin"], kalin=1.6, ofset=-22.0, n=30)
for sz in (1, -1):
    ev = [(sz * 330, 360), (sz * 470, 375), (sz * 610, 420), (sz * 640, 400), (sz * 600, 350), (sz * 420, 335)]
    cikartma(f"far_lens_{sz}", "on", ev, M["lens"], ofset=-16.0, adim=6)
    cep(f"far_{sz}", "on", ev, 18, adim=6)
    cizgi(f"far_kas_{sz}", "on", [(sz * 350, 353), (sz * 480, 368), (sz * 600, 403)], M["led"], kalin=2.6, ofset=-7.0)
    for k in range(3):
        x0 = sz * (450 + 55 * k)
        cizgi(f"far_pence_{sz}_{k}", "on", [(x0, 345 + 9 * k), (x0 + sz * 35, 385 + 10 * k)], M["led"], kalin=2.4, ofset=-9.0, n=10)
    cizgi(f"far_J_{sz}", "on", [(sz * 612, 412), (sz * 626, 360), (sz * 605, 305)], M["led"], kalin=2.2, ofset=-7.0, n=20)
    HG = [(sz * 440, 40), (sz * 600, 50), (sz * 620, 200), (sz * 470, 150)]
    cikartma(f"hava_girisi_{sz}", "on", HG, M["izgara"], ofset=-32.0, adim=8)
    cep(f"hava_girisi_{sz}", "on", HG, 36)
    for k in range(3):
        cizgi(f"giris_cita_{sz}_{k}", "on", [(sz * 455, 80 + 35 * k), (sz * 605, 95 + 38 * k)], M["karbon"], kalin=3, ofset=-12.0, n=8)
cikartma("splitter", "on", [(-420, -20), (420, -20), (380, 22), (-380, 22)], M["karbon"], ofset=1.0, adim=10)

# amblem (ızgara üstü): altın disk
loc, nrm = isin("on", 0, 255)
bpy.ops.mesh.primitive_cylinder_add(radius=0.032, depth=0.008, vertices=64, location=loc + nrm * 0.004)
em = bpy.context.active_object; em.name = "amblem"; em.rotation_mode = "QUATERNION"
em.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(nrm); em.data.materials.append(M["altin"])

# ------------------------------------------------------------------ yan: kılıç çizgisi, kapı derzi, kol, kapı altı oyuk
KILIC = [(840, 98), (1500, 136), (2000, 206), (2270, 302), (2244, 318), (1976, 228), (1478, 158), (835, 118)]
KAPI = [(1160, 150), (1160, 545), (1230, 660), (1890, 935), (1900, 605), (2080, 595), (2095, 150)]
for sz in (1, -1):
    pass  # v6 eskiz: referans gibi sade yan (kılıç çizgisi kapalı)
    # cikartma(f"kilic_{sz}", "yan", KILIC, M["altin"], ofset=0.8, adim=4, sz=sz)
    cikartma(f"kapi_alti_{sz}", "yan", [(820, 60), (1500, 95), (2150, 150), (2150, 120), (1500, 60), (820, 30)], M["karbon"], ofset=0.5, adim=8, sz=sz)
    cizgi(f"kapi_derzi_{sz}", "yan", KAPI + [(1160, 150)], M["derz"], kalin=1.6, ofset=0.4, sz=sz, n=200)
    cizgi(f"kapi_kolu_{sz}", "yan", [(1690, 505), (1780, 505)], M["altin"], kalin=3.5, ofset=2.0, sz=sz, n=6)
    cizgi(f"on_clam_derzi_{sz}", "yan", [(870, 470), (880, 300), (900, 120), (930, -10)], M["derz"], kalin=1.4, ofset=0.4, sz=sz, n=30)
    cizgi(f"arka_clam_derzi_{sz}", "yan", [(2150, 610), (2170, 400), (2180, 150), (2190, -10)], M["derz"], kalin=1.4, ofset=0.4, sz=sz, n=30)
    pass  # v5: yan stop yerine bant dönüşü (arka blok)
    #    cikartma(f"yan_stop_{sz}", "yan", [(2940, 560), (3005, 570), (3010, 520), (2950, 512)], M["stop_cam"], ofset=1.0, adim=4, sz=sz)


# ------------------------------------------------------------------ v9: A direği, silecek, ön sinyal, kapı kolu (DEVIR/12 T1–T5)
DIREK = M["tavan"] if "siyahdirek" in sys.argv else M["boya"]
def zre_x(x): return float(np.interp(x, IST[:, 0], IST[:, 8]))
for sz in (1, -1):
    # yandan: ön camın yana sarılan kısmı + kapı üstü tavan rayı → direk (kapı camı kapı çizgisinin altında kalır)
    ust = [(x, zre_x(x) + (18 if x > 1660 else -6)) for x in np.linspace(1890, 990, 36)]   # ön camın tepesine taşmasın
    cikartma(f"a_diregi_yan_{sz}", "yan", [(990, 522), (1160, 553), (1230, 660), (1890, 935)] + ust, DIREK, ofset=1.2, adim=6, sz=sz, yumusak=False)
    # önden: ön camı yandan sınırlayan ≈70 mm şerit
    cikartma(f"a_diregi_on_{sz}", "on", [(sz * 497, 522), (sz * 700, 522), (sz * 700, 960), (sz * 345, 960), (sz * 374, 905)], DIREK, ofset=1.2, adim=5, yumusak=False)
    # ön sinyal: pençe farın dış ucunda amber şerit (Madde 50b)
    cizgi(f"on_sinyal_{sz}", "on", [(sz * 560, 352), (sz * 625, 392)], M["amber"], kalin=3.0, ofset=-6.0, n=12)
    # gömme kapı kolu: koyu oyuk + altın çubuk (Madde 30c, dıştan tek hareket)
    cikartma(f"kapi_kolu_oyuk_{sz}", "yan", [(1675, 492), (1795, 492), (1795, 518), (1675, 518)], M["derz"], ofset=0.3, adim=3, sz=sz, yumusak=False)
# silecek: tek kol, ön cam tabanında park (Madde 46g, 52b)
cizgi("silecek_kol", "on", [(-430, 548), (60, 543)], M["derz"], kalin=5.0, ofset=6.0, n=30)
cizgi("silecek_lastik", "on", [(-400, 552), (30, 547)], M["karbon"], kalin=2.5, ofset=3.0, n=30)

# v9b: arka teker arkası kanatçık (Madde 46b: arkadan bakınca lastik omzu z≈±587 dingil ortasına kadar örtülsün)
KANAT_ZOUT = 597.0
def kanatcik(sz):
    ys = np.linspace(95, 395, 12); satir = []                                  # kural: dingil ortasından (y115) yukarısı
    for y in ys:
        loc, nrm = isin("yan", 2805, y, sz)
        zin = abs(loc.y) * 1000 - 4 if loc is not None else 560.0
        t = math.sin(math.pi * (y - ys[0]) / (ys[-1] - ys[0])) ** 0.35          # uçlarda gövdeye inen profil
        zo = zin + (KANAT_ZOUT - zin) * t
        satir.append([(2778, y, zin), (2794, y, zo), (2826, y, zo), (2840, y, zin)])
    bm = bmesh.new(); V = [[bm.verts.new(B(x, y, sz * z)) for x, y, z in r] for r in satir]
    for i in range(len(V) - 1):
        for j in range(4):
            bm.faces.new((V[i][j], V[i][(j + 1) % 4], V[i + 1][(j + 1) % 4], V[i + 1][j]))
    bm.faces.new(V[0]); bm.faces.new(list(reversed(V[-1])))
    me = bpy.data.meshes.new(f"kanatcik_{sz}"); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(f"teker_arkasi_kanatcik_{sz}", me); sc.collection.objects.link(ob); ob.data.materials.append(M["boya"])
    sub = ob.modifiers.new("sub", "SUBSURF"); sub.levels = 2; sub.render_levels = 2
for sz in (1, -1): kanatcik(sz)
# ------------------------------------------------------------------ arka (v5 · B): ducktail altında tam genişlik ışık bandı + pençe uçları,
#                                                                     VACCINO yazısı, gömme plaka, acil durdurma butonu, koyu valans + difüzör
# ---- v8 eskiz: arka = (1) ducktail altında öndeki ızgara gibi koyu "maske" + üst kenarında ışık bandı + iki ucunda aslan pençesi
#                     + alt kenarında altın çizgi; (2) maskenin altında dışarı taşan ayrı TAMPON hacmi (omuz gölgesi), plaka tamponda,
#                     altında difüzör. Böylece arka tek düz duvar değil, iki katman.
BY = 596
MASKE = [(float(522 * np.sign(np.cos(t)) * abs(np.cos(t)) ** 0.45), float(512 + 88 * np.sign(np.sin(t)) * abs(np.sin(t)) ** 0.3)) for t in np.linspace(0, 2 * np.pi, 72)[:-1]]   # v8b: oval (süperelips) maske
cikartma("arka_maske", "arka", MASKE, M["tavan"], ofset=0.9, adim=4)
BANT = [(-470, BY - 5), (470, BY - 5), (520, BY + 1), (470, BY + 6), (-470, BY + 6), (-520, BY + 1)]
cikartma("isik_bandi", "arka", BANT, M["stop_cam"], ofset=2.0, adim=3, kalin=2.5)
cizgi("isik_bandi_led", "arka", [(-490, BY + 1), (490, BY + 1)], M["led_kirmizi"], kalin=1.5, ofset=4.2, n=90)
for sz in (1, -1):                                                          # aslan pençesi: maskenin içinde, bant ucundan inen 4 bıçak
    for k in range(4):
        u0 = 470 - 30 * k; boy = 120 - 14 * k
        cikartma(f"pence_{sz}_{k}", "arka", [(sz * u0, BY - 10), (sz * (u0 - 11), BY - 10), (sz * (u0 - 26), BY - 10 - boy), (sz * (u0 - 15), BY - 10 - boy)],
                 M["stop_cam"], ofset=2.0, adim=2, yumusak=False, kalin=2.0)
        cizgi(f"pence_led_{sz}_{k}", "arka", [(sz * (u0 - 5), BY - 13), (sz * (u0 - 19), BY - 7 - boy)], M["amber"] if ("sinyal" in sys.argv and sz > 0) else M["led_kirmizi"], kalin=1.2, ofset=3.8, n=10)
    cikartma(f"yan_bant_{sz}", "yan", [(3010, BY + 6), (3080, BY + 4), (3080, BY - 4), (3020, BY - 6)], M["stop_cam"], ofset=1.6, adim=3, sz=sz)
cizgi("maske_altin", "arka", [(-430, 428), (430, 428)], M["altin"], kalin=1.6, ofset=1.6, n=60)
loc, nrm = isin("arka", 0, 520)
if loc is not None:
    bpy.ops.object.text_add(location=loc + nrm * 0.003); tx = bpy.context.active_object; tx.data.body = "V A C C I N O"
    tx.data.size = 0.03; tx.data.align_x = "CENTER"; tx.data.extrude = 0.001; tx.rotation_euler = (math.pi / 2, 0, -math.pi / 2); tx.data.materials.append(M["altin"])

# ---- ayrı tampon hacmi: X–Y profili Z boyunca loft (uçlarda gövdeye gömülür)
PROF = [(2990, 398), (3070, 396), (3106, 384), (3120, 345), (3122, 230), (3114, 130), (3092, 60), (3050, 28), (2990, 20)]
ZS = [-530, -515, -490, -450, -360, -180, 0, 180, 360, 450, 490, 515, 530]
def dx(z):
    a = abs(z); return -12 * (a / 360) ** 2 if a <= 360 else (-28 if a <= 450 else (-55 if a <= 490 else (-95 if a <= 515 else -150)))
bm = bmesh.new(); V = []
for z in ZS:
    V.append([bm.verts.new(B(x + dx(z) * min(1.0, max(0.0, (x - 2990) / 80)), y - (20 if abs(z) > 500 else 0) * (1 if y > 300 else 0), z)) for x, y in PROF])
n = len(PROF)
for i in range(len(V) - 1):
    for j in range(n - 1): bm.faces.new((V[i][j], V[i][j + 1], V[i + 1][j + 1], V[i + 1][j]))
bm.faces.new(V[0]); bm.faces.new(list(reversed(V[-1]))); bm.normal_update()
me = bpy.data.meshes.new("arka_tampon"); bm.to_mesh(me); bm.free()
tp = bpy.data.objects.new("arka_tampon", me); sc.collection.objects.link(tp); tp.data.materials.append(M["boya"])
sd = tp.modifiers.new("s", "SUBSURF"); sd.levels = sd.render_levels = 3
for p in tp.data.polygons: p.use_smooth = True
def kutu(ad, x0, x1, y0, y1, z0, z1, malz):
    c = B((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)
    bpy.ops.mesh.primitive_cube_add(size=1, location=c); o = bpy.context.active_object; o.name = ad
    o.scale = ((x1 - x0) / 1000, (z1 - z0) / 1000, (y1 - y0) / 1000); o.data.materials.append(malz); return o
kutu("plaka_nisi", 3110, 3121, 175, 300, -270, 270, M["tavan"])
kutu("plaka", 3120, 3122.5, 187, 288, -255, 255, mat("plaka", (0.30, 0.31, 0.34), puruz=0.35))
kutu("tampon_alt_valans", 3010, 3060, 8, 40, -440, 440, M["karbon"])
for i in (-1.5, -0.5, 0.5, 1.5):
    kutu(f"difuzor_kanat_{i}", 3000, 3055, -20, 30, i * 210 - 3, i * 210 + 3, M["tavan"])
for sz in ():
    kutu(f"reflektor_{sz}", 3125, 3133, 95, 150, sz * 470 - 7, sz * 470 + 7, M["stop_cam"])
bpy.ops.mesh.primitive_cylinder_add(radius=0.022, depth=0.016, vertices=48, location=B(3121, 352, -330))   # acil durdurma: tampon omzu sağ
bt = bpy.context.active_object; bt.rotation_euler = (0, 0, 0); bt.data.materials.append(M["stop_cam"]); bt.name = "acil_durdurma"
bpy.ops.mesh.primitive_cylinder_add(radius=0.028, depth=0.006, vertices=48, location=B(3121, 344, -330))
bt2 = bpy.context.active_object; bt2.data.materials.append(M["tavan"])

# ------------------------------------------------------------------ tavan sensör tacı (LiDAR + turuncu otonom bandı)
loc, nrm = isin("yan", 1750, 900, 1)
lt = BVH.ray_cast(B(1760, 2000, 0), Vector((0, 0, -1)))[0]
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=lt + Vector((0, 0, 0.005)), segments=64, ring_count=24)
tb = bpy.context.active_object; tb.scale = (0.16, 0.10, 0.03); tb.data.materials.append(M["tavan"]); tb.name = "sensor_taci"
for p in tb.data.polygons: p.use_smooth = True
bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=0.10, vertices=64, location=lt + Vector((0, 0, 0.075)))
ld = bpy.context.active_object; ld.data.materials.append(M["lidar"]); ld.name = "lidar"
bpy.ops.mesh.primitive_cylinder_add(radius=0.0505, depth=0.018, vertices=64, location=lt + Vector((0, 0, 0.06)))
bd_ = bpy.context.active_object; bd_.data.materials.append(M["turuncu"]); bd_.name = "otonom_bandi"

# ------------------------------------------------------------------ v13 ölçü: çerçeve (30x50) köşeleri ↔ gövde yüzeyi
dg = bpy.context.evaluated_depsgraph_get(); ev = GOV.evaluated_get(dg); mv = [v.co.copy() for v in ev.to_mesh().vertices]
print("GOVDE vertex", len(mv), "yarı genişlik mm", round(max(abs((GOV.matrix_world @ v).y) for v in mv) * 1000, 1), "en alçak", round(min((GOV.matrix_world @ v).z for v in mv) * 1000, 1), flush=True)
if VAR == "genis":
    bv_ = BVHTree.FromObject(GOV, dg)
    for x, z in ((900, 390), (1000, 482), (1060, 537.5), (1100, 574.3), (1144, 615), (1300, 615), (1650, 615), (2000, 615), (2165, 615)):
        print("ACIKLIK", x, [(y, round(bv_.find_nearest(GOV.matrix_world.inverted() @ B(x, y, z))[3] * 1000 - 3, 1), "ic" if (bv_.find_nearest(B(x, y, z))[0] - B(x, y, z)).dot(bv_.find_nearest(B(x, y, z))[1]) > 0 else "DIS") for y in (-25, 0, 25)], flush=True)
# ------------------------------------------------------------------ v13 yan etek (src/kabuk_etek.py)
if VAR == "etek":
    import kabuk_etek as KE
    for sz in (1, -1):
        xs_ = np.r_[np.linspace(KE.X0, KE.X1 - KE.R, 90), KE.X1 - KE.R + KE.R * np.sin(np.linspace(0, np.pi / 2, 14)[1:])]
        pr = [KE.kesit(float(KE.gen(x)), n=14) for x in xs_]; bm = bmesh.new()
        VV = [[bm.verts.new(B(x, y, sz * z)) for z, y in p] for x, p in zip(xs_, pr)]
        for a, b in zip(VV[:-1], VV[1:]):
            for j in range(len(a) - 1): bm.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
        for son_ in (0, -1): bm.faces.new(VV[son_])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("etek"); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(f"yan_etek_{sz}", me); sc.collection.objects.link(o); o.data.materials.append(M["boya"])
        for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
        cu = bpy.data.curves.new("etek_altin", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.0022; sp = cu.splines.new("POLY"); xl = xs_[(xs_ > 1130) & (xs_ < KE.X1 - 45)]; sp.points.add(len(xl) - 1)
        for p, x in zip(sp.points, xl): p.co = (*B(x, 24, sz * (float(KE.gen(x)) + 0.3)), 1)
        o = bpy.data.objects.new("etek_cizgi", cu); sc.collection.objects.link(o); o.data.materials.append(M["altin"])

# ------------------------------------------------------------------ tekerler
def teker(x, sz):
    c = B(x, 115, sz * TEKER_Z)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.279, depth=0.095, vertices=128, location=c, rotation=(math.pi / 2, 0, 0))
    t = bpy.context.active_object; t.data.materials.append(M["lastik"]); t.name = "lastik"
    bv = t.modifiers.new("b", "BEVEL"); bv.width = 0.03; bv.segments = 8; uygula(t)
    for p in t.data.polygons: p.use_smooth = True
    jm = mat("jant_gumus", srgb("#9aa0a8"), metal=1.0, puruz=0.22)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.200, minor_radius=0.014, location=c + Vector((0, sz * 0.040, 0)), rotation=(math.pi / 2, 0, 0), major_segments=128)
    rr = bpy.context.active_object; rr.data.materials.append(jm); rr.name = "jant_dudak"
    bpy.ops.mesh.primitive_cylinder_add(radius=0.188, depth=0.03, vertices=96, location=c + Vector((0, sz * 0.022, 0)), rotation=(math.pi / 2, 0, 0))
    ic = bpy.context.active_object; ic.data.materials.append(M["lastik"]); ic.name = "jant_ici"
    bpy.ops.mesh.primitive_cylinder_add(radius=0.13, depth=0.008, vertices=64, location=c + Vector((0, sz * 0.030, 0)), rotation=(math.pi / 2, 0, 0))
    dk = bpy.context.active_object; dk.data.materials.append(mat("disk", srgb("#55595f"), metal=0.9, puruz=0.4)); dk.name = "fren_diski"
    for k in range(5):                                                     # 5 kol: kökte geniş, uca doğru incelen, hafif kavisli
        th = k * 2 * math.pi / 5
        cu = bpy.data.curves.new("kol", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.011; cu.bevel_resolution = 3
        sp = cu.splines.new("POLY"); t_ = np.linspace(0, 1, 10); sp.points.add(len(t_) - 1)
        for p, tt in zip(sp.points, t_):
            rad = 0.045 + 0.150 * tt; a_ = th + 0.18 * tt
            p.co = (c.x + rad * math.cos(a_), c.y + sz * (0.050 - 0.010 * tt), c.z + rad * math.sin(a_), 1); p.radius = 1.6 - 0.8 * tt
        o = bpy.data.objects.new("jant_kolu", cu); sc.collection.objects.link(o); o.data.materials.append(jm)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=0.02, vertices=64, location=c + Vector((0, sz * 0.050, 0)), rotation=(math.pi / 2, 0, 0))
    g = bpy.context.active_object; g.data.materials.append(jm)
for x in (475, 2475):
    for sz in (1, -1): teker(x, sz)

# ------------------------------------------------------------------ ayna kameraları
for sz in (1, -1):
    loc, nrm = isin("yan", 1150, 600, sz)
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc + Vector((0, sz * 0.06, 0.03)))
    a = bpy.context.active_object; a.scale = (0.075, 0.07, 0.035); a.data.materials.append(M["tavan"])
    bv = a.modifiers.new("b", "BEVEL"); bv.width = 0.012; bv.segments = 4

# ------------------------------------------------------------------ cepler: gövdeden oyulur
for k in CEPLER:
    bpy.context.view_layer.objects.active = k
    for m in list(k.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
    n0 = len(GOV.data.vertices); yedek = GOV.data.copy()     # v13: boolean gövdeyi silerse geri al, başka çözücü dene
    kutu0 = [round(q, 3) for c in (GOV.bound_box[0], GOV.bound_box[6]) for q in c]
    for coz in ("EXACT", "MANIFOLD", "FLOAT"):
        try:
            bo = GOV.modifiers.new("cep", "BOOLEAN"); bo.object = k; bo.solver = coz; uygula(GOV)
        except Exception as e: print("cep hata", k.name, coz, e)
        for m in list(GOV.modifiers): GOV.modifiers.remove(m)
        bpy.context.view_layer.update(); kutu1 = [round(q, 3) for c in (GOV.bound_box[0], GOV.bound_box[6]) for q in c]
        if len(GOV.data.vertices) > 0.7 * n0 and max(abs(u - v) for u, v in zip(kutu0, kutu1)) < 0.03: break
        print("CEP GERI ALINDI", k.name, coz, n0, "→", len(GOV.data.vertices), flush=True); GOV.data = yedek.copy()
    bpy.data.objects.remove(k, do_unlink=True)

# ------------------------------------------------------------------ stüdyo
w = bpy.data.worlds.new("dunya"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.012, 0.012, 0.014, 1) if KOYU else (0.62, 0.63, 0.65, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); zem = bpy.context.active_object
zem.data.materials.append(mat("zemin", (0.02, 0.02, 0.022) if KOYU else (0.55, 0.56, 0.58), metal=0.0, puruz=0.12 if KOYU else 0.18, kaplama=0.4 if KOYU else 0.0))
def isik(ad, loc, rot, guc, boy, renk=(1, 1, 1)):
    l = bpy.data.lights.new(ad, "AREA"); l.energy = guc; l.size = boy[0]; l.shape = "RECTANGLE"; l.size_y = boy[1]; l.color = renk
    o = bpy.data.objects.new(ad, l); o.location = loc; o.rotation_euler = rot; sc.collection.objects.link(o)
    o.visible_camera = False
isik("ust", (-1.5, 0, 4.6), (0, 0, 0), 420, (5, 1.4))
isik("sol", (-1.5, 4.0, 1.6), (math.radians(-70), 0, 0), 260, (6, 1.2))
isik("sag", (-1.5, -4.0, 1.6), (math.radians(70), 0, 0), 260, (6, 1.2))
isik("on_dolgu", (4, 0, 1.0), (0, math.radians(80), 0), 90, (2, 1.5))
isik("kalca_vurgu", (-4.5, -4.5, 2.2), (math.radians(60), 0, math.radians(-40)), 380, (4, 0.6))
isik("arka_dolgu", (-7.5, 0, 1.4), (0, math.radians(-80), 0), 220, (3, 1.6))
isik("altin_kenar", (-6, 3, 1.2), (math.radians(-80), 0, math.radians(-120)), 600, (5, 0.3), (1.0, 0.72, 0.38))
# arka planda altın yay (stüdyo imzası)
cu = bpy.data.curves.new("yay", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.012
sp = cu.splines.new("POLY"); th = np.linspace(math.radians(195), math.radians(345), 80); sp.points.add(len(th) - 1)
for p, t in zip(sp.points, th): p.co = (-1.5 + 9 * math.cos(t), 6 + 9 * math.sin(t) + 9, 0.6 + 2.2 * math.sin((t - th[0]) / (th[-1] - th[0]) * math.pi), 1)
ya = bpy.data.objects.new("altin_yay", cu); ya.hide_render = True; sc.collection.objects.link(ya); ya.data.materials.append(mat("yay", (1.0, 0.62, 0.25), yay=14))

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.cycles.samples = 24 if HIZLI else 64
try: sc.cycles.use_denoising = True
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = (960, 540) if HIZLI else (1600, 900)
sc.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
sc.view_settings.look = "None"
cam_d = bpy.data.cameras.new("kamera"); cam_d.lens = 55; cam = bpy.data.objects.new("kamera", cam_d); sc.collection.objects.link(cam); sc.camera = cam
hedef = B(1450, 300, 0)
def bak(ad, az, el, mesafe, lens=55, h_ofset=0.0):
    cam_d.lens = lens
    a, e = math.radians(az), math.radians(el)
    cam.location = hedef + Vector((mesafe * math.cos(e) * math.cos(a), mesafe * math.cos(e) * math.sin(a), mesafe * math.sin(e) + h_ofset))
    d = (hedef - cam.location); cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = str(OUT / f"{ad}.png"); bpy.ops.render.render(write_still=True); print("render", sc.render.filepath, flush=True)
gorunusler = [("gt_ref_34", 142, 6, 9.0, 70), ("gt_on_34", 35, 9, 7.2), ("gt_yan", 90, 3, 8.5), ("gt_arka_34", 150, 12, 7.2), ("gt_on", 0, 6, 7.0), ("gt_arka", 180, 4, 8.0, 70), ("gt_ust_34", 45, 38, 7.5)]
sec = [a for a in sys.argv if a.startswith("gt_")]
if "olcu" in sys.argv: sys.exit()
for g in gorunusler:
    if not sec or g[0] in sec: bak(*g)
if "kaydet" in sys.argv: bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "vaccino_gt_v13eskiz.blend"))
