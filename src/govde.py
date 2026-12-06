"""Vaccino dış kabuk — konsept K1 (4 Ara 2026). Malzeme: karbon fiber (prepreg sandviç, ~3 mm), üretim Konya.
Shell Eco-marathon 2027 Bölüm I Madde 45–46 sınırları:
  genişlik 1200–1300 (K1: 1290), boy 2200–3500 (K1: ≈2990), yükseklik 1000–1300 (K1: tavan ≈1165, LiDAR ile ≈1250),
  zemin açıklığı ≥ 100 (K1: etek altı 139), üstten tekerler ve süspansiyon kapalı, önden/arkadan tekerler aks hizasına
  kadar örtülü, iki kapı ≥ 500×800 (K1: 900×840), sabit tavan, silecekli ön cam, sivri uç yarıçapı ≥ 50.
Kurgu: kesitler (istasyon tablosu) → düzgün loft dış yüzey; iç yüzey 3 mm içeride ve tabanı açık → kabuk.
Teker davlumbazları yanlardan açılır (yandan teker görünür, kurala uygun). Camlar, ışıklar, şerit kabuğun bölgeleridir.
Koordinat: şase (X geri, Y yukarı, Z sola), zemin y = −164, mm."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import saclar as SAC

KAL = 3.0
ZEMIN = -164.0
# x: W (yarı genişlik, bel), yb (alt kenar), yk (bel/omuz çizgisi), Wr (tavan omzu yarı genişlik), yt (omuz üstü), yc (orta üst)
IST = np.array([
    [-100, 170,  80, 150, 120, 200, 205],
    [ -70, 420,  15, 225, 330, 300, 290],
    [   0, 575, -20, 300, 470, 395, 330],
    [ 200, 632, -25, 380, 560, 480, 375],
    [ 475, 645, -25, 425, 585, 505, 405],
    [ 750, 642, -25, 455, 565, 505, 450],
    [ 920, 638, -25, 480, 535, 545, 530],
    [1100, 634, -25, 515, 440, 805, 818],
    [1225, 634, -25, 530, 410, 990, 1003],
    [1300, 634, -25, 530, 405, 990, 1004],
    [1650, 634, -25, 530, 398, 987, 1002],
    [2050, 633, -25, 530, 398, 985, 1000],
    [2200, 628, -25, 525, 398, 968, 982],
    [2475, 645, -25, 505, 370, 910, 922],
    [2700, 612, -25, 485, 340, 845, 856],
    [2860, 585, -25, 465, 300, 715, 722],
    [2890, 560,  -5, 450, 270, 665, 670],
], float)

def ist(x):
    """İstasyon değerleri (düzgün: doğrusal ara değer + Gauss yumuşatma)."""
    xs = np.linspace(IST[0, 0], IST[-1, 0], 600)
    cols = [np.interp(xs, IST[:, 0], IST[:, j]) for j in range(1, 7)]
    k = np.exp(-0.5 * (np.arange(-30, 31) / 6.0) ** 2); k /= k.sum()
    sm = [np.convolve(np.pad(c, 30, mode="edge"), k, "valid") for c in cols]
    return [float(np.interp(x, xs, c)) for c in sm]

def kesit_noktalari(x, ic=0.0, alt_uzat=0.0):
    W, yb, yk, Wr, yt, yc = ist(x)
    W -= ic; Wr -= ic; yt -= ic; yc -= ic; yb = yb + ic - alt_uzat
    rb = min(60.0, (yk - yb) * 0.45)
    yar = [(0.0, yb), (W * 0.5, yb)]
    yar += [(W - rb + rb * np.sin(a), yb + rb - rb * np.cos(a)) for a in np.linspace(0, np.pi / 2, 6)[1:]]
    yar += [(W, yk)]
    for s in np.linspace(0, 1, 10)[1:]:                                  # bel → tavan omzu (içe yatık cam evi)
        e = s ** 1.6
        yar.append((W + (Wr - W) * e, yk + (yt - yk) * s))
    for s in np.linspace(0, 1, 9)[1:]:                                   # omuz → orta (kubbe / kaput çukuru)
        z = Wr * (1 - s); y = yt + (yc - yt) * (0.5 - 0.5 * np.cos(np.pi * s)) + (yc - yt) * 0
        yar.append((z, y))
    pts = [(z, y) for z, y in yar[:-1]] + [(-z, y) for z, y in reversed(yar[1:-1])]
    return [bd.Vector(x, y, z) for z, y in pts]

XS = list(IST[:, 0]) + [-85, 100, 330, 620, 1000, 1160, 1260, 1450, 1850, 2340, 2600, 2790, 2876]
XS = sorted(set(float(x) for x in XS))

def govde_kati(ic=0.0, alt_uzat=0.0):
    xs = XS if ic == 0 else [min(max(x, XS[0] + 2 * ic), XS[-1] - 2 * ic) for x in XS]   # iç yüzey uçlardan kısa: burun ve kuyruk kapalı
    xs = sorted(set(xs))
    tel = [bd.Wire.make_polygon(kesit_noktalari(x, ic, alt_uzat), close=True) for x in xs]
    return bd.Solid.make_loft(tel, ruled=False)

def kabuk_ham():
    dis = govde_kati()
    ic = govde_kati(KAL, 80.0)                                           # 3 mm içeride, tabanı açık
    return dis - ic

def bolge(poligon_xy, z0, z1):
    """Yan görünüşte (X, Y) çokgen, Z aralığında prizma."""
    w = bd.Wire.make_polygon([bd.Vector(x, y, z0) for x, y in poligon_xy], close=True)
    return bd.extrude(bd.Face(w), z1 - z0, dir=(0, 0, 1))

AKS = {"on": 475.0, "arka": 2475.0}
DAVLUMBAZ_R = 322.0          # tekerin yan görünüşteki en büyük yarıçapı 279 + yaylanma 25 + 18 mm boşluk

def davlumbaz_astari():
    """İç çamurluk (karbon, 2 mm): teker çevresinde R 324–326 silindir kabuk, |Z| 425…kabuk dış yüzü, alt kenar gövde alt kenarında.
    Davlumbazdan şase ve süspansiyonun görünmesini önler (Madde 46b) ve tekeri sürücü bölmesinden ayırır (Madde 48b)."""
    out = []
    for ad, x in AKS.items():
        for sz in (1, -1):
            pl = bd.Plane(origin=(x, 115.0, sz * 425.0), z_dir=(0, 0, sz))
            r = bd.Solid.make_cylinder(326.0, 240, pl) - bd.Solid.make_cylinder(324.0, 240, pl)
            r = r & bd.Box(800, 700, 600).moved(bd.Location((x, -25 + 350, sz * 600.0)))
            r = r & govde_kati(KAL, 80.0)                                   # kabuğun iç yüzüne kadar
            for b in SAC.borular(x - 400, x + 400, 18.0):                    # şase borularının çevresinde 3 mm boşlukla kırpılır
                if b.bounding_box().max.Z * sz > 380 or b.bounding_box().min.Z * sz > 380:
                    r = r - b
            r.label = f"govde_ic_camurluk_{ad}_{'sol' if sz > 0 else 'sag'}"; r.color = "#17191c"; out.append(r)
    return out

def jant_kapaklari():
    """Aerodinamik jant kapağı (karbon, 3 mm, hafif kubbeli): jantın dış yüzüne, kollu merkezin önüne (Z ±568…±575)."""
    out = []
    for ad, x in AKS.items():
        for sz in (1, -1):
            pl = bd.Plane(origin=(x, 115.0, sz * 568.5), z_dir=(0, 0, sz))
            d = bd.Solid.make_cone(214.0, 160.0, 6.0, pl) + bd.Solid.make_cone(160.0, 40.0, 4.0, bd.Plane(origin=(x, 115.0, sz * 574.5), z_dir=(0, 0, sz)))
            d.label = f"jant_kapagi_{ad}_{'sol' if sz > 0 else 'sag'}"; d.color = "#22252a"; out.append(d)
    return out

def davlumbaz_kesici():
    out = []
    for x in AKS.values():
        for sz in (1, -1):
            c = bd.Solid.make_cylinder(DAVLUMBAZ_R, 260, bd.Plane(origin=(x, 115.0, sz * 455.0), z_dir=(0, 0, sz)))
            out.append(c)
    return out

ON_CAM = [(945, 548), (1245, 985), (1300, 990), (1000, 548)]
def bolgeler():
    on_cam = bolge([(940, 540), (1238, 983), (1268, 1010), (1268, 1100), (900, 1100), (900, 540)], -470, 470)
    yan_cam = bolge([(1215, 600), (1285, 935), (2040, 935), (2085, 600)], -800, 800) - bd.Box(4000, 3000, 2 * 420).moved(bd.Location((1500, 0, 0)))
    arka_cam = bolge([(2215, 905), (2240, 975), (2440, 900), (2420, 860)], -300, 300)
    farlar = bolge([(-110, 215), (-110, 255), (60, 340), (80, 300)], -560, 560) - bd.Box(400, 400, 2 * 230).moved(bd.Location((0, 280, 0)))
    stop = bolge([(2850, 600), (2850, 640), (2920, 650), (2920, 610)], -600, 600)
    serit = bolge([(-50, 238), (2880, 560), (2880, 574), (-50, 252)], -800, 800) - bd.Box(6000, 3000, 2 * 600).moved(bd.Location((1400, 0, 0)))
    return dict(on_cam=on_cam, yan_cam=yan_cam, arka_cam=arka_cam, farlar=farlar, stop=stop, serit=serit)

KAPI = [(1185, 120), (1185, 560), (1230, 860), (1285, 945), (2045, 945), (2090, 560), (2090, 120)]   # kapı açıklığı dış hattı
def kapi_hatti(gen=3.0):
    """Kapı derz çizgisi (3 mm), kabuk kalınlığı boyunca."""
    hat = bd.Wire.make_polygon([bd.Vector(x, y, 0) for x, y in KAPI], close=True)
    out = []
    for sz in (1, -1):
        f = bd.Face(hat); f2 = bd.offset(f, -gen) if True else None
        ring = (bd.extrude(f, 800, dir=(0, 0, 1)) - bd.extrude(f2, 800, dir=(0, 0, 1))).moved(bd.Location((0, 0, 0 if sz > 0 else -800)))
        out.append(ring)
    return out

def lidar_kulesi():
    """Robotaksi/ADC sensör kulesi: aerodinamik taban kaportası + Hesai JT128 (Ø≈100) + ZED 2i (175×30×33) önde."""
    def elips(x, y, a, b):
        return bd.Wire.make_polygon([bd.Vector(x + a * np.cos(t), y, b * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)[:-1]], close=True)
    taban = bd.Solid.make_loft([elips(1450, 1004, 140, 85), elips(1450, 1030, 120, 72), elips(1455, 1050, 85, 58)], ruled=False)
    taban.label = "govde_sensor_kaportasi"; taban.color = "#1a1c1f"
    pl = lambda y: bd.Plane(origin=(1455, y, 0), z_dir=(0, 1, 0))
    lid = bd.Solid.make_cylinder(50, 20, pl(1050)); lid.label = "lidar_hesai_jt128_govde"; lid.color = "#2d3136"
    pen = bd.Solid.make_cylinder(48.5, 38, pl(1070)); pen.label = "lidar_hesai_jt128_pencere"; pen.color = bd.Color(0.12, 0.14, 0.2, 0.85)
    kap = bd.Solid.make_cylinder(50, 12, pl(1108)); kap.label = "lidar_hesai_jt128_kapak"; kap.color = "#2d3136"
    cam = bd.Box(33, 30, 175).moved(bd.Location((1268, 1023, 0)))
    cam.label = "kamera_zed2i"; cam.color = "#111827"
    return [taban, lid, pen, kap, cam]

def aynalar():
    out = []
    for sz in (1, -1):
        sap = bd.Box(60, 18, 30).moved(bd.Location((1270, 640, sz * 630)))
        kafa = bd.Solid.make_loft([bd.Wire.make_polygon([bd.Vector(1250 + dx, 640 + dy, sz * (628 + dz)) for dx, dy, dz in
                [(0, -28, 0), (0, 28, 0), (0, 28, 40), (0, -28, 40)]], close=True),
                bd.Wire.make_polygon([bd.Vector(1310 + dx, 640 + dy, sz * (628 + dz)) for dx, dy, dz in
                [(0, -32, -5), (0, 32, -5), (0, 32, 62), (0, -32, 62)]], close=True)], ruled=True)
        a = sap + kafa; a.label = f"govde_ayna_{'sol' if sz > 0 else 'sag'}"; a.color = "#1d1f22"; out.append(a)
    return out

def silecek():
    s = bd.Box(14, 6, 520).moved(bd.Location((990, 610, 40)))
    s = s.rotate(bd.Axis((990, 610, 40), (1, 0, 0)), 0)
    s.label = "govde_silecek"; s.color = "#111111"; return s

def parcalar():
    kab = kabuk_ham()
    for k in davlumbaz_kesici(): kab = kab - k
    B = bolgeler(); bolum = {}
    for ad, reg in B.items():
        bolum[ad] = kab & reg; kab = kab - reg
    for r in kapi_hatti(): kab = kab - r
    kab.label, kab.color = "govde_karbon", "#1f2226"
    renk = dict(on_cam=bd.Color(0.55, 0.65, 0.75, 0.35), yan_cam=bd.Color(0.55, 0.65, 0.75, 0.35), arka_cam=bd.Color(0.4, 0.45, 0.5, 0.5),
                farlar=bd.Color(0.95, 0.97, 1.0, 1.0), stop=bd.Color(0.8, 0.08, 0.1, 1.0), serit="#cbb98b")
    out = [kab]
    for ad, s in bolum.items():
        s.label = f"govde_{ad}"; s.color = renk[ad]; out.append(s)
    return out + davlumbaz_astari() + jant_kapaklari() + lidar_kulesi() + aynalar() + [silecek()]

@model
def govde():
    return bd.Compound(children=parcalar(), label="govde_K1")

@model
def gorsel_govde():
    return bd.Compound(children=parcalar(), label="govde_K1").rotate(bd.Axis.X, 90)

if __name__ == "__main__":
    for f in (govde, gorsel_govde):
        print(f.__name__, f().id)
