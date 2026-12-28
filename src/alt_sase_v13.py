"""V13 alt şase, Rev D (kaptan kararı 28 Ara: Rev D üretilir; ek D2: kremayer levhası, motor kızağı, toe tabanı, kemer kulakları çıktı): kesime hazır TEK EKSENLİ profiller + lazer kesim plakalar.
Kaynak düzen: kaptan + arkadaşın 26.12.26 f3d'si (DEVIR/21 §1, §5). Kural: dış çerçeve + kabin X'i + pivot enineleri 30x50x2, kalan 30x30x2.
Her profil = eksen + kesim düzlemleri; kesimler profilin tek kenarına paralel (gönye testereyle kesilir). Parçalar iç içe girmez.
Koordinat: x geri, y yukarı, z sol, mm. Çalıştır: cad run src/alt_sase_v13.py  → out/v13/alt_sase_v13_RevD{EK}.step"""
import json, os
from collections import OrderedDict
import numpy as np
import build123d as bd

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HP = json.load(open(f"{KOK}/out/susp_kinematik.json"))
ON, AR = HP["on"]["hardpoint"], HP["arka"]["hardpoint"]
ET = 2.0                                    # profil et kalınlığı (kaptanın çizimi)
G, T, R, DEL = 44.0, 6.0, 16.0, 10.2        # çatal aralığı, plaka, kulak ucu yarıçapı, M10 delik çapı
KOSE_R = 12.0; T_ASKI = 10.0; TASMA = 3.0 # kanat dış ucu z 268 (salıncak yuvasına ≥2 mm; yan şerit z 271)
ZK = 265.0 + TASMA
#                              # amortisör askı kulağı kalınlığı
KZ = float(os.environ.get("VACCINO_KABIN_Z", "490"))   # kabin yan rayı ekseni. 27 Ara Rev C: 490 (dış 1010, V12 kabuğu aynen). 600 = eski A (dış 1230)
EK = "" if KZ == 490 else f"_z{KZ:.0f}"
XK = 264.6 - 6.0 - 15.0                     # kremayer eninesi: levha arka yüzü x 264,6 = kremayer ekseni 290 − 25,4 [Ürün: Kaz ETG-0215]
KIRIS_Y = 236.0                             # arka yan kiriş merkezi (211–261)
X, Y, Z = np.eye(3)
def gecis_z(x): return 250.0 + (x - 770.0) * (KZ - 250.0) / 380.0        # ön geçiş rayının ekseni

# ---------------------------------------------------------------- profiller
def kirp(poly, p, n):
    """Çokgeni n·(q−p) ≤ 0 yarı düzlemine kırp."""
    out = []; N = len(poly)
    for i in range(N):
        a, b = poly[i], poly[(i + 1) % N]; da, db = np.dot(a - p, n), np.dot(b - p, n)
        if da <= 1e-9: out.append(a)
        if (da < -1e-9 and db > 1e-9) or (da > 1e-9 and db < -1e-9): out.append(a + (b - a) * da / (da - db))
    tem = []
    for q in out:
        if not tem or np.linalg.norm(q - tem[-1]) > 1e-6: tem.append(q)
    if len(tem) > 1 and np.linalg.norm(tem[0] - tem[-1]) < 1e-6: tem.pop()
    return tem

class Profil:
    """O: eksen noktası, u: eksen yönü, v: kesimlerin yattığı düzlemde enine yön; a = v boyutu, b = diğer boyut; kes = [(nokta, dış normal)]."""
    def __init__(s, ad, bolge, O, u, v, a, b, kes):
        s.ad, s.bolge, s.a, s.b = ad, bolge, float(a), float(b)
        s.O = np.array(O, float); s.u = np.array(u, float) / np.linalg.norm(u)
        v = np.array(v, float); v = v - np.dot(v, s.u) * s.u; s.v = v / np.linalg.norm(v); s.w = np.cross(s.u, s.v)
        s.kes = []
        for p, n in kes:
            p, n = np.array(p, float), np.array(n, float) / np.linalg.norm(n)
            assert abs(np.dot(n, s.w)) < 1e-9, ad
            s.kes.append((np.array([np.dot(p - s.O, s.u), np.dot(p - s.O, s.v)]), np.array([np.dot(n, s.u), np.dot(n, s.v)])))
        s.dis, s.ic = s._poly(s.a / 2), s._poly(s.a / 2 - ET)
        s.x0, s.x1 = min(q[0] for q in s.dis), max(q[0] for q in s.dis); s.boy = s.x1 - s.x0
        assert s.boy < 5000, ad
    def _poly(s, h):
        P = [np.array(q, float) for q in ((-9000, -h), (9000, -h), (9000, h), (-9000, h))]
        for p, n in s.kes: P = kirp(P, p, n)
        return P
    def _kati(s, yerel):
        def ex(P, b):
            sk = bd.make_face(bd.Polyline(*[(q[0], q[1]) for q in P], close=True)); return bd.extrude(sk, amount=b / 2, both=True)
        k = ex(s.dis, s.b) - ex(s.ic, s.b - 2 * ET)
        k = k.solids()[0]
        if yerel: return k.moved(bd.Location((-s.x0, 0, 0)))
        return bd.Plane(origin=tuple(s.O), x_dir=tuple(s.u), z_dir=tuple(s.w)).location * k
    def kati(s): return s._kati(False)
    def yerel(s): return s._kati(True)
    def uclar(s):
        """Her uçtaki kesimler: [(gönye açısı°, 0 = dik kesim; v yönüne göre işaretli)]"""
        c = (s.x0 + s.x1) / 2; out = ([], [])
        N = len(s.dis)
        for i in range(N):
            a, b = s.dis[i], s.dis[(i + 1) % N]; d = b - a
            if abs(d[1]) < 1e-6: continue
            m = (a + b) / 2; t = np.degrees(np.arctan2(d[0], d[1])); t = (t + 90) % 180 - 90
            out[0 if m[0] < c else 1].append((round(float(t), 2), round(float(abs(d[1])), 1), float(m[1])))
        return tuple([(t, w) for t, w, _ in sorted(u, key=lambda q: -q[2])] for u in out)      # üstten alta
    def boylar(s):
        """Dış yüz boyları: v = +a/2 ve v = −a/2 kenarlarının uzunluğu (kısa/uzun kenar)."""
        r = []
        for h in (s.a / 2, -s.a / 2):
            xs = [q[0] for q in s.dis if abs(q[1] - h) < 1e-6]; r.append(max(xs) - min(xs) if len(xs) > 1 else 0.0)
        return r
    def imza(s):
        c = (s.x0 + s.x1) / 2; S = []
        for fx in (1, -1):
            for fy in (1, -1): S.append(tuple(sorted((round(fx * (q[0] - c) + 0.0, 1) + 0.0, round(fy * q[1], 1) + 0.0) for q in s.dis)))
        return (min(s.a, s.b), max(s.a, s.b), s.a if len({abs(t) for e in s.uclar() for t, _ in e} - {0.0}) else 0.0, min(S))
    def kutle(s): return s.kati().volume * 2.7e-6

def ara(p, q): return (np.array(p, float) + np.array(q, float)) / 2

def profiller():
    P = []
    # --- dış çerçeve: 12 parça, köşeler gönye (açıortay)
    K = [(0, -250), (0, 250), (770, 250), (1150, KZ), (2150, KZ), (2150, 250), (2800, 250), (2800, -250), (2150, -250), (2150, -KZ), (1150, -KZ), (770, -250)]
    K = [np.array([x, 0.0, z]) for x, z in K]; n = len(K)
    AD = ["on", "on_yan_sol", "on_gecis_sol", "kabin_yan_sol", "arka_basamak_sol", "arka_yan_sol", "arka", "arka_yan_sag", "arka_basamak_sag", "kabin_yan_sag", "on_gecis_sag", "on_yan_sag"]
    def biri(a, b): return (b - a) / np.linalg.norm(b - a)
    for i in range(n):
        a0, a, b, b1 = K[i - 1], K[i], K[(i + 1) % n], K[(i + 2) % n]; u = biri(a, b)
        P.append(Profil("cerceve_" + AD[i], "taban", a, u, np.cross(Y, u), 30, 50, [(a, -(biri(a0, a) + u)), (b, u + biri(b, b1))]))
    # --- enineler (rayların iç yüzleri arasında, z ±235, dik kesim)
    def enine(ad, x, yc, b, bolge="taban", zu=235):
        P.append(Profil(ad, bolge, (x, yc, 0), Z, X, 30, b, [((x, yc, zu), Z), ((x, yc, -zu), -Z)]))
    enine("enine_x175", 175, 10, 30); enine("enine_x244_kremayer", XK, 10, 30)         # üst yüz y 25 (çerçeveyle aynı hiza)
    for x in (395, 525, 2385, 2565): enine(f"enine_x{x}_pivot", x, 0, 50)
    # --- kabin
    eg = KZ / 500; k = np.sqrt(1 + eg ** 2); u1 = np.array([1, 0, eg]) / k; u2 = np.array([1, 0, -eg]) / k     # X çaprazları
    n1 = np.array([eg, 0, -1]) / k; n2 = np.array([eg, 0, 1]) / k                                 # yan yüz normalleri
    M0 = np.array([1650.0, 0, 0])
    gu = biri(K[2], K[3]); gn = np.cross(gu, Y); gn = gn if np.dot(gn, X) > 0 else -gn               # sol ön geçişin iç yüz normali (kabine bakan)
    def gecis_ic(sg): m = np.array([1, 1, sg]); return ((K[2] + gn * 15) * m, -gn * m)                # (nokta, dış normal)
    gs, gsa = gecis_ic(1), gecis_ic(-1)
    P.append(Profil("enine_x1150", "taban", (1150, 0, 0), Z, X, 30, 50, [((1150, 0, (KZ - 15)), Z), gs, ((1150, 0, -(KZ - 15)), -Z), gsa]))
    ic = [((1165, 0, 0), -X), ((2135, 0, 0), X), ((0, 0, (KZ - 15)), Z), ((0, 0, -(KZ - 15)), -Z)]
    P.append(Profil("kabin_X_tam", "taban", M0, u1, np.cross(Y, u1), 30, 50, ic))
    P.append(Profil("kabin_X_yarim_on", "taban", M0, u2, np.cross(Y, u2), 30, 50, ic + [(M0 - n1 * 15, n1)]))
    P.append(Profil("kabin_X_yarim_arka", "taban", M0, u2, np.cross(Y, u2), 30, 50, ic + [(M0 + n1 * 15, -n1)]))
    def taraf(ref):                                              # iki çaprazın ref noktasına bakan yan yüzleri
        r = []
        for nn_ in (n1, n2):
            t = np.sign(np.dot(nn_, np.array(ref, float) - M0)); r.append((M0 + t * nn_ * 15, -t * nn_))
        return r
    def capraz_arasi(x, ad):                                     # çaprazların böldüğü enine: orta + 2 dış parça
        O = (x, 0, 0)
        P.append(Profil(f"{ad}_orta", "taban", O, Z, X, 30, 30, taraf((x, 0, 0))))
        P.append(Profil(f"{ad}_dis_sol", "taban", O, Z, X, 30, 30, [((x, 0, (KZ - 15)), Z)] + taraf((x, 0, (KZ - 40)))))
        P.append(Profil(f"{ad}_dis_sag", "taban", O, Z, X, 30, 30, [((x, 0, -(KZ - 15)), -Z)] + taraf((x, 0, -(KZ - 40)))))
    capraz_arasi(1450, "enine_x1450"); capraz_arasi(1850, "enine_x1850")
    # --- arka X (kabin çaprazı/x1850 düğümü → x 2385 enine/ray köşesi): bir tam, iki yarım
    z0 = -((1865 - 1650) * eg - 15 * k)                                                            # x 1865'te çaprazın iç yüzü (sağ, z<0)
    A, B = np.array([1865, 0, z0]), np.array([2370, 0, 235.0]); u = biri(A, B); mz = np.array([1, 1, -1]); ua = u * mz
    C = np.array([A[0] + (0 - A[2]) / u[2] * u[0], 0, 0]); nn = np.cross(Y, u); nn = nn if nn[0] > 0 else -nn
    son = [((2370, 0, 0), X), ((1865, 0, 0), -X)]; ucL, ucR = [((0, 0, 235), Z)], [((0, 0, -235), -Z)]   # ray iç yüzü yalnız arka uçta
    icR = icL = taraf((1900, 0, 0))
    P.append(Profil("arka_X_tam", "taban", A, u, np.cross(Y, u), 30, 30, son + ucL + icR))
    P.append(Profil("arka_X_yarim_on", "taban", A * mz, ua, np.cross(Y, ua), 30, 30, son + icL + [(C - nn * 15, nn)]))
    P.append(Profil("arka_X_yarim_arka", "taban", A * mz, ua, np.cross(Y, ua), 30, 30, son + ucR + [(C + nn * 15, -nn)]))
    # --- ön V (x1150 eninenin ortası → ön geçişler)
    for sg, ys, gp in ((1, "sol", gs), (-1, "sag", gsa)):
        d = -gp[1] * -1.0                                                                           # geçişe dik yön (dik kesim)
        P.append(Profil(f"on_V_{ys}", "taban", (1135, 0, 0), d, np.cross(Y, d), 30, 30, [((1135, 0, 0), X), ((1135, 0, 0), -sg * Z), gp]))
    # --- ön kule
    for sg, ys in ((1, "sol"), (-1, "sag")):
        z = sg * 250.0; q = lambda x, y: np.array([x, y, z], float)
        k, m, e, dt = q(10, 240), q(580, 240), q(760, 25), q(760, 365); f = q(745, 331)      # köşe / kırılma / dikme; ray + ön dikme + eğim 30x50, köşeler gönye (açık uç, kapak yok)
        def pr(ad, s, f, ks, h=30): u = biri(s, f); P.append(Profil(f"{ad}_{ys}", "on_kule", s, u, np.cross(Z, u), h, 30, ks))
        acr = lambda p, m, r: biri(p, m) + biri(m, r)
        o = q(10, 25)
        pr("on_dikme_x10", o, k, [(o, -Y), (k, acr(o, k, m))], 50)
        pr("on_ust_ray", k, m, [(k, -acr(o, k, m)), (m, acr(k, m, f))], 50)
        pr("on_egim", m, f, [(m, -acr(k, m, f)), (q(745, 0), X)], 50)
        pr("on_dikme_x760", e, dt, [(e, -Y), (dt, Y)])                # üstü kapaklı: üst şase borusu buna basar
        for x in (395, 550): pr(f"on_dikme_x{x}", q(x, 25), q(x, 215), [(q(x, 25), -Y), (q(x, 215), Y)])
        pr("on_yan_capraz", q(150, 25), q(380, 215), [(q(150, 25), -Y), (q(380, 215), X), (q(380, 215), Y)])
    enine("on_ust_enine_x0", 0, 250, 30, "on_kule"); enine("on_ust_enine_x483_amortisor", 483, 250, 30, "on_kule", 229)   # x 483: ön amortisör üst gözü hizası
    # --- arka kule
    for sg, ys in ((1, "sol"), (-1, "sag")):
        z = sg * 250.0; q = lambda x, y: np.array([x, y, z], float)
        a, b, c, d = q(2150, 25), q(2150, 300), q(2800, 300), q(2800, 25)
        def pr(ad, s, f, ks, h=30): u = biri(s, f); P.append(Profil(f"{ad}_{ys}", "arka_kule", s, u, np.cross(Z, u), h, 30, ks))
        acr = lambda p, m, r: biri(p, m) + biri(m, r)
        pr("arka_dikme_x2150", a, b, [(a, -Y), (b, acr(a, b, c))])
        pr("arka_ust_ray", b, c, [(b, -acr(a, b, c)), (c, acr(b, c, d))])
        pr("arka_dikme_x2800", d, c, [(d, -Y), (c, -acr(b, c, d))])
        ya, yu = KIRIS_Y - 25, KIRIS_Y + 25
        pr("arka_yan_kiris", q(2165, KIRIS_Y), q(2785, KIRIS_Y), [(q(2165, 0), -X), (q(2785, 0), X)], 50)
        for x in (2280, 2410, 2615): pr(f"arka_dikme_x{x}", q(x, 25), q(x, ya), [(q(x, 25), -Y), (q(x, ya), Y)])
    for x in (2385, 2565): enine(f"arka_ust_enine_x{x}", x, 246, 30, "arka_kule", 229 if x == 2385 else 235)          # motor asma kulakları (P2, P3) V12 yerinde
    # --- motor kızağı: iki enineyi birbirine bağlayan, altlarına yatan iki profil; P1 asma plakası iç yüzüne (|z| 67) cıvatalanır
    for sg, ys in ((1, "sol"), (-1, "sag")):
        P.append(Profil(f"motor_kizagi_{ys}", "motor", (2475, 216, sg * 82.0), X, Y, 30, 30, [((2366, 216, sg * 82), -X), ((2584, 216, sg * 82), X)]))
    return P

# ---------------------------------------------------------------- plakalar (lazer/su jeti)
class Plaka:
    """yuz: yerel (x, y) düzleminde build123d yüzü; duzlem: yerleşim; t: kalınlık (duzlem.z yönünde)."""
    def __init__(s, ad, grup, yuz, t, duzlem): s.ad, s.grup, s.yuz, s.t, s.duzlem = ad, grup, tekyuz(yuz), t, duzlem
    def yerel(s): return bd.extrude(s.yuz, amount=s.t).solids()[0]
    def kati(s): return s.duzlem.location * s.yerel()

def dik(x0, x1, y0, y1): return bd.make_face(bd.Polyline((x0, y0), (x1, y0), (x1, y1), (x0, y1), close=True))
def tekyuz(s): f = s.faces(); assert len(f) == 1, len(f); return f[0]

def yatay(sg, y):      # yerel x = araç x, yerel y = dışa (sg*z); kalınlık +y (araç) yönünde → t yönü sg'ye göre
    return bd.Plane(origin=(0, y, 0), x_dir=(1, 0, 0), z_dir=(0, -sg, 0))
def kulak_duz(sg, x):  # yerel x = dışa (sg*z), yerel y = araç y; kalınlık x yönünde
    return bd.Plane(origin=(x, 0, 0), x_dir=(0, 0, sg), z_dir=(-sg, 0, 0))

YUVA = 0.15                                 # kulak yuvası boşluğu (her yanda): 6 mm kulak → 6,3 mm yuva
def dikmede(a, b, dikme): return dikme is not None and a < dikme + 15 and b > dikme - 15     # kulak dikmenin önünde mi: orada yuva açılmaz, kanat ucu bütün kalır
def yatay_plaka(ad, grup, sg, x0, x1, z0, z1, y_alt, t, dikme=None, z_dikme=265.0, yuva=()):
    """yuva: kulak aralıkları [(xa, xb)] — kanat ucunda z 265'e kadar 3 mm derin açık yuva; kulak buraya oturur, çatal aralığı ölçmeden tutar."""
    f = dik(x0, x1, z0, z1)
    for a, b in yuva:
        if a > x0 and b < x1 and not dikmede(a, b, dikme): f = f - dik(a - YUVA, b + YUVA, 265.0, z1 + 1)
    if dikme is not None: f = f - dik(dikme - 15, dikme + 15, z0 - 1, z_dikme)
    y_o = y_alt + t if sg > 0 else y_alt                       # z_dir = −sg·Y: sol tarafta kalınlık aşağı doğru
    return Plaka(ad, grup, tekyuz(f), t, yatay(sg, y_o))

def dis_kulak(ad, grup, sg, x_ic, yon, t, yb, yt, piv, r=R, cent=(False, False)):
    """Pivot kulağı: düz kökü ray yüzüne (z 265) dayanır, üst/alt ucu kanatlardaki 6,3 mm yuvaya girer; uç piv (y, |z|)."""
    py, pz = piv; zo = 265.0
    dis = bd.Sketch() + bd.make_hull((bd.Polyline((zo, yb - T), (zo + 0.5, yb - T), (zo + 0.5, yt + T), (zo, yt + T), close=True).edges()) + (bd.Sketch() + bd.Circle(r).moved(bd.Location((pz, py)))).edges())
    f = dis - dik(0, zo, -500, 900)
    if cent[0]: f = f - dik(0, ZK, yb - T - 1, yb)            # cent (alt, üst): bütün kalan kanat ucu için 3 mm köşe boşluğu
    if cent[1]: f = f - dik(0, ZK, yt, yt + T + 1)
    f = f - bd.Circle(DEL / 2).moved(bd.Location((pz, py)))
    xm = x_ic if yon * sg < 0 else x_ic + yon * t               # z_dir = −sg·X
    return Plaka(ad, grup, tekyuz(f), t, kulak_duz(sg, xm))

def kelepce(ad, sg, x, piv, yc, h, dikme=None, dikme_ust=True, xa=None, xb=None, ortak_alt=False, alt_xa=None, ortak_dikme=None):
    """U kelepçe: üst + alt kanat, 2 yan şerit, 2 kulak. dikme: kanatta dikme yuvası (dikme_ust: üst kanatta)."""
    xa = x - G / 2 - T - 15 if xa is None else xa; xb = x + G / 2 + T + 15 if xb is None else xb
    yb, yt = yc - h / 2, yc + h / 2; L = []; yv = [(x - G / 2 - T, x - G / 2), (x + G / 2, x + G / 2 + T)]
    L.append(yatay_plaka(f"{ad}_ust_kanat", ad, sg, xa, xb, 235, ZK, yt, T, dikme if dikme_ust else None, yuva=yv))
    if not ortak_alt: L.append(yatay_plaka(f"{ad}_alt_kanat", ad, sg, xa if alt_xa is None else alt_xa, xb, 235, ZK, yb - T, T, None if dikme_ust or alt_xa is not None else dikme, yuva=yv))
    for s in (-1, 1):
        L.append(dis_kulak(f"{ad}_kulak_{'on' if s < 0 else 'arka'}", ad, sg, x + s * G / 2, s, T, yb, yt, (piv[1], piv[2]), cent=(dikmede(*yv[s > 0], ortak_dikme if ortak_alt else (None if dikme_ust else dikme)), dikmede(*yv[s > 0], dikme if dikme_ust else None))))
        a, b = sorted((x + s * (G / 2 + T), x + s * (G / 2 + T + 15)))
        f = dik(a, b, yb, yt); zf = sg * 265.0
        L.append(Plaka(f"{ad}_serit_{'on' if s < 0 else 'arka'}", ad, f, T, bd.Plane(origin=(0, 0, zf), x_dir=(1, 0, 0), z_dir=(0, 0, 1)) if sg > 0 else bd.Plane(origin=(0, 0, zf - T), x_dir=(1, 0, 0), z_dir=(0, 0, 1))))
    return L

def aski(ad, sg, sh, sl, yb, yt, xa, xb, dikme, xp):
    """Amortisör üst askısı + UR/UF kelepçesiyle ortak alt plaka (x xa–xb) + iç yan plaka + 2 kulak (çatal 42)."""
    L = [yatay_plaka(f"{ad}_ortak_alt", ad, sg, xa, xb, 229, ZK, yb - T, T, dikme, yuva=[(xp - G / 2 - T, xp - G / 2), (xp + G / 2, xp + G / 2 + T)])]
    oa = L[0]                                                # ortak alt plaka: iç plakanın R12 köşelerine yer (z 229–235)
    for a, b in (((2294, 2306.5), (2388.5, 2402)) if sh[0] > 1500 else ((525.5, 540),)): oa.yuz = tekyuz(bd.Sketch() + (oa.yuz - dik(a, b, 228, 235)))
    # iç yan plaka tek parça, sürekli: üst enine (x 483 / x 2385) buna basar, rayın 2 mm duvarına değil (gerçek kuvvetli katı FEA, 27 Ara gece);
    # ayakları dikmelere iner, iç köşeler R12. Arkada ayrıca kirişin dış yüzünde plaka.
    if sh[0] > 1500: pol, kos = [(2266, 150), (2294, 150), (2294, yb), (2401, yb), (2401, 150), (2424, 150), (2424, yt), (2266, yt)], [(2294, yb), (2401, yb)]
    else: pol, kos = [(425, yb), (538, yb), (538, 150), (562, 150), (562, yt), (425, yt)], [(538, yb)]
    f = bd.make_face(bd.Polyline(*pol, close=True)); f = bd.fillet([v for v in f.vertices() if any(abs(v.X - a) + abs(v.Y - b) < .01 for a, b in kos)], KOSE_R)
    PL = [("ic", f, 229.0)] + ([("dis", dik(2296, 2342, yb, yt), 265.0), ("dis_dikme", dik(2399, 2421, 150, yb - T), 265.0)] if sh[0] > 1500 else [])
    for nm, f, z0 in PL: L.append(Plaka(f"{ad}_yan_{nm}", ad, f, T, bd.Plane(origin=(0, 0, z0 if sg > 0 else -z0 - T), x_dir=(1, 0, 0), z_dir=(0, 0, 1))))
    # kulaklar göz cıvatasına dik; cıvata ekseni e amortisör eksenine dik (V12 B2 kararı; arkada x'e göre 17°)
    yk = yb - T; r = 14.0; m = np.array([1, 1, sg]); c = np.array(sh) * m; d = np.array(sh, float) - np.array(sl, float); d /= np.linalg.norm(d)
    e = X - (X @ d) * d; e = e / np.linalg.norm(e) * m; t2 = Y - (Y @ e) * e; t2 /= np.linalg.norm(t2)
    for s in (-1, 1):
        n = s * e; O = c + n * 21.0; xl = np.cross(t2, n)                     # yerel x × yerel y(t2) = n; kalınlık n yönünde
        v = (yk - O[1] - max(0.0, n[1] * T_ASKI)) / t2[1]                       # üst kenar: kalınlığın en yüksek noktası plakaya değer
        zc = (sg * (229 + ZK) / 2 - O[2] - v * t2[2] - n[2] * T_ASKI / 2) / xl[2]          # kökü plakanın ortasına getirir
        f = bd.Sketch() + bd.make_hull(bd.Polyline((zc - 18, v), (zc + 18, v), (zc + 18, v - .5), (zc - 18, v - .5), close=True).edges() + (bd.Sketch() + bd.Circle(r)).edges())
        f = f - bd.Circle(DEL / 2)
        L.append(Plaka(f"{ad}_kulak_{'on' if s < 0 else 'arka'}", ad, tekyuz(f), T_ASKI, bd.Plane(origin=tuple(O), x_dir=tuple(xl), z_dir=tuple(n))))
    return L

def plakalar():
    L = []
    for sg, ys in ((1, "sol"), (-1, "sag")):
        L += kelepce(f"on_LF_{ys}", sg, 395, ON["LF"], 0, 50, 395)
        L += kelepce(f"on_LR_{ys}", sg, 525, ON["LR"], 0, 50, 550, xb=580)
        L += kelepce(f"arka_LF_{ys}", sg, 2385, AR["LF"], 0, 50, 2410, xb=2440)
        L += kelepce(f"arka_LR_{ys}", sg, 2565, AR["LR"], 0, 50, 2615, xb=2600)
        L += kelepce(f"on_UF_{ys}", sg, 395, ON["UF"], 240, 50, None, dikme_ust=False, alt_xa=410)   # öne doğru yan çapraz var
        L += kelepce(f"on_UR_{ys}", sg, 525, ON["UR"], 240, 50, ortak_alt=True, ortak_dikme=550)
        L += kelepce(f"arka_UF_{ys}", sg, 2385, AR["UF"], KIRIS_Y, 50, ortak_alt=True, ortak_dikme=2410)
        L += kelepce(f"arka_UR_{ys}", sg, 2565, AR["UR"], KIRIS_Y, 50, xb=2600)
        L += aski(f"on_amortisor_{ys}", sg, ON["SH_U"], ON["SH_L"], 215, 265, 445, 580, 550, 525)
        L += aski(f"arka_amortisor_{ys}", sg, AR["SH_U"], AR["SH_L"], KIRIS_Y - 25, KIRIS_Y + 25, 2295, 2440, 2410, 2385)
        L.append(Plaka(f"on_dikme_x760_kapak_{ys}", f"on_kapak_{ys}", dik(745, 775, 235, 265), 3.0, yatay(sg, 368 if sg > 0 else 365)))
        # ön çapraz (üst şase) raya 12° ile yatar, izi 145x41 mm: 30 mm'lik ray yüzüne sığmaz → 5 mm oturma plakası
        L.append(Plaka(f"on_capraz_ayak_{ys}", f"on_capraz_ayak_{ys}", dik(15, 175, 224, 276), 5.0, yatay(sg, 270 if sg > 0 else 265)))
        # üst şase ayak plakaları (5 mm): Ø30 boru 30 mm profilin kenarına tam gelir → köşe dikişine yer yok ve 2 mm yüz esner (katı FEA 217 MPa, 3 g). Plaka yanaklara kaynar.
        for nm, f_, y_ in (("A_diregi", dik(1108, 1192, KZ - 23, KZ + 23), 25), ("ana_halka", dik(2105, 2173, KZ - 23, KZ + 23), 25), ("arka_ayak", dik(2738, 2822, 227, 273), 315)):
            L.append(Plaka(f"ayak_{nm}_{ys}", "ust_ayak", f_, 5.0, yatay(sg, y_ + 5 if sg > 0 else y_)))
        th = np.degrees(np.arctan2(KZ - 250, 380)); f_ = (bd.Sketch() + dik(-50, 50, -23, 23)).moved(bd.Location((838, gecis_z(838), 0), (0, 0, th)))
        L.append(Plaka(f"ayak_on_ayak_{ys}", "ust_ayak", tekyuz(f_), 5.0, yatay(sg, 30 if sg > 0 else 25)))
        # x 550 / x 2410 dikme dipleri: dış ve iç yüze 6 mm plaka (gerçek kuvvetli katı FEA: plakasız 154 / 141 MPa)
        for nm, xd in (("on_x550", 550), ("arka_x2410", 2410)):
            for yz, z0 in (("dis", 265.0), ("ic", 229.0)):
                f = dik(xd - 11, xd + 11, 31, 100) if yz == "dis" else dik(xd - 8, xd + 11, 0, 100)      # iç: çerçevenin iç yüzüne de biner, enineye (x −10) değmez
                if yz == "dis" and xd == 2410: f = tekyuz(bd.Sketch() + (f - dik(xd - 6.5, xd + 6.5, 30, 38) - bd.Circle(6.5).moved(bd.Location((xd, 38)))))      # arka kulak (x 2407–2413) köküne değmesin: yükü ona toplar (142 MPa)
                L.append(Plaka(f"dikme_dibi_{nm}_{yz}_{ys}", "dikme_dibi", f, T, bd.Plane(origin=(0, 0, z0 if sg > 0 else -z0 - T), x_dir=(1, 0, 0), z_dir=(0, 0, 1))))
        # arka toe kulağı (D2): 40×72×6 taban dikmenin iki yanına 5 mm taşar (kaynak yan yüzlere), üstünde 2 × 8 mm kulak, çatal 16
        py, pz = AR["TRi"][1], AR["TRi"][2]; xt = AR["TRi"][0]
        L.append(Plaka(f"arka_toe_{ys}_taban", f"arka_toe_{ys}", dik(xt - 20, xt + 20, py - 36, py + 36), T, bd.Plane(origin=(0, 0, 265.0 if sg > 0 else -265.0 - T), x_dir=(1, 0, 0), z_dir=(0, 0, 1))))
        f = bd.Sketch() + bd.make_hull(bd.Polyline((271, py - 30), (271.5, py - 30), (271.5, py + 30), (271, py + 30), close=True).edges() + (bd.Sketch() + bd.Circle(13).moved(bd.Location((pz, py)))).edges())
        f = f - dik(200, 271, py - 60, py + 60); f = f - bd.Circle(DEL / 2).moved(bd.Location((pz, py)))
        for s in (-1, 1):
            xi = xt + s * 8.0; xm = xi if s * sg < 0 else xi + s * 8.0
            L.append(Plaka(f"arka_toe_{ys}_kulak_{'on' if s < 0 else 'arka'}", f"arka_toe_{ys}", tekyuz(f), 8.0, kulak_duz(sg, xm)))
    for z in (-120, 80):                                                        # akü tepsisi lamaları: x 2565 enine ↔ arka çerçeve (üst yüz y 25)
        L.append(Plaka(f"aku_lamasi_{'sag' if z < 0 else 'sol'}", "aku", dik(2552, 2812, 0, 40), 5.0, bd.Plane(origin=(0, 25, z + 40), x_dir=(1, 0, 0), z_dir=(0, 1, 0))))
    # çeki kancası (Madde 46j): ön çerçevenin altına kaynaklı 6 mm levha, Ø32 göz (≥30), gövdenin altında/içinde; yük kaynağa kesme olarak gider
    f = bd.Sketch() + bd.make_hull((bd.Polyline((-13, -45), (13, -45), (13, 45), (-13, 45), close=True).edges()) + (bd.Sketch() + bd.Circle(30).moved(bd.Location((-47, 0)))).edges())
    L.append(Plaka("cekme_kancasi", "cekme", tekyuz(f - bd.Circle(16).moved(bd.Location((-47, 0)))), T, bd.Plane(origin=(0, -25, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))))
    # kremayer levhası: tek parça U, kremayerin kendi iki kelepçesi 4 × 1/4" ile arkadan cıvatalanır [Ürün: Kaz ETG-0215: 1,875" düşey, 10,5" yatay aralık]
    ym, za = ON["TRi"][1], 133.35
    f = bd.make_face(bd.Polyline((-160, -5), (160, -5), (160, 26), (151, 122), (116, 122), (90, 26), (-90, 26), (-116, 122), (-151, 122), (-160, 26), close=True))
    f = bd.fillet([v for v in f.vertices() if abs(v.Y - 26) < 1 and abs(v.X) < 100], 12); f = bd.fillet([v for v in f.vertices() if abs(v.Y - 122) < 1], 8); f = bd.Sketch() + f
    for a in (-za, za):
        for dy in (-23.8125, 23.8125): f = f - bd.Circle(3.3).moved(bd.Location((a, ym + dy)))
    L.append(Plaka("kremayer_levhasi", "kremayer", tekyuz(f), T, bd.Plane(origin=(XK + 15 + T, 0, 0), x_dir=(0, 0, 1), z_dir=(-1, 0, 0))))
    return L

def mastarlar():
    """Pivot kaynak mastarı (şase parçası değil; 10 mm S235): çatalın ortasına girer, iki rayın dış yüzüne dayanır, alt/üst pivot deliğini birlikte tutar.
    Ø10 mil + iki yanda 17 mm ara burç = 44 mm çatal."""
    L = []
    for ad, y_u, hu in (("on", 240.0, 50.0), ("arka", KIRIS_Y, 50.0)):
        hp = ON if ad == "on" else AR; (_, y1, z1), (_, y2, z2) = hp["LF"], hp["UF"]; ub, ut = y_u - hu / 2, y_u + hu / 2
        f = bd.make_face(bd.Polyline((265, -24), (300, -24), (300, ut - 1), (265, ut - 1), (265, ub), (269, ub), (269, ub - T - 1), (265, ub - T - 1), (265, 25 + T), (269, 25 + T), (269, 24.5), (265, 24.5), close=True))
        for y, z in ((y1, z1), (y2, z2)): f = f - bd.Circle(5.05).moved(bd.Location((z, y)))
        L.append((f"M_{ad}_pivot_mastari", tekyuz(bd.Sketch() + f), 10.0, 2))
    return L

def delikli(p):
    """Motor kızağı: P1 cıvataları için 2 × Ø13 (içine 30 mm boy Ø13/Ø8,5 burç kaynaklı, profil ezilmez)."""
    k = p.kati()
    if p.ad.startswith("motor_kizagi"):
        for x in (2385, 2565): k = k - bd.Cylinder(6.5, 40).moved(bd.Location((x, 216, 82 if "sol" in p.ad else -82)))
        k = k.solids()[0]
    return k
def burclar():
    return [(f"motor_burcu_x{x}_{ys}", (bd.Cylinder(6.5, 30) - bd.Cylinder(4.25, 40)).moved(bd.Location((x, 216, sg * 82))).solids()[0]) for sg, ys in ((1, "sol"), (-1, "sag")) for x in (2385, 2565)]

def sase(): return ([(p.ad, delikli(p), "profil") for p in profiller()] + [("plk_" + p.ad, p.kati(), "plaka") for p in plakalar()] + [(a, s, "talasli") for a, s in burclar()])

if __name__ == "__main__":
    S = sase(); print(len(S), {t: sum(1 for x in S if x[2] == t) for t in ("profil", "plaka", "talasli")})
    for a, s, t in S: s.label = a; assert s.is_valid and s.volume > 100, a
    print("profil kg", round(sum(s.volume for a, s, t in S if t == "profil") * 2.7e-6, 2), "plaka kg", round(sum(s.volume for a, s, t in S if t != "profil") * 2.7e-6, 2))
    k = [(a, s, s.bounding_box()) for a, s, t in S]; n = 0
    for i in range(len(k)):
        for j in range(i + 1, len(k)):
            A, B = k[i][2], k[j][2]
            if any(getattr(A.min, c) > getattr(B.max, c) - 1e-3 or getattr(B.min, c) > getattr(A.max, c) - 1e-3 for c in "XYZ"): continue
            v = k[i][1] & k[j][1]; v = v.volume if v is not None and hasattr(v, "volume") else 0
            if v > 0.5: n += 1; print("İÇ İÇE", k[i][0], k[j][0], round(v, 1))
    print("iç içe giren", n)
    bd.export_step(bd.Compound(children=[s for _, s, _ in S], label="alt_sase_v13_RevD"), f"{KOK}/out/v13/alt_sase_v13_RevD{EK}.step")
