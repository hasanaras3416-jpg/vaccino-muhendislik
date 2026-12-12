"""Vaccino GT kabuk — v10 (8 Ara 2026): v9 + yumuşak kaput–ön cam–tavan profili (src/kabuk_profil.py), silecek/sinyal/acil durdurma oturma düzeltmeleri.
v9 (7 Ara 2026, DEVIR/12): v8 + A direği (ön cam yandan sınırlı, x≥1040 cowl şeridi karbon), 2,5 mm derzler,
silecek (mil, kol, süpürge, motor + braket), ön sinyal, amber pençe sinyalleri, gömme kapı kolları, 4 iç çamurluk. v8: gt_kabuk_cad_v8_yedek.py.
Eski başlık: Vaccino GT kabuk — üretim parçalı CAD (Rev A, 5 Ara 2026). Blender stil modeli (tasarim/gt3d/gt_kabuk.py) ile aynı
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
DERZ = 2.5                      # v9: kalıp parçaları ve kapılar arası derz boşluğu (mm)
ON_CAM_X0 = 1040.0              # v9: ön cam tabanı; 1000–1040 kabin üstüne ait sabit cowl şeridi (silecek mili burada)
# v9: ön camın önden görünüş sınırı (u=Z, v=Y); dışında kalan yan bölge A direği (karbon, kabin üstü)
ON_CAM_ON = [(-497, 400), (497, 400), (497, 522), (374, 905), (345, 1100), (-345, 1100), (-374, 905), (-497, 522)]
X_SON = 3100.0                  # v6: kuyruk bombeli kubbe ile kapanır (Kamm kesimi kaldırıldı)
W_TAVAN = 600.0                 # Wmax tavanı (dış yüzey ≈ ±622 → genişlik ≈1245, kurala ~55 mm pay)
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
    [1900,  -45,  565, 628, 505,  556,  606,  425,  917,  952],
    [2150,  -45,  570, 635, 530,  560,  626,  395,  897,  935],   # v7: tumblehome — cam evi geriye doğru daralır
    [2475,  -45,  585, 640, 575,  560,  652,  385,  832,  858],
    [2750,  -45,  575, 625, 575,  545,  660,  350,  722,  748],   # v7 (Blender v6b): şase arka üst düğümü (2680, 722) içeride
    [2900,  -35,  560, 610, 555,  530,  622,  335,  640,  655],   # fastback camı alçak güverteye iner
    [2990,    0,  545, 595, 535,  515,  598,  400,  605,  612],   # arka güverte (köşeler yuvarlak)
    [3050,   20,  530, 580, 500,  495,  598,  410,  618,  622],   # ducktail dudağı
    [3090,   80,  500, 550, 450,  470,  560,  340,  575,  582],   # dudak altı: geniş, yuvarlak kuyruk yüzü
], float)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kabuk_profil as KP
IST = KP.v10(IST)                                   # v10: yumuşak kaput–ön cam–tavan profili (8 Ara, kaptan)
IST[:, [5, 7]] *= 0.973
_k = (IST[:, 0] >= 1300) & (IST[:, 0] <= 2800)
IST[_k, 5] = np.minimum(IST[_k, 5], 530.0)          # v7: bel hattı hafif içe (Blender v6b ile aynı)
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

def kuyruk_yama(ic=0.0, alt=0.0, D=14.0):
    """v6 kuyruk: son kesitin sınır eğrisinden geçen, merkezde D mm dışa bombe yapan N-kenar doldurma yüzeyi (halka loft'unun
    göbek büzüşmesi yok). Yan yüzle birleşim çizgisi kuyruğun karakter kenarı olur."""
    r = ara(IST[-1, 0]); X = r[0]
    w = tel(r, ic, alt)
    yar = kesit(r, ic, alt); cz = 0.5 * (yar[0][1] + yar[-1][1]); h = 0.5 * (yar[-1][1] - yar[0][1]); W = r[3] - ic
    D = D - ic
    pts = [bd.Vector(X + D, cz, 0), bd.Vector(X + 0.75 * D, cz + 0.55 * h, 0), bd.Vector(X + 0.75 * D, cz - 0.55 * h, 0),
           bd.Vector(X + 0.75 * D, cz, 0.55 * W), bd.Vector(X + 0.75 * D, cz, -0.55 * W)]
    return bd.Face.make_surface(w, surface_points=pts)

def KUYRUK_KAPAK(ic=0.0):
    """v6: arka yüz düz duvar değil, ~36 mm bombeli kubbe (heykelsi, yuvarlak kuyruk)."""
    return ((0.88, 11 - ic * 0.4), (0.6, 21 - ic * 0.8), (0.25, 25 - ic))   # seyrek halka: loft dalgalanmasın; uçtaki kapak plaka nişinde kalır

@memo
def govde_kati(ic=0.0, alt=0.0):
    R = istasyonlar()
    on = [tel(R[0], ic, alt, k, -d) for k, d in ((0.25, 14 - ic), (0.62, 10 - ic * 0.7), (0.88, 5 - ic * 0.3))]
    s = bd.Solid.make_loft(on + [tel(r, ic, alt) for r in R], ruled=False)
    w = tel(R[-1], ic, alt)
    return s + bd.Solid(bd.Shell([kuyruk_yama(ic, alt), bd.Face(w)]))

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

KAPI = [(1165, 100), (1165, 545), (1235, 660), (1890, 925), (1905, 612), (2080, 600), (2095, 100)]   # v9: eşik 150→100 (Madde 46d, 500×800 R50 şablonu)
def kapi_prizma(sz):
    return prizma_yan(KAPI, 300 if sz > 0 else -800, 800 if sz > 0 else -300)
def on_cam_bolge():
    xs = np.linspace(ON_CAM_X0, 1645, 20)
    yan = prizma_yan([(x, belt(x) + 8) for x in xs] + [(1645, 1200), (ON_CAM_X0, 1200)])
    return yan & prizma_on(ON_CAM_ON, 900, 1800)                 # v9: cam yanlara sarılmaz → A direği
def yan_cam_bolge(x0, x1, ust_pay=14):
    xs = np.linspace(x0, x1, 24)
    return prizma_yan([(x, belt(x) + 10) for x in xs] + [(x, zre(x) - ust_pay) for x in xs[::-1]])
def arka_cam_bolge():
    xs = np.linspace(2260, 2950, 28)
    reg = prizma_yan([(x, zre(x) - 12) for x in xs] + [(2950, 1200), (2260, 1200)])
    return reg & kutu(2200, 3000, 0, 1300, -330, 330)

IZ = [(-300, 330), (300, 330), (380, 270), (400, 140), (330, 60), (-330, 60), (-400, 140), (-380, 270)]
def far_poly(sz): return [(sz * 330, 360), (sz * 470, 375), (sz * 610, 420), (sz * 640, 400), (sz * 600, 350), (sz * 420, 335)]
def sinyal_on_poly(sz):
    P = [(sz * 548, 342), (sz * 622, 384), (sz * 614, 397), (sz * 540, 355)]
    return P if sz > 0 else P[::-1]
def giris_poly(sz): return [(sz * 440, 40), (sz * 600, 50), (sz * 620, 200), (sz * 470, 150)]
def stop_poly(sz): return [(sz * 250, 440), (sz * 430, 446), (sz * 458, 476), (sz * 430, 506), (sz * 255, 500)]
ISIK_BANDI = [(-252, 465), (252, 465), (252, 475), (-252, 475)]
PLAKA = [(-260, 290), (260, 290), (260, 400), (-260, 400)]
ARKA_PANEL = [(-300, 240), (300, 240), (300, 438), (240, 446), (-240, 446), (-300, 438)]
KILIC = [(840, 98), (1500, 136), (2000, 206), (2270, 302), (2244, 318), (1976, 228), (1478, 158), (835, 118)]

TABAN_ACIK = 470.0          # alt açıklık yarı genişliği (şase tabanı burada; kabuk alt kenarı borulara bağlanır)
BOLUM = dict(on_tampon=(-200, 130), on_clamshell=(130, 1000), kabin=(1000, 2250), arka_clamshell=(2250, 2960), arka_tampon=(2960, X_SON))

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
    fs = sorted(sh.faces(), key=lambda f: (f.geom_type == bd.GeomType.PLANE, -f.area))   # yan (NURBS) yüz her zaman ilk
    if xs[0] < x0 - 1e-6 or xs[-1] > x1 + 1e-6:
        g0 = DERZ / 2 if x0 > IST[0, 0] + 1e-6 else 0.0            # v9: bölüm sınırlarında derz
        g1 = DERZ / 2 if x1 < IST[-1, 0] - 1e-6 else 0.0
        k = fs[0] & kutu(x0 + g0, x1 - g1, -1000, 2000, -1500, 1500)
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

ALT_SINIR = -50.0          # v9: Madde 45g — kabuk alt kenarı zeminden ≥114 mm (kesit spline taban dalgası −67'ye iniyordu)
def taban_kesici(): return kutu(-300, 3300, -400, 6, -TABAN_ACIK, TABAN_ACIK) + kutu(-300, 3300, -400, ALT_SINIR, -900, 900)   # v5: kesit tabanındaki dalga şeritleri de açıklıkta kalsın

def _kalin_yon(q, kal):
    """Et kalınlığı her zaman gövdenin İÇİNE: yüzün bir kenar noktasında normalin yönü gövde katısına göre sınanır."""
    G = govde_kati()
    oy = 0.0                                              # v10: yüzün İÇİNDEN 9 noktada oylama (v9'da kenar noktaları kapıda yanlış
    for u in (0.25, 0.5, 0.75):                           #      karar verip kapıyı dışa 3 mm kalınlaştırıyordu)
        for v in (0.25, 0.5, 0.75):
            try:
                p = q.position_at(u, v); n = q.normal_at(p)
                a_, b_ = G.is_inside(p + n * 1.5), G.is_inside(p - n * 1.5)
                if a_ != b_: oy += 1.0 if a_ else -1.0
            except Exception: continue
    if oy == 0:
        for e in q.edges()[:6]:
            p = e.position_at(0.5)
            try: n = q.normal_at(p)
            except Exception: continue
            a_, b_ = G.is_inside(p + n * 2.0), G.is_inside(p - n * 2.0)
            if a_ != b_: oy = 1.0 if a_ else -1.0; break
    yon = 1.0 if oy > 0 else -1.0
    s = bd.Solid.thicken(q, yon * kal)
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
AMBER, METAL, KAUCUK = "#d97706", "#6b7280", "#111111"

CAM = bd.Color(0.10, 0.15, 0.20, 0.55)        # füme cam (yarı saydam)

YUZEY_MODU = False          # STEP modeli (step_v9.py) işçide True yapar: ortam değişkeni sunucu işçisine geçmiyor
def nurbsla(p):
    """STEP uyumluluğu: thicken'ın ürettiği OFFSET_SURFACE yüzleri birçok CAD programında okunamıyor, parça sessizce kayboluyordu
    (v7'de ön kaput). Önce ShapeCustom.ConvertToBSpline (+ShapeFix), olmazsa BRepBuilderAPI_NurbsConvert denenir; geçerli ve hacmi
    %5'ten az değişen (3 mm kabukta <0,15 mm) sonuç kabul edilir, yoksa parça olduğu gibi kalır ve raporlanır."""
    from OCP.ShapeCustom import ShapeCustom
    from OCP.ShapeFix import ShapeFix_Shape
    from OCP.BRepBuilderAPI import BRepBuilderAPI_NurbsConvert
    if not any(f.geom_type == bd.GeomType.OFFSET for f in p.faces()): return p
    import os
    if os.environ.get("VACCINO_KABUK_YUZEY") or YUZEY_MODU:
        # STEP için hafif ve her programda açılan yol: ofset (iç) yüzler atılır, parça dış yüzey + kenar şeritleri olarak kalır
        # (B-spline dönüşümü bazı parçalarda 1,4 GB'lık STEP üretiyordu). 3 mm et kalınlığı Konya A-yüzey çalışmasında verilecek.
        fs = [f for f in p.faces() if f.geom_type != bd.GeomType.OFFSET]
        q = bd.Compound(fs) if len(fs) > 1 else fs[0]
        q.label, q.color = p.label, p.color; return q
    def dene(fn):
        try:
            q = bd.Shape.cast(fn())
            # ölçüt: alan %2 ve sınır kutusu 0,5 mm içinde (ince kabukta OCC hacim hesabı ofset yüzlerde güvenilmez: v8 arka panelde
            # alan %0,07 ve kutu bire bir aynıyken hacim %30 "değişmiş" görünüyordu)
            a, b = p.bounding_box(), q.bounding_box()
            kutu_ok = max(abs(a.min.X - b.min.X), abs(a.max.X - b.max.X), abs(a.min.Y - b.min.Y), abs(a.max.Y - b.max.Y),
                          abs(a.min.Z - b.min.Z), abs(a.max.Z - b.max.Z)) < 0.5
            if q.is_valid and not any(f.geom_type == bd.GeomType.OFFSET for f in q.faces()) and kutu_ok and abs(q.area - p.area) < 0.02 * p.area:
                return q
        except Exception: pass
        return None
    def c1():
        fx = ShapeFix_Shape(ShapeCustom.ConvertToBSpline_s(p.wrapped, False, False, True, False)); fx.Perform(); return fx.Shape()
    for fn in (c1, lambda: BRepBuilderAPI_NurbsConvert(p.wrapped, True).Shape()):
        q = dene(fn)
        if q is not None: q.label, q.color = p.label, p.color; return q
    print("B-spline dönüşümü başarısız, ofset yüzlü kaldı:", p.label)
    return p

def parcalar_ham():
    return [nurbsla(p) for p in _parcalar_ham()]

@memo
def _parcalar_ham():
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
            if ad.startswith("far_"):                                     # v9: ön sinyal, far yuvasının dış ucunda amber şerit (Madde 50b)
                sz_ = 1 if ad == "far_sol" else -1
                try:
                    sg = (s.moved(bd.Location((-3.0, 0, 0))) & prizma_on(sinyal_on_poly(sz_), -400, 400)) - s     # v10: insert'in önünde
                    if sg._wrapped and sg.volume > 50: sg.label, sg.color = f"sinyal_on_{ad[4:]}", AMBER; out.append(sg)
                    else: print("ön sinyal boş", ad)
                except Exception as e: print("ön sinyal atlandı", ad, e)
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
        kp0 = kapi_prizma(sz); kp = bd.offset(kp0, -DERZ / 2); kp_dis = bd.offset(kp0, DERZ / 2)   # v9: kapı derzi
        kcam = yan_cam_bolge(1250, 1880) & kp
        bolgeler += [(f"cam_kapi_{t}", kcam, CAM, 4.0), (f"kabuk_kapi_{t}", kp - kcam, KARBON, KAL), (f"_derz_kapi_{t}", kp_dis, None, 0),
                     (f"cam_arka_yan_{t}", yan_cam_bolge(1960, 2240, 18) & kutu(1900, 2260, 0, 1200, 300 if sz > 0 else -900, 900 if sz > 0 else -300), CAM, 4.0),
                     (f"kabuk_marspiyel_{t}", kutu(1000, 2250, -400, 150, 300 if sz > 0 else -900, 900 if sz > 0 else -300) - kp_dis, ALT, KAL)]
    kalan = f
    for ad, reg, renk, k in bolgeler:
        try:
            p = kalan & reg
            fs = p.faces() if hasattr(p, "faces") else [p]
            for i, q in enumerate([q for q in fs if q.area > 500] if renk is not None else []):   # renk None: derz bandı, parça üretmez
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
    # ---- arka (v8, Blender v8b onaylı): ducktail altında oval koyu MASKE + üst kenarında ışık bandı (köşelerden yana döner) + iki
    #      ucunda 4'er bıçaklı aslan pençesi + alt kenarında altın çizgi + VACCINO yazısı; maskenin altında dışarı taşan ayrı TAMPON
    #      (3 mm karbon kabuk, kuyruğa cıvatalı), tamponda gömme plaka ve acil durdurma butonu, altında içeri çekilmiş valans + 4 kanatçık.
    f = bd.Compound([yuzey(*BOLUM["arka_tampon"])[0], kuyruk_yama()])
    out.append(_parca(yuz_kes(f, [tk, yk]), "kabuk_arka_panel", KARBON))
    BY = 596.0
    def x_yuzey(y, z, F=None):
        xs = []
        for q in (F or f).faces():
            for h in q.find_intersection_points(bd.Axis((3400, y, z), (-1, 0, 0))):
                xs.append((h[0] if isinstance(h, tuple) else h).X)
        return max(xs) if xs else None
    def cikartma(bolge, ad, renk, kal, dx):
        """Kabuk yüzeyinin bölgeyle kesişen yamasını kal mm kalınlaştırıp dx mm dışarı (≈+X) taşır: yüzeye oturan ince panel."""
        yama = bd.Compound([q for q in (f & bolge).faces() if q.area > 150])
        fs = yama.faces()
        ss = [_kalin_yon(q, kal) for q in fs]
        s = (ss[0] if len(ss) == 1 else bd.Compound(ss)).moved(bd.Location((dx, 0, 0))); s.label, s.color = ad, renk; return s
    MASKE = [(float(522 * np.sign(np.cos(t)) * abs(np.cos(t)) ** 0.45), float(512 + 88 * np.sign(np.sin(t)) * abs(np.sin(t)) ** 0.3))
             for t in np.linspace(0, 2 * np.pi, 72)[:-1]]
    try: out.append(cikartma(prizma_on(MASKE, 2900, 3300), "arka_maske", IZG, 1.5, 1.5))
    except Exception as e: print("maske atlandı", e)
    try: out.append(cikartma(kutu(3000, 3300, BY - 5, BY + 6, -1200, 1200), "isik_bandi", STOP, 1.5, 3.0))
    except Exception as e: print("ışık bandı atlandı", e)
    for sz in (1, -1):
        for k in range(4):
            u0 = 470 - 30 * k; boy = 120 - 14 * k
            P = [(sz * u0, BY - 5), (sz * (u0 - 11), BY - 5), (sz * (u0 - 26), BY - 10 - boy), (sz * (u0 - 15), BY - 10 - boy)]
            if sz < 0: P = P[::-1]
            try: out.append(cikartma(prizma_on(P, 2900, 3300), f"sinyal_pence_{'sol' if sz > 0 else 'sag'}_{k + 1}", AMBER, 1.5, 3.0))   # v9: sıralı arka sinyal + dörtlü ikaz (Madde 50c, 50h)
            except Exception as e: print("pençe atlandı", e)
    try: out.append(cikartma(kutu(2900, 3300, 426, 431, -430, 430), "maske_altin_cizgi", ALTIN, 1.5, 3.0))
    except Exception as e: print("altın çizgi atlandı", e)
    try:                                                              # VACCINO: maske üstünde 1 mm kabartma, altın
        xt = x_yuzey(520, 0) + 3.0
        tx = bd.Text("V A C C I N O", font_size=30, align=(bd.Align.CENTER, bd.Align.CENTER))
        yazi = bd.extrude(tx, 1.0).rotate(bd.Axis.Z, 0)
        yazi = bd.Plane(origin=(xt, 520, 0), x_dir=(0, 0, -1), z_dir=(1, 0, 0)) * yazi
        yazi = bd.Compound(list(yazi.solids())) if hasattr(yazi, "solids") else yazi
        yazi.label, yazi.color = "arka_yazi_vaccino", ALTIN; out.append(yazi)
    except Exception as e: print("yazı atlandı", e)
    # ---- ayrı tampon: X–Y profili Z boyunca loft, gövdenin dışında kalan kısım 3 mm kabuk
    PROF = [(2990, 398), (3070, 396), (3106, 384), (3120, 345), (3122, 230), (3114, 130), (3092, 60), (3050, 28), (2990, 20)]
    ZS = [-530, -515, -490, -450, -360, -180, 0, 180, 360, 450, 490, 515, 530]
    def dxz(z):
        a = abs(z); return -12 * (a / 360) ** 2 if a <= 360 else (-28 if a <= 450 else (-55 if a <= 490 else (-95 if a <= 515 else -150)))
    kes = []
    for z in ZS:
        pts = [bd.Vector(x + dxz(z) * min(1.0, max(0.0, (x - 2990) / 80)), y - (20 if abs(z) > 500 and y > 300 else 0), z) for x, y in PROF]
        kes.append(bd.Wire.make_polygon(pts, close=True))
    G = govde_kati(); tampon = None
    try:
        L = bd.Solid.make_loft(kes, ruled=False)
        if L.volume < 0: L = bd.Solid(L.wrapped.Reversed())
        T = L - G
        T = max(T.solids(), key=lambda s: s.volume) if len(T.solids()) > 1 else T.solids()[0]
        try:                                                          # 3 mm kabuk: gövdeye değmeyen dış yüzler, tamponun içine doğru kalınlaştırılır
            ss = []
            for q in T.faces():
                if G.distance_to(q.center()) < 0.5 or q.area < 50: continue
                c = q.center(); n = q.normal_at(c)
                yon = -1.0 if T.is_inside(c - n * 1.5) else 1.0
                k = bd.Solid.thicken(q, yon * KAL)
                if k.volume < 0: k = bd.Solid(k.wrapped.Reversed())
                ss.append(k)
            Tk = bd.Compound(ss)
            if ss and all(k.is_valid for k in ss): T = Tk
            else: print("tampon kabuklama geçersiz, dolu kaldı")
        except Exception as e: print("tampon kabuklama atlandı", e)
        PN = kutu(3108, 3200, 175, 300, -270, 270)                   # plaka nişi (11 mm)
        try:
            T2 = T - PN
            if T2.is_valid and T2.volume > 0.5 * T.volume: T = T2
        except Exception as e: print("plaka nişi atlandı", e)
        T.label, T.color = "kabuk_arka_tampon", KARBON; tampon = T; out.append(T)
        xn = 3108.0
        nis = kutu(xn - 3, xn, 175, 300, -270, 270) & L; nis.label, nis.color = "plaka_nisi_tabani", IZG; out.append(nis)
        pl = kutu(xn, xn + 2.5, 187, 288, -255, 255); pl.label, pl.color = "plaka", "#4b4f56"; out.append(pl)
        xb = x_yuzey(352, -330, L) or x_yuzey(352, -330, T) or 3117.0      # v10: dış yüzey dolu loft'tan (T kabuğu boşluk bırakıyordu)                          # acil durdurma: tampon omzu, sağ (Robotaksi)
        tab = bd.Solid.make_cylinder(28.0, 6.0, bd.Plane(origin=(xb - 2.0, 352, -330), z_dir=(1, 0, 0))); tab.label, tab.color = "acil_durdurma_tabani", IZG
        bas = bd.Solid.make_cylinder(21.0, 14.0, bd.Plane(origin=(xb + 4.0, 352, -330), z_dir=(1, 0, 0))); bas.label, bas.color = "acil_durdurma_butonu", STOP
        try:
            t2 = tab - T
            if t2.is_valid and t2.volume > 0.3 * tab.volume: t2.label, t2.color = tab.label, tab.color; tab = t2
        except Exception: pass
        out += [tab, bas]
    except Exception as e: print("tampon atlandı", e)
    # ---- valans + difüzör: tampon altında, içeri çekilmiş (Blender v8b)
    try:
        v = kutu(3010, 3060, 8, 40, -440, 440) - kutu(3013, 3057, 0, 37, -437, 437)     # v9: 3 mm kabuk (alttan açık), dolu kutu değil
        try:
            v2 = v - govde_kati()                                                        # v10: gövde dışında kalsın (arka panelle çakışıyordu)
            ss = [k for k in v2.solids() if k.volume > 100]
            if ss: v = max(ss, key=lambda k: k.volume)
        except Exception as e: print("valans gövde kesimi", e)
        if tampon is not None:
            v2 = v - L
            if v2.is_valid and v2.volume > 0.2 * v.volume: v = v2
        v.label, v.color = "arka_valans", KARBON; out.append(v)
        for j, zf in enumerate((-315, -105, 105, 315)):
            k = kutu(3000, 3070, -20, 60, zf - 3, zf + 3)                         # v11 (12 Ara): x 3055→3070, sol iç kanatçık panele 3,2 mm yetişmiyordu; v10f: GERÇEK arka panel kabuğuna/valansa kadar uzanır;
            try:                                                                   #       ikisinden çıkarılır, alttaki (dış) parça tutulur
                pan = next((p for p in out if (p.label or "") == "kabuk_arka_panel"), None)
                k2 = k - v
                if pan is not None: k2 = k2 - pan
                ss = [x for x in k2.solids() if x.volume > 100]
                if ss: k = min(ss, key=lambda x: (round(x.bounding_box().min.Y), -x.volume))
            except Exception as e: print("difüzör kanatçığı oturtma", e)
            k.label, k.color = f"difuzor_kanatcigi_{j + 1}", ALT; out.append(k)
    except Exception as e: print("difüzör atlandı", e)
    out += v9_ekler(out)
    return out

# ---------------------------------------------------------------- v9 ekleri (DEVIR/12 T2–T5)
def _silindir(a, b, r):
    a, b = bd.Vector(*a), bd.Vector(*b)
    return bd.Solid.make_cylinder(r, (b - a).length, bd.Plane(origin=a, z_dir=b - a))
def y_ust(x, z, F=None):
    """Gövde dış yüzeyinin (x, z) üstündeki en yüksek noktası (düşey ışın)."""
    G = F or govde_kati(); ys = []
    for h in G.find_intersection_points(bd.Axis((x, 3000, z), (0, -1, 0))):
        ys.append((h[0] if isinstance(h, tuple) else h).Y)
    return max(ys) if ys else None
def z_yan(x, y, sz=1, F=None):
    G = F or govde_kati(); zs = []
    for h in G.find_intersection_points(bd.Axis((x, y, sz * 2000.0), (0, 0, -sz))):
        zs.append(abs((h[0] if isinstance(h, tuple) else h).Z))
    return max(zs) if zs else None

SILECEK_MIL = (1020.0, -150.0)        # cowl şeridinde (x, z); kol sola doğru cam tabanında park eder
def silecek():
    """Madde 46g/52b: tek kollu elektrikli silecek. Mil cowl'dan geçer; motor + braket cowl iç yüzüne yapıştırılır."""
    out = []; xm, zm = SILECEK_MIL; ym = y_ust(xm, zm)
    mil_alt = ym - 3 - 14.0                                                  # braketin üst yüzü (mil gövdesi braketin üstüne oturur)
    kol_n = [(xm, zm)] + [(1058.0, float(z)) for z in np.arange(-110.0, 411.0, 40.0)]       # v10: 40 mm aralık, camın bombesini izler
    pk = [(x, y_ust(x, z) + 12.0, z) for x, z in kol_n]; pk[0] = (xm, ym + 14.0, zm)
    kol = None
    for a, b in zip(pk[:-1], pk[1:]):
        c = _silindir(a, b, 4.5) + bd.Solid.make_sphere(4.5).moved(bd.Location(b))
        kol = c if kol is None else kol + c
    pb = [(x, y_ust(x, z) + 4.0, z) for x, z in kol_n[1:]]
    for a, b in zip(pb[:-1], pb[1:]): kol = kol + _silindir(a, b, 2.5) + bd.Solid.make_sphere(2.5).moved(bd.Location(b))
    for a, b in zip(pk[1:], pb): kol = kol + _silindir(a, b, 1.6)          # kol–süpürge bağlantı kıskaçları
    kol.label, kol.color = "silecek_kolu_ve_supurgesi", KAUCUK
    xmo = xm + 16.0                                                          # v10: motor kaputun (x<1000) dışında kalsın
    mot = _silindir((xmo, ym - 3 - 22 - 55, zm), (xmo, ym - 3 - 22, zm), 22.0); mot.label, mot.color = "silecek_motoru", "#374151"
    br = kutu(xm - 14, xmo + 22, ym - 3 - 22, ym - 3 - 14, zm - 40, zm + 40)
    try:
        ust = y_ust(xm - 14, zm - 40); br = kutu(xm - 14, xmo + 22, ym - 3 - 22, min(ym, ust) - 3.6, zm - 40, zm + 40)
    except Exception: pass
    br.label, br.color = "silecek_motor_braketi", METAL
    mil_alt = br.bounding_box().max.Y                                       # mil gövdesi braket üstünden başlar; somunla cowl'a sıkılır
    mil = _silindir((xm, mil_alt, zm), (xm, ym + 14, zm), 6.0); mil.label, mil.color = "silecek_mili", METAL
    try:
        k2 = kol - mil
        if k2._wrapped and k2.volume > 0.8 * kol.volume: k2.label, k2.color = kol.label, kol.color; kol = k2
    except Exception as e: print("silecek kol–mil", e)
    return [mil, kol, mot, br]

def kapi_kollari(parcalar=()):
    """Madde 30c: dıştan tek hareketle açılan gömme kol (cep + altın kol), içte çekme kolu. v10c: kapı parçasının KENDİ dış/iç
    yüzeyine göre yerleşir (govde_kati kapı yüzeyinden ~1,3 mm sapıyordu); cep ve iç kol kapıdan çıkarılarak yüzeye oturur."""
    out = []
    def kz(a, b, sz): return (a, b) if sz > 0 else (-b, -a)
    for sz, t in ((1, "sol"), (-1, "sag")):
        kapi = next((p for p in parcalar if (p.label or "") == f"kabuk_kapi_{t}"), None)
        def yuzler(x):
            hs = (kapi or govde_kati()).find_intersection_points(bd.Axis((x, 505.0, sz * 2000.0), (0, 0, -sz)))
            zz = sorted(abs((h[0] if isinstance(h, tuple) else h).Z) for h in hs)
            return (zz[-1], zz[-2] if len(zz) > 1 else zz[-1] - KAL)
        Y = [yuzler(x) for x in (1675.0, 1705.0, 1735.0, 1765.0, 1795.0)]
        do_max, do_min = max(y[0] for y in Y), min(y[0] for y in Y); di_min, di_max = min(y[1] for y in Y), max(y[1] for y in Y)
        parc = [(f"kapi_kolu_cebi_{t}", (1675, 1795, 492, 518), (do_min - 1.0, do_max + 1.2), IZG),
                (f"kapi_kolu_dis_{t}", (1690, 1780, 501, 509), (do_max + 1.2, do_max + 4.7), ALTIN),
                (f"kapi_kolu_ic_{t}", (1700, 1780, 495, 515), (di_min - 12.0, di_min + 0.5), METAL)]   # v10e: cebe uzanmasın
        for ad, (x0, x1, y0, y1), (za, zb_), renk in parc:
            q = kutu(x0, x1, y0, y1, *kz(za, zb_, sz))
            if kapi is not None and not ad.startswith("kapi_kolu_dis"):
                try:
                    r = q - kapi; ss = [k for k in r.solids() if k.volume > 50]
                    if ss: q = max(ss, key=lambda k: k.volume)
                except Exception as e: print("kapı kolu oturtma", ad, e)
            q.label, q.color = ad, renk; out.append(q)
    return out

def _sase_borulari(bb, r=16.0):
    """Şase boruları (out/v4_graph.json) Ø32 silindir olarak (1 mm boşluk); yalnız bb'ye yakın olanlar."""
    import json
    g = json.loads((Path(__file__).resolve().parent.parent / "out/v4_graph.json").read_text())
    X = np.array(g["nodes"], float); out = []
    for m in g["members"]:
        a, b = X[m[0]], X[m[1]]
        lo, hi = np.minimum(a, b) - r, np.maximum(a, b) + r
        if np.any(lo > [bb.max.X, bb.max.Y, bb.max.Z]) or np.any(hi < [bb.min.X, bb.min.Y, bb.min.Z]): continue
        if np.linalg.norm(b - a) < 1: continue
        out.append(_silindir(tuple(a), tuple(b), r) + bd.Solid.make_sphere(r).moved(bd.Location(tuple(a))) + bd.Solid.make_sphere(r).moved(bd.Location(tuple(b))))
    return out

LINER_R = YUVA_R + 12.0      # v10: iç çamurluk yarıçapı 324 (Madde 48b: tam dönüş + 25 mm yaylanmada lastiğe ≥10 mm; v9'da 3,9 mm)
def ic_camurluklar():
    """4 iç çamurluk (liner): r 324–326,5 silindir kabuğu, kabuğun iç gövdesi içinde kalan kısım (kenarları kabuk iç yüzüne yapışır)."""
    out = []
    for x, ad in ((AKSLAR[0], "on"), (AKSLAR[1], "arka")):
        for sz, t in ((1, "sol"), (-1, "sag")):
            pl = bd.Plane(origin=(x, 115.0, sz * 430.0), z_dir=(0, 0, sz))
            h = bd.Solid.make_cylinder(LINER_R + 2.5, 400, pl) - bd.Solid.make_cylinder(LINER_R, 400, pl)
            sonuc = None
            for Gi in (govde_kati(KAL + 3.0), govde_kati(KAL + 3.5), govde_kati(KAL + 4.0)):   # v10b: kabuk iç yüzünden 3 mm içeride biter (yapıştırma
                                                                                          # macunu boşluğu; govde_kati(KAL) iç yüzü tam izlemiyor, kaputla çakışıyordu)
                try:
                    q = (h & Gi) & kutu(-500, 3500, -40, 2000, -900, 900)
                    ss = [k for k in q.solids() if k.volume > 1000] if q is not None and q._wrapped else []
                    if ss: sonuc = max(ss, key=lambda k: k.volume); break
                except Exception as e: print("iç çamurluk denemesi", ad, t, e)
            if sonuc is None: print("iç çamurluk atlandı", ad, t); continue
            if ad == "arka":                                                          # v10e: ön kenar x≥2170 (x=2150 bölme çerçevesi D15 borusu)
                try:
                    r = sonuc & kutu(2170, 3500, -400, 2000, -900, 900); ss = [k for k in r.solids() if k.volume > 1000]
                    if ss: sonuc = max(ss, key=lambda k: k.volume)
                except Exception as e: print("iç çamurluk ön kenar", e)
            for c in _sase_borulari(sonuc.bounding_box()):                          # v10c: şase borularına çentik (montajda boolean hatalıydı)
                try:
                    r = sonuc - c; ss = [k for k in r.solids() if k.volume > 1000]
                    if ss:
                        r = max(ss, key=lambda k: k.volume)
                        if r.volume <= sonuc.volume + 1.0: sonuc = r
                except Exception as e: print("iç çamurluk boru çentiği", ad, t, e)
            sonuc.label, sonuc.color = f"ic_camurluk_{ad}_{t}", ALT; out.append(sonuc)
    return out

def _kanat(ad, xs, ys, z_dis=597.0, sz=1):
    """İnce dikey kanat: alttan (ys[0]) tam genişlik, üstte gövdeye inerek biter; gövde katısından çıkarılır → dış yüzeye oturur."""
    x0, x1, x2, x3 = xs; tel = []
    for y in ys:
        zin = (z_yan(0.5 * (x0 + x3), y, sz) or 560.0) - 6.0
        u = (y - ys[0]) / (ys[-1] - ys[0])
        k = 1.0 if u < 0.8 else max(0.15, np.cos(0.5 * np.pi * (u - 0.8) / 0.2) ** 0.6)     # v10b: tam genişlik y≈360'a kadar
        zo = zin + (z_dis - zin) * k
        tel.append(bd.Wire.make_polygon([bd.Vector(x, y, sz * z) for x, z in ((x0, zin), (x1, zo), (x2, zo), (x3, zin))], close=True))
    K = bd.Solid.make_loft(tel, ruled=False)
    if K.volume < 0: K = bd.Solid(K.wrapped.Reversed())
    K2 = K - govde_kati()
    ss = [k for k in K2.solids() if k.volume > 100]
    if not ss: raise ValueError("kanat boş")
    K2 = max(ss, key=lambda k: k.volume); K2.label, K2.color = ad, KARBON; return K2

def kanatciklar():
    """Madde 46b: önden/arkadan bakınca lastik omzu (z≈±587) dingil ortasından (y115) yukarı örtülü. Arka: davlumbaz arkası
    (Blender v9b, kaptan onaylı); ön (v10): davlumbaz önü, dönen tekerin süpürme alanının önünde (≥30 mm). Gövde dışında ±597'ye."""
    out = []
    for sz, t in ((1, "sol"), (-1, "sag")):
        for ad, xs in ((f"teker_arkasi_kanatcik_{t}", (2778, 2794, 2826, 2840)), (f"teker_onu_kanatcik_{t}", (94, 104, 118, 126))):
            try: out.append(_kanat(ad, xs, np.linspace(98, 420, 13), sz=sz))        # v10b: lastik tepesine (y 394) kadar örtsün
            except Exception as e: print("kanatçık atlandı", ad, e)
    return out

def v9_ekler(parcalar):
    ek = []
    for fn in (silecek, lambda: kapi_kollari(parcalar), ic_camurluklar, kanatciklar):
        try: ek += fn()
        except Exception as e: print("v9 eki atlandı", fn.__name__, e)
    mil = next((q for q in ek if q.label == "silecek_mili"), None)
    if mil is not None:                                                # cowl'da mil deliği (Ø16)
        xm, zm = SILECEK_MIL; dl = _silindir((xm, 0, zm), (xm, 1500, zm), 8.0)
        for i, p in enumerate(parcalar):
            if p.label == "kabuk_kabin_ust":
                try:
                    q = p - dl
                    if q._wrapped and abs(q.volume - p.volume) < 0.05 * p.volume: q.label, q.color = p.label, p.color; parcalar[i] = q
                    else: print("silecek deliği geçersiz")
                except Exception as e: print("silecek deliği atlandı", e)
    return ek

@model
def gt_kabuk():
    return bd.Compound(children=parcalar_ham(), label="gt_kabuk")

if __name__ == "__main__":
    print("gt_kabuk", gt_kabuk().id)
