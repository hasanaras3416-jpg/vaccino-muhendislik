"""Vaccino GT kabuk — üretim parçalı CAD (Rev A, 5 Ara 2026). Blender stil modeli (tasarim/gt3d/gt_kabuk.py) ile aynı
istasyon tablosundan NURBS loft; 3 mm karbon sandviç kabuk; kalıp parçalarına ayrılmış; camlar, lambalar, ızgara,
trim ve bağlantı elemanları ayrı gövdeler. Koordinat: şase (X geri, Y yukarı, zemin −164, Z sola), mm.
Parçalar: ön tampon (ızgara, far yuvaları, hava girişleri) · ön clamshell (kaput + ön çamurluklar, öne devrilir) ·
kabin üstü (tavan, A/C direkleri, arka yan camlar) · kapı ×2 (cam dahil, menteşe + kilit) · marşpiyel ×2 · arka clamshell ·
arka tampon (stop yuvaları, plaka nişi, difüzör) · iç çamurluk ×4 · ön/arka cam · lamba ve trim parçaları."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
from cad.build123d import memo
sys.path.insert(0, str(Path(__file__).parent))

KAL = 3.0
X_KAMM = 2995.0                 # v5: düz Kamm arka yüzü (CR-Z karakteri, keskin kenar)
W_TAVAN = 612.0                 # Wmax tavanı (dış yüzey ≈ ±622 → genişlik ≈1245, kurala ~55 mm pay)
IZ_YARI = 540.0                 # teker merkezi yarı iz (v5: iz 1080)
YUVA_R = 312.0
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
    [2750,  -45,  575, 640, 590,  548,  680,  360,  722,  748],
    [2960,  -25,  545, 598, 560,  500,  640,  320,  688,  698],   # v5 arka: kuyruk daralır (boat-tail), ducktail kenarı yükselir
    [3012,   60,  505, 548, 520,  465,  600,  300,  672,  680],   # v5: Kamm kesiti — dik, düz arka yüz
], float)
IST[:, [5, 7]] *= 0.973
IST[:, 2] = np.minimum(IST[:, 2] * 0.973, 560.0)   # v5: genişlik payı — iz 1080 ile çamurluklar daraltıldı
IST[:, 3] = np.minimum(IST[:, 3] * 0.973, W_TAVAN)

def ara(x):
    return np.array([np.interp(x, IST[:, 0], IST[:, j]) for j in range(IST.shape[1])])
def belt(x): return float(ara(x)[6])
def zre(x): return float(ara(x)[8])

def kesit(r, ic=0.0, alt=0.0):
    X, zb, Ws, Wm, zsh, Wb, zbe, Wr, zre_, zt = r
    Ws, Wm, Wb, Wr = Ws - ic, Wm - ic, Wb - ic, Wr - ic; zt -= ic; zre_ -= ic; zb = zb + ic - alt
    return [(0, zb), (0.5 * Ws, zb), (0.93 * Ws, zb + 8), (Ws, zb + 70),
            (Ws + 0.38 * (Wm - Ws), zb + 0.58 * (zsh - zb)), (Wm, zsh),
            (Wm - 0.25 * (Wm - Wb), zsh + 0.5 * (zbe - zsh)), (Wb, zbe),
            (Wb + 0.45 * (Wr - Wb), zbe + 0.55 * (zre_ - zbe)), (Wr, zre_),
            (0.62 * Wr, zt - 0.25 * (zt - zre_)), (0.3 * Wr, zt - 0.04 * (zt - zre_)), (0, zt)]

def tel(r, ic=0.0, alt=0.0, olcek=1.0, dx=0.0):
    yar = kesit(r, ic, alt); cz = 0.5 * (yar[0][1] + yar[-1][1])
    tam = yar[:-1] + [yar[-1]] + [(-w, z) for w, z in reversed(yar[1:-1])]
    v = [bd.Vector(r[0] + dx, cz + (z - cz) * olcek, w * olcek) for w, z in tam]
    return bd.Wire([bd.Edge.make_spline(v, periodic=True)])

def istasyonlar():
    rows = []
    for i in range(len(IST) - 1):
        a, b = IST[i], IST[i + 1]; rows.append(a)
        if b[0] - a[0] > 240: rows.append(0.5 * (a + b))
    rows.append(IST[-1]); return rows

def KUYRUK_KAPAK(ic=0.0):
    return ((0.96, 3 - ic * 0.2), (0.85, 6 - ic * 0.4), (0.55, 9 - ic * 0.7), (0.22, 10 - ic))

@memo
def govde_kati(ic=0.0, alt=0.0):
    R = istasyonlar()
    on = [tel(R[0], ic, alt, k, -d) for k, d in ((0.25, 14 - ic), (0.62, 10 - ic * 0.7), (0.88, 5 - ic * 0.3))]
    s = bd.Solid.make_loft(on + [tel(r, ic, alt) for r in R], ruled=False)
    return s & kutu(-400, X_KAMM - ic, -600, 1600, -1200, 1200)

AKSLAR = (475.0, 2475.0)
def yuva_kesici(r=YUVA_R):
    out = None
    for x in AKSLAR:
        for sz in (1, -1):
            c = bd.Solid.make_cylinder(r, 400, bd.Plane(origin=(x, 115.0, sz * 430.0), z_dir=(0, 0, sz)))
            out = c if out is None else out + c
    return out

def prizma_yan(poly, z0=-900, z1=900):
    w = bd.Wire.make_polygon([bd.Vector(x, y, z0) for x, y in poly], close=True)
    return bd.extrude(bd.Face(w), z1 - z0, dir=(0, 0, 1))
def prizma_on(poly, x0=-400, x1=400):
    """Önden görünüş (u=Z, v=Y) çokgeni, X boyunca."""
    w = bd.Wire.make_polygon([bd.Vector(x0, v, u) for u, v in poly], close=True)
    return bd.extrude(bd.Face(w), x1 - x0, dir=(1, 0, 0))
def kutu(x0, x1, y0, y1, z0, z1):
    return bd.Box(x1 - x0, y1 - y0, z1 - z0, align=bd.Align.MIN).moved(bd.Location((x0, y0, z0)))

KAPI = [(1165, 150), (1165, 545), (1235, 660), (1890, 925), (1905, 612), (2080, 600), (2095, 150)]
def kapi_prizma(sz):
    return prizma_yan(KAPI, 300 if sz > 0 else -800, 800 if sz > 0 else -300)
def on_cam_bolge():
    xs = np.linspace(1005, 1645, 20)
    return prizma_yan([(x, belt(x) + 8) for x in xs] + [(1645, 1200), (1005, 1200)])
def yan_cam_bolge(x0, x1, ust_pay=14):
    xs = np.linspace(x0, x1, 24)
    return prizma_yan([(x, belt(x) + 10) for x in xs] + [(x, zre(x) - ust_pay) for x in xs[::-1]])
def arka_cam_bolge():
    xs = np.linspace(2260, 2880, 24)
    reg = prizma_yan([(x, zre(x) - 12) for x in xs] + [(2880, 1200), (2260, 1200)])
    return reg & kutu(2200, 3000, 0, 1300, -330, 330)

IZ = [(-300, 330), (300, 330), (380, 270), (400, 140), (330, 60), (-330, 60), (-400, 140), (-380, 270)]
def far_poly(sz): return [(sz * 330, 360), (sz * 470, 375), (sz * 610, 420), (sz * 640, 400), (sz * 600, 350), (sz * 420, 335)]
def giris_poly(sz): return [(sz * 440, 40), (sz * 600, 50), (sz * 620, 200), (sz * 470, 150)]
def stop_poly(sz): return [(sz * 250, 440), (sz * 430, 446), (sz * 458, 476), (sz * 430, 506), (sz * 255, 500)]
ISIK_BANDI = [(-252, 465), (252, 465), (252, 475), (-252, 475)]
PLAKA = [(-260, 290), (260, 290), (260, 400), (-260, 400)]
ARKA_PANEL = [(-300, 240), (300, 240), (300, 438), (240, 446), (-240, 446), (-300, 438)]
KILIC = [(840, 98), (1500, 136), (2000, 206), (2270, 302), (2244, 318), (1976, 228), (1478, 158), (835, 118)]

TABAN_ACIK = 470.0          # alt açıklık yarı genişliği (şase tabanı burada; kabuk alt kenarı borulara bağlanır)
BOLUM = dict(on_tampon=(-200, 130), on_clamshell=(130, 1000), kabin=(1000, 2250), arka_clamshell=(2250, 2885), arka_tampon=(2885, X_KAMM))

def tum_x():
    xs = set(float(v) for v in IST[:, 0])
    for i in range(len(IST) - 1):
        if IST[i + 1, 0] - IST[i, 0] > 240: xs.add(0.5 * (IST[i, 0] + IST[i + 1, 0]))
    for a, b in BOLUM.values(): xs.update([a, b])
    return sorted(x for x in xs if IST[0, 0] <= x <= IST[-1, 0])

def yuzey(x0, x1, uzat=True):
    """[x0, x1] arası dış yüzey (NURBS, istasyon telleri); uçlarda burun/kuyruk kapakları dahil."""
    tx = tum_x()
    ic = [x for x in tx if x0 + 1e-6 < x < x1 - 1e-6]
    once = [x for x in tx if x <= x0 + 1e-6][-2 if uzat else -1:]                  # bölüm dışına bir istasyon taşı (uç koşulu taşmasın), sonra kırp
    sonra = [x for x in tx if x >= x1 - 1e-6][:2 if uzat else 1]
    xs = once + ic + sonra
    teller = [tel(ara(x)) for x in xs]
    if x0 <= IST[0, 0]:
        r = ara(IST[0, 0]); teller = [tel(r, 0, 0, k, -d) for k, d in ((0.25, 14), (0.62, 10), (0.88, 5))] + teller
    sh = bd.Solid.make_loft(teller, ruled=False)
    fs = sorted(sh.faces(), key=lambda f: -f.area)
    if xs[0] < x0 - 1e-6 or xs[-1] > x1 + 1e-6:
        k = fs[0] & kutu(x0, x1, -1000, 2000, -1500, 1500)
        lat = max(k.faces(), key=lambda q: q.area)
        fs = [lat] + [q for q in fs[1:] if q.geom_type == bd.GeomType.PLANE and q.area < 100000]
    return fs

def kapaklar(fs, ad, renk, dx):
    """Loft uçlarındaki düzlemsel kapak yüzleri: burunda ızgara arkası, kuyrukta plaka paneli (içe gömülü)."""
    out = []
    for i, q in enumerate(fs[1:]):
        if q.geom_type != bd.GeomType.PLANE or q.area > 100000: continue   # bölge sınırındaki kesit yüzleri değil, yalnız uç kapakları
        try:
            s = bd.Solid.thicken(q, 3.0).moved(bd.Location((dx, 0, 0))); s.label = f"{ad}_{i}" if i else ad; s.color = renk; out.append(s)
        except Exception as e: print("kapak atlandı", ad, e)
    return out

def kalin(f, t=KAL):
    return _kalin_yon(f, t)

def yuz_kes(f, aletler, min_alan=2000.0):
    """Yüz(ler)den aletleri çıkarır; kesimle ayrılan TÜM parçalar tutulur (A direği, cowl gibi dar şeritler kaybolmasın)."""
    for a in aletler:
        try:
            r = f - a
            fs = [q for q in (r.faces() if hasattr(r, "faces") else [r]) if q.area > min_alan]
            f = fs[0] if len(fs) == 1 else bd.Compound(fs)
        except Exception as e:
            print("kesim atlandı", e)
    return f

def taban_kesici(): return kutu(-300, 3300, -400, 6, -TABAN_ACIK, TABAN_ACIK)   # v5: kesit tabanındaki dalga şeritleri de açıklıkta kalsın

def _kalin_yon(q, kal):
    """Et kalınlığı her zaman gövdenin İÇİNE: yüzün bir kenar noktasında normalin yönü gövde katısına göre sınanır."""
    G = govde_kati()
    yon = None
    for e in q.edges()[:6]:
        p = e.position_at(0.5)
        try: n = q.normal_at(p)
        except Exception: continue
        a, b = G.is_inside(p + n * 2.0), G.is_inside(p - n * 2.0)
        if a != b: yon = 1.0 if a else -1.0; break
    s = bd.Solid.thicken(q, (yon or -1.0) * kal)
    if s.volume < 0: s = bd.Solid(s.wrapped.Reversed())
    return s

def _parca(f, ad, renk, kal=KAL):
    fs = f.faces() if isinstance(f, bd.Compound) else [f]
    ss = []
    for q in fs:
        if q.area <= 2000.0: continue
        s = _kalin_yon(q, kal)
        if s.is_valid or q.area > 30000.0: ss.append(s)              # küçük geçersiz şeritleri (kesim artığı) at
    s = ss[0] if len(ss) == 1 else bd.Compound(ss)
    s.label = ad; s.color = renk; return s

KARBON, ALT, CAM_, IZG, LENS, STOP, ALTIN = "#2b2f35", "#121315", "#1b2633", "#0d0e10", "#0a0b0d", "#c1121f", "#cbb98b"

CAM = bd.Color(0.10, 0.15, 0.20, 0.55)        # füme cam (yarı saydam)

@memo
def parcalar_ham():
    out = []
    yk = yuva_kesici(); tk = taban_kesici()
    # ---- ön tampon: kapak + ön yüz; ızgara, far yuvaları, hava girişleri delik; içeride yuva çeperi + insert
    f = yuzey(*BOLUM["on_tampon"])
    ana = f[0]
    deliks = [prizma_on(IZ), prizma_on(far_poly(1)), prizma_on(far_poly(-1)), prizma_on(giris_poly(1)), prizma_on(giris_poly(-1))]
    on_t = _parca(yuz_kes(ana, [tk, yk] + deliks), "kabuk_on_tampon", KARBON); out.append(on_t)
    for ad, poly, derin, renk in (("izgara", IZ, 40, IZG), ("far_sol", far_poly(1), 16, LENS), ("far_sag", far_poly(-1), 16, LENS),
                                  ("hava_girisi_sol", giris_poly(1), 32, IZG), ("hava_girisi_sag", giris_poly(-1), 32, IZG)):
        try:
            ins = ana & prizma_on(poly)
            ins = max(ins.faces(), key=lambda q: q.area) if hasattr(ins, "faces") else ins
            if ad == "izgara":
                s = prizma_on(poly, -52.0, -49.0)                        # düz, gömme ızgara paneli
            else:
                s = kalin(ins, 3.0).moved(bd.Location((derin, 0, 0)))
            s.label = f"{ad}_insert"; s.color = renk; out.append(s)
            # yuva çeperi: delik kenarından insert'e uzanan 2 mm duvar
            w = bd.Wire.make_polygon([bd.Vector(-400, v, u) for u, v in poly], close=True)
            dis = bd.extrude(bd.Face(w), 800, dir=(1, 0, 0)); icp = bd.offset(dis, -2.0)
            duvar = (dis - icp) & govde_kati() & kutu(-300, 400, -400, 1300, -900, 900)
            arka_sinir = -52.0 if ad == "izgara" else max(p.X for p in ins.vertices()) + derin
            duvar = duvar & kutu(-300, arka_sinir, -400, 1300, -900, 900)
            try:
                d2 = duvar - s - on_t                                        # insert ile hacim paylaşmasın
                if d2._wrapped and d2.volume > 0.3 * duvar.volume: duvar = d2
            except Exception: pass
            duvar.label = f"{ad}_yuva_ceperi"; duvar.color = IZG; out.append(duvar)
            if ad == "izgara":                                           # Jaguar XE esinli yatay altın çıtalar
                ic = prizma_on(poly, -75.0, -52.0) & govde_kati(2.5)
                for j, yy in enumerate((105, 150, 195, 240, 285)):
                    try:
                        c = (kutu(-75.0, -52.0, yy - 4, yy + 4, -420, 420) & ic) - duvar
                        if c._wrapped and c.volume > 100: c.label = f"izgara_citasi_{j + 1}"; c.color = ALTIN; out.append(c)
                    except Exception as e: print("çıta atlandı", j, e)
        except Exception as e:
            print("insert atlandı", ad, e)
    # ---- ön clamshell
    f = yuzey(*BOLUM["on_clamshell"])
    cs = _parca(yuz_kes(f[0], [tk, yk]), "kabuk_on_clamshell", KARBON); out.append(cs)
    for i, p in enumerate(out):
        if (p.label or "").startswith(("far_", "hava_girisi_", "izgara_")):
            try:
                q = p - cs
                if q._wrapped and q.volume > 0.5 * p.volume: q.label, q.color = p.label, p.color; out[i] = q
            except Exception: pass
    # ---- kabin: ön cam, kapılar (camlarıyla), arka yan camlar, marşpiyeller, kabin üstü
    f = yuz_kes(yuzey(*BOLUM["kabin"])[0], [tk, yk])
    bolgeler = [("cam_on", on_cam_bolge(), CAM, 5.0)]
    for sz, t in ((1, "sol"), (-1, "sag")):
        kp = kapi_prizma(sz)
        kcam = yan_cam_bolge(1250, 1880) & kp
        bolgeler += [(f"cam_kapi_{t}", kcam, CAM, 4.0), (f"kabuk_kapi_{t}", kp - kcam, KARBON, KAL),
                     (f"cam_arka_yan_{t}", yan_cam_bolge(1960, 2240, 18) & kutu(1900, 2260, 0, 1200, 300 if sz > 0 else -900, 900 if sz > 0 else -300), CAM, 4.0),
                     (f"kabuk_marspiyel_{t}", kutu(1000, 2250, -400, 150, 300 if sz > 0 else -900, 900 if sz > 0 else -300) - kp, ALT, KAL)]
    kalan = f
    for ad, reg, renk, k in bolgeler:
        try:
            p = kalan & reg
            fs = p.faces() if hasattr(p, "faces") else [p]
            for i, q in enumerate([q for q in fs if q.area > 500]):
                s = kalin(q, k); s.label = ad + (f"_{i}" if i else ""); s.color = renk; out.append(s)
            kalan = yuz_kes(kalan, [reg])
        except Exception as e:
            print("bölge atlandı", ad, e)
    out.append(_parca(kalan, "kabuk_kabin_ust", KARBON))
    # ---- arka clamshell: fastback cam + arka yan camlar delik
    f = yuz_kes(yuzey(*BOLUM["arka_clamshell"])[0], [tk, yk])
    for ad, reg in (("cam_arka", arka_cam_bolge()),
                    ("cam_arka_yan_sol_2", yan_cam_bolge(2250, 2600, 18) & kutu(2240, 2700, 0, 1200, 300, 900)),
                    ("cam_arka_yan_sag_2", yan_cam_bolge(2250, 2600, 18) & kutu(2240, 2700, 0, 1200, -900, -300))):
        try:
            p = f & reg; q = max(p.faces(), key=lambda q: q.area); s = kalin(q, 5.0 if ad == "cam_arka" else 4.0)
            s.label = ad; s.color = CAM; out.append(s); f = yuz_kes(f, [reg])
        except Exception as e: print("arka cam atlandı", ad, e)
    out.append(_parca(f, "kabuk_arka_clamshell", KARBON))
    # ---- arka tampon (v5): yan yüzler + DÜZ Kamm arka yüzü; üstte ducktail dudağı, altında tam genişlik ışık bandı,
    #      uçlarda pençe stop lambaları, ortada gömme plaka, altta ayrı alt panel (valans) + difüzör
    lat = yuzey(*BOLUM["arka_tampon"])[0]
    Gk = govde_kati()
    yuz = max([q for q in Gk.faces() if q.geom_type == bd.GeomType.PLANE and abs(q.center().X - X_KAMM) < 1.0], key=lambda q: q.area)
    sinir = np.array([[e.position_at(t).Y, abs(e.position_at(t).Z)] for e in yuz.edges() for t in np.linspace(0, 1, 60)])
    yt, yb = sinir[:, 0].max(), sinir[:, 0].min()
    def w(y, tol=10.0):
        m = np.abs(sinir[:, 0] - y) < tol
        return float(sinir[m, 1].max()) if m.any() else 0.0
    Y_DUDAK = yt - 40.0; Y_BANT = (Y_DUDAK - 20.0, Y_DUDAK - 10.0); Y_VALANS = 175.0
    bant = [(-w(Y_BANT[0]) + 30, Y_BANT[0]), (w(Y_BANT[0]) - 30, Y_BANT[0]), (w(Y_BANT[1]) - 30, Y_BANT[1]), (-w(Y_BANT[1]) + 30, Y_BANT[1])]
    def pence(sz, k):
        z0 = w(Y_BANT[0] - 20) - 45 - 38 * k; h0, h1 = Y_BANT[0] - 12, Y_BANT[0] - 92
        return [(sz * z0, h0), (sz * (z0 - 16), h0), (sz * (z0 - 16 - 46), h1), (sz * (z0 - 46), h1)]
    PANEL = [(-290, 228), (290, 228), (290, 412), (-290, 412)]; PL = [(-260, 265), (260, 265), (260, 375), (-260, 375)]
    yuvalar = [prizma_on(bant, 2700, 3200), prizma_on(PANEL, 2700, 3200)] + [prizma_on(pence(sz, k), 2700, 3200) for sz in (1, -1) for k in range(3)]
    valans_k = kutu(2700, 3200, -600, Y_VALANS, -1200, 1200)
    arka_yuz = yuz_kes(yuz, [tk] + yuvalar + [valans_k, kutu(2700, 3200, Y_DUDAK, 2000, -1200, 1200)])
    yanlar = yuz_kes(lat, [tk, yk])
    p1, p2 = _parca(yanlar, "kabuk_arka_tampon", KARBON), _parca(arka_yuz, "_ay", KARBON)
    tampon = bd.Compound([*(p1.solids()), *(p2.solids())]); tampon.label = "kabuk_arka_tampon"; tampon.color = KARBON; out.append(tampon)
    try:                                                              # alt valans: ayrı kalıp parçası, mat siyah
        v = _parca(yuz_kes(yuz & valans_k, [tk]), "arka_valans", ALT)
        v2 = v - tampon
        if v2._wrapped and v2.volume > 0.5 * v.volume: v2.label, v2.color = v.label, v.color; v = v2
        out.append(v)
    except Exception as e: print("valans atlandı", e)
    try:                                                              # ducktail dudağı: arka yüzün üst bandı, 30 mm dışarı taşar
        ust = yuz & kutu(2700, 3200, Y_DUDAK, 2000, -1200, 1200)
        d = bd.extrude(max(ust.faces(), key=lambda q: q.area), 30.0, dir=(1, 0, 0)) - bd.extrude(max(ust.faces(), key=lambda q: q.area), 30.0, dir=(1, 0, 0)).moved(bd.Location((3.0, -4.0, 0)))
        d = bd.extrude(max(ust.faces(), key=lambda q: q.area), 30.0, dir=(1, 0, 0))
        d.label = "spoiler_dudagi"; d.color = KARBON; out.append(d)
    except Exception as e: print("dudak atlandı", e)
    X_NIS = X_KAMM - 16.0                                            # gömme plaka nişi
    pan = prizma_on(PANEL, X_NIS - 3, X_NIS); pan.label = "plaka_nisi_tabani"; pan.color = IZG; out.append(pan)
    cep = None
    for bx in (kutu(X_NIS, X_KAMM - 3, 228, 230, -290, 290), kutu(X_NIS, X_KAMM - 3, 410, 412, -290, 290),
               kutu(X_NIS, X_KAMM - 3, 230, 410, 288, 290), kutu(X_NIS, X_KAMM - 3, 230, 410, -290, -288)):
        cep = bx if cep is None else cep + bx
    cep.label = "plaka_nisi_ceperi"; cep.color = IZG; out.append(cep)
    pl = prizma_on(PL, X_NIS, X_NIS + 2); pl.label = "plaka"; pl.color = "#e5e7eb"; out.append(pl)
    s = prizma_on(bant, X_KAMM - 8, X_KAMM - 4); s.label = "isik_bandi_insert"; s.color = STOP; out.append(s)
    for sz, t in ((1, "sol"), (-1, "sag")):
        for k in range(3):
            s = prizma_on(pence(sz, k), X_KAMM - 7, X_KAMM - 3); s.label = f"stop_pence_{t}_{k + 1}"; s.color = STOP; out.append(s)
    # ---- difüzör: tampon altında yukarı kalkan rampa + 5 dikey kanatçık (karbon)
    try:
        G = govde_kati()
        X0, X1, Y0, Y1 = 2880.0, X_KAMM - 4.0, 6.0, 80.0
        def plaka_xy(pts, z0, z1):
            w = bd.Wire.make_polygon([bd.Vector(x, y, z0) for x, y in pts], close=True)
            return bd.extrude(bd.Face(w), z1 - z0, dir=(0, 0, 1))
        r0 = plaka_xy([(X0, Y0), (X1, Y1), (X1, Y1 + 3), (X0, Y0 + 3)], -440, 440) & G
        try:
            rampa = r0 - tampon
            if not rampa._wrapped or rampa.volume > r0.volume or rampa.bounding_box().size.X > r0.bounding_box().size.X + 1: rampa = r0
        except Exception: rampa = r0
        rampa.label = "difuzor"; rampa.color = KARBON; out.append(rampa)
        for j, zf in enumerate((-280, -140, 0, 140, 280)):
            k0 = plaka_xy([(X0 + 20, Y0), (X1, Y1), (X1, Y0)], zf - 2, zf + 2) & G
            try:
                k = k0 - tampon
                if not k._wrapped or k.volume > k0.volume or k.bounding_box().size.X > k0.bounding_box().size.X + 1: k = k0
            except Exception: k = k0
            if k._wrapped and k.volume > 50: k.label = f"difuzor_kanatcigi_{j + 1}"; k.color = KARBON; out.append(k)
    except Exception as e: print("difüzör atlandı", e)
    return out

@model
def gt_kabuk():
    return bd.Compound(children=parcalar_ham(), label="gt_kabuk")

if __name__ == "__main__":
    print("gt_kabuk", gt_kabuk().id)
