# /// script
# dependencies = ["scipy"]
# ///
"""Vaccino GT — 3B kabuk v3 (gömülü ızgara/girişler/far ve stop cepleri, arka panel, keskin omuz). Önceki: v2 (tekerler dışa: iz 1160, gövde 20 mm alçak, sıkı davlumbaz) (Blender). Eskiz v3 oranları: uzun kaput, kaputtan cama akan ön cam, alçak tavan, fastback + kesik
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
OUT = Path(__file__).resolve().parent / "render" / "v5"; OUT.mkdir(parents=True, exist_ok=True)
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
    [ 700,  -45,  585, 646, 450,  608,  470,  480,  460,  468],
    [ 900,  -45,  575, 640, 456,  590,  492,  455,  492,  502],
    [1000,  -45,  570, 635, 460,  576,  522,  470,  562,  562],
    [1200,  -45,  565, 628, 470,  562,  560,  468,  702,  714],
    [1450,  -45,  565, 625, 480,  556,  576,  455,  842,  866],
    [1700,  -45,  565, 625, 490,  556,  590,  445,  902,  932],
    [1900,  -45,  565, 628, 505,  556,  606,  440,  917,  952],
    [2150,  -45,  570, 635, 530,  560,  626,  430,  897,  935],
    [2475,  -45,  585, 648, 580,  566,  652,  400,  832,  858],
    [2750,  -45,  575, 640, 585,  548,  660,  360,  722,  748],   # v5: şase arka üst düğümü (2680, 722) bu kesitin içinde
    [2900,  -35,  560, 625, 565,  520,  628,  335,  646,  664],   # fastback camı ducktail'e kadar iner
    [3020,   10,  530, 585, 530,  485,  590,  330,  628,  648],   # ducktail: fastback eğiminin ~40 mm üstünde kalkış
    [3075,   75,  490, 535, 480,  455,  566,  300,  600,  612],   # kısa, içe dönen kuyruk yüzü
], float)
IST[:, [5, 7]] *= 0.973                                     # v5/v6 genişlik (CAD ile aynı)
IST[:, 2] = np.minimum(IST[:, 2] * 0.973, 560.0)
IST[:, 3] = np.minimum(IST[:, 3] * 0.973, 600.0)
KOLON = 13          # yarım kesit nokta sayısı (alt orta → üst orta)

def kesit(r):
    X, zb, Ws, Wm, zsh, Wb, zbe, Wr, zre, zt = r
    return [(0, zb), (0.5 * Ws, zb), (0.93 * Ws, zb + 8), (Ws, zb + 70),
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
        if k <= 3 and xm < 2990: m = 1                                                # kuyruk yüzünde alt karbon şerit yok (valans çıkartması var)
        if k >= 7 and 1000 <= xm <= 1650: m = 2                                      # ön cam
        elif k in (7, 8) and 1150 <= xm <= 2700: m = 2                               # yan camlar
        elif k >= 8 and 2200 <= xm <= 2985: m = 2                                    # fastback cam (ducktail'e kadar)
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
    boya=mat("antrasit_metalik", srgb("#454a52"), metal=0.6, puruz=0.34, kaplama=1.0),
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
    if gorunus == "on" and nrm.x < 0.12: return None, None        # kaput üstüne / yana taşmasın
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
    cikartma(f"kilic_{sz}", "yan", KILIC, M["altin"], ofset=0.8, adim=4, sz=sz)
    cikartma(f"kapi_alti_{sz}", "yan", [(820, 60), (1500, 95), (2150, 150), (2150, 120), (1500, 60), (820, 30)], M["karbon"], ofset=0.5, adim=8, sz=sz)
    cizgi(f"kapi_derzi_{sz}", "yan", KAPI + [(1160, 150)], M["derz"], kalin=1.6, ofset=0.4, sz=sz, n=200)
    cizgi(f"kapi_kolu_{sz}", "yan", [(1690, 505), (1780, 505)], M["altin"], kalin=3.5, ofset=2.0, sz=sz, n=6)
    cizgi(f"on_clam_derzi_{sz}", "yan", [(870, 470), (880, 300), (900, 120), (930, -10)], M["derz"], kalin=1.4, ofset=0.4, sz=sz, n=30)
    cizgi(f"arka_clam_derzi_{sz}", "yan", [(2150, 610), (2170, 400), (2180, 150), (2190, -10)], M["derz"], kalin=1.4, ofset=0.4, sz=sz, n=30)
    pass  # v5: yan stop yerine bant dönüşü (arka blok)
    #    cikartma(f"yan_stop_{sz}", "yan", [(2940, 560), (3005, 570), (3010, 520), (2950, 512)], M["stop_cam"], ofset=1.0, adim=4, sz=sz)

# ------------------------------------------------------------------ arka (v5 · B): ducktail altında tam genişlik ışık bandı + pençe uçları,
#                                                                     VACCINO yazısı, gömme plaka, acil durdurma butonu, koyu valans + difüzör
BY = 586                                                                     # bant ekseni (ducktail dudağının hemen altı)
BANT = [(-500, BY - 7), (500, BY - 7), (540, BY), (500, BY + 7), (-500, BY + 7), (-540, BY)]
cikartma("isik_bandi", "arka", BANT, M["stop_cam"], ofset=1.8, adim=3, kalin=2.5)
cizgi("isik_bandi_led", "arka", [(-500, BY), (500, BY)], M["led_kirmizi"], kalin=1.6, ofset=4.5, n=80)
for sz in (1, -1):
    for k in range(3):
        u0 = 505 - 34 * k
        cikartma(f"pence_{sz}_{k}", "arka", [(sz * u0, BY - 10), (sz * (u0 - 12), BY - 10), (sz * (u0 - 38), BY - 52), (sz * (u0 - 26), BY - 52)],
                 M["stop_cam"], ofset=1.6, adim=2, yumusak=False, kalin=2.0)
        cizgi(f"pence_led_{sz}_{k}", "arka", [(sz * (u0 - 6), BY - 12), (sz * (u0 - 32), BY - 50)], M["led_kirmizi"], kalin=1.2, ofset=3.6, n=10)
    cikartma(f"yan_bant_{sz}", "yan", [(3000, BY + 6), (3080, BY + 6), (3080, BY - 6), (3010, BY - 6)], M["stop_cam"], ofset=1.6, adim=3, sz=sz)
PL = [(-262, 255), (262, 255), (262, 365), (-262, 365)]
cikartma("plaka_nisi", "arka", [(-285, 238), (285, 238), (285, 382), (-285, 382)], M["tavan"], ofset=0.6, adim=8, yumusak=False)
cikartma("plaka", "arka", PL, mat("plaka", (0.82, 0.83, 0.86), puruz=0.35), ofset=1.2, adim=6, yumusak=False, kalin=1.5)
cikartma("valans", "arka", [(-560, -60), (560, -60), (545, 115), (380, 128), (-380, 128), (-545, 115)], M["karbon"], ofset=0.8, adim=10)
for i in range(-2, 3):
    cizgi(f"difuzor_kanat_{i}", "arka", [(i * 150, -50), (i * 150, 110)], M["tavan"], kalin=7, ofset=7, n=8)
for sz in (1, -1):
    cizgi(f"reflektor_{sz}", "arka", [(sz * 470, 20), (sz * 470, 85)], M["stop_cam"], kalin=7, ofset=2, n=6)
loc, nrm = isin("arka", 0, BY - 40)
bpy.ops.object.text_add(location=loc + nrm * 0.002); tx = bpy.context.active_object; tx.data.body = "V A C C I N O"
tx.data.size = 0.036; tx.data.align_x = "CENTER"; tx.data.extrude = 0.0012; tx.rotation_euler = (math.pi / 2, 0, -math.pi / 2); tx.data.materials.append(M["altin"])
loc, nrm = isin("arka", 395, 420)                                              # acil durdurma butonu (Robotaksi)
bpy.ops.mesh.primitive_cylinder_add(radius=0.026, depth=0.016, vertices=48, location=loc + nrm * 0.006)
bt = bpy.context.active_object; bt.rotation_euler = (0, math.pi / 2, 0); bt.data.materials.append(M["stop_cam"]); bt.name = "acil_durdurma"
bpy.ops.mesh.primitive_cylinder_add(radius=0.032, depth=0.006, vertices=48, location=loc + nrm * 0.002)
bt2 = bpy.context.active_object; bt2.rotation_euler = (0, math.pi / 2, 0); bt2.data.materials.append(M["tavan"])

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

# ------------------------------------------------------------------ tekerler
def teker(x, sz):
    c = B(x, 115, sz * TEKER_Z)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.279, depth=0.095, vertices=128, location=c, rotation=(math.pi / 2, 0, 0))
    t = bpy.context.active_object; t.data.materials.append(M["lastik"]); t.name = "lastik"
    bv = t.modifiers.new("b", "BEVEL"); bv.width = 0.03; bv.segments = 8; uygula(t)
    for p in t.data.polygons: p.use_smooth = True
    bpy.ops.mesh.primitive_cylinder_add(radius=0.214, depth=0.012, vertices=128, location=c + Vector((0, sz * 0.046, 0)), rotation=(math.pi / 2, 0, 0))
    j = bpy.context.active_object; j.data.materials.append(M["jant"]); j.name = "jant_kapagi"
    bpy.ops.mesh.primitive_torus_add(major_radius=0.205, minor_radius=0.004, location=c + Vector((0, sz * 0.053, 0)), rotation=(math.pi / 2, 0, 0), major_segments=128)
    r = bpy.context.active_object; r.data.materials.append(M["altin"]); r.name = "jant_halka"
    for k in range(6):                                         # türbin kanatları
        cu = bpy.data.curves.new("kanat", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.004
        sp = cu.splines.new("POLY"); t_ = np.linspace(0, 1, 14); sp.points.add(len(t_) - 1)
        for p, tt in zip(sp.points, t_):
            rr = 0.045 + 0.155 * tt; th = k * math.pi / 3 + 0.9 * tt
            p.co = (c.x + rr * math.cos(th), c.y + sz * 0.054, c.z + rr * math.sin(th), 1)
        o = bpy.data.objects.new("kanat", cu); sc.collection.objects.link(o); o.data.materials.append(M["lidar"])
    bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.01, vertices=64, location=c + Vector((0, sz * 0.056, 0)), rotation=(math.pi / 2, 0, 0))
    g = bpy.context.active_object; g.data.materials.append(M["altin"])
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
    bo = GOV.modifiers.new("cep", "BOOLEAN"); bo.object = k; bo.solver = "EXACT"
    try: uygula(GOV)
    except Exception as e: print("cep atlandı", k.name, e)
    bpy.data.objects.remove(k, do_unlink=True)

# ------------------------------------------------------------------ stüdyo
w = bpy.data.worlds.new("dunya"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.012, 0.012, 0.014, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); zem = bpy.context.active_object
zem.data.materials.append(mat("zemin", (0.008, 0.008, 0.009), metal=0.0, puruz=0.6, kaplama=0.0))
def isik(ad, loc, rot, guc, boy, renk=(1, 1, 1)):
    l = bpy.data.lights.new(ad, "AREA"); l.energy = guc; l.size = boy[0]; l.shape = "RECTANGLE"; l.size_y = boy[1]; l.color = renk
    o = bpy.data.objects.new(ad, l); o.location = loc; o.rotation_euler = rot; sc.collection.objects.link(o)
    o.visible_camera = False
isik("ust", (-1.5, 0, 4.6), (0, 0, 0), 420, (5, 1.4))
isik("sol", (-1.5, 4.0, 1.6), (math.radians(-70), 0, 0), 260, (6, 1.2))
isik("sag", (-1.5, -4.0, 1.6), (math.radians(70), 0, 0), 260, (6, 1.2))
isik("on_dolgu", (4, 0, 1.0), (0, math.radians(80), 0), 90, (2, 1.5))
isik("arka_dolgu", (-7.5, 0, 1.4), (0, math.radians(-80), 0), 220, (3, 1.6))
isik("altin_kenar", (-6, 3, 1.2), (math.radians(-80), 0, math.radians(-120)), 600, (5, 0.3), (1.0, 0.72, 0.38))
# arka planda altın yay (stüdyo imzası)
cu = bpy.data.curves.new("yay", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.012
sp = cu.splines.new("POLY"); th = np.linspace(math.radians(195), math.radians(345), 80); sp.points.add(len(th) - 1)
for p, t in zip(sp.points, th): p.co = (-1.5 + 9 * math.cos(t), 6 + 9 * math.sin(t) + 9, 0.6 + 2.2 * math.sin((t - th[0]) / (th[-1] - th[0]) * math.pi), 1)
ya = bpy.data.objects.new("altin_yay", cu); sc.collection.objects.link(ya); ya.data.materials.append(mat("yay", (1.0, 0.62, 0.25), yay=14))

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
gorunusler = [("gt_on_34", 35, 9, 7.2), ("gt_yan", 90, 3, 8.5), ("gt_arka_34", 150, 12, 7.2), ("gt_on", 0, 6, 7.0), ("gt_arka", 180, 10, 7.0), ("gt_ust_34", 45, 38, 7.5)]
sec = [a for a in sys.argv if a.startswith("gt_")]
for g in gorunusler:
    if not sec or g[0] in sec: bak(*g)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "vaccino_gt_v5.blend"))
