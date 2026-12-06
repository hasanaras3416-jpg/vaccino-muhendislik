"""Vaccino dış kabuk — konsept K2 (5 Ara 2026): tasarım öncelikli ana yüzey.
K1 mevcut şasenin kutu formuna giydirilmişti; K2 yalnız gerçek sınırlara göre çizilir: tekerler (iz 1010, R 279, yaylanma ±25,
direksiyon ±29,5°), sürücü ve kask boşluğu, Shell Eco-marathon 2027 Madde 45–46. Şase (özellikle kabin üst yapısı ve
halkalar) bu yüzeyin içine sonradan yeniden sığdırılacaktır (B planı yuvarlak halkalar).
Dil: damla gövde, belde incelen kabin + teker üstünde şişkin çamurluklar, yuvarlak burun ve LED kaş, sürücü başının üstünde
tepe yapıp kesik (Kamm) kuyruğa inen tavan, kabin etrafını saran koyu cam, şampanya altın omuz çizgisi.
Kesitler kapalı periyodik B-spline; burun bir tepe noktasından başlar (sivri uç yok, Madde 46i).
Koordinat: şase (X geri, Y yukarı, Z sola), zemin y = −164, mm."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))

KAL = 3.0
# x, yb (alt), Wl (alt/çamurluk yarı genişlik), ysh (çamurluk/omuz y), Wg (bel yarı genişlik), yk (bel y), Wr (tavan yarı gen.), yt (orta üst)
IST = np.array([
    [ -60,  22, 330, 175, 300, 215, 170, 250],
    [ -20,  -2, 490, 230, 450, 270, 290, 305],
    [  60, -15, 590, 290, 550, 335, 380, 355],
    [ 200, -25, 638, 370, 600, 405, 440, 400],
    [ 340, -25, 650, 430, 615, 455, 470, 430],
    [ 475, -25, 652, 455, 610, 480, 480, 448],
    [ 620, -25, 648, 450, 590, 485, 470, 470],
    [ 790, -25, 640, 430, 560, 492, 450, 515],
    [ 980, -25, 634, 405, 548, 500, 440, 640],
    [1200, -25, 632, 390, 535, 505, 425, 795],
    [1450, -25, 632, 385, 530, 505, 410, 905],
    [1750, -25, 632, 385, 528, 505, 402, 968],
    [2000, -25, 632, 390, 530, 505, 392, 958],
    [2220, -25, 638, 420, 540, 510, 372, 912],
    [2475, -25, 652, 458, 552, 520, 345, 830],
    [2660, -25, 638, 455, 520, 515, 290, 740],
    [2800, -15, 600, 438, 482, 500, 255, 650],
    [2900,  10, 548, 410, 440, 472, 220, 585],
    [2918,  40, 505, 390, 405, 452, 200, 548],
], float)
UC = np.array([-95.0, 150.0])                                       # burun ucu (yan görünüşte)

def ist(x):
    xs = np.linspace(IST[0, 0], IST[-1, 0], 800)
    cols = [np.interp(xs, IST[:, 0], IST[:, j]) for j in range(1, 8)]
    k = np.exp(-0.5 * (np.arange(-40, 41) / 9.0) ** 2); k /= k.sum()
    sm = [np.convolve(np.pad(c, 40, mode="edge"), k, "valid") for c in cols]
    return [float(np.interp(x, xs, c)) for c in sm]

def yari_kesit(x, ic=0.0, alt=0.0):
    yb, Wl, ysh, Wg, yk, Wr, yt = ist(x)
    Wl -= ic; Wg -= ic; Wr -= ic; yt -= ic; yb += ic - alt
    ysh = max(ysh, yb + 40); yk = max(yk, ysh + 15)
    # kaput (orta, bel çizgisinin altında) ile tavan (üstünde) arasında sürekli geçiş: s = 0 kaput, 1 tavan
    sb = float(np.clip((yt - yk + 20.0) / 80.0, 0.0, 1.0)); sb = sb * sb * (3 - 2 * sb)
    y7_t = yk + 0.62 * (yt - yk); y7_k = yk - 0.25 * (yk - yt)
    y8_t = yt - 0.08 * (yt - yk); y8_k = yk - 0.55 * (yk - yt)
    cr = 0.016 * Wr * sb
    pts = [
        (0.0, yb), (0.55 * Wl, yb), (0.90 * Wl, yb + 0.10 * (ysh - yb)), (0.995 * Wl, yb + 0.48 * (ysh - yb)),
        (0.985 * Wl, ysh), (Wg + 0.45 * (Wl - Wg), ysh + 0.55 * (yk - ysh)), (Wg, yk),
        (Wr + 0.50 * (Wg - Wr), sb * y7_t + (1 - sb) * y7_k), (Wr, sb * y8_t + (1 - sb) * y8_k),
        (0.5 * Wr, yt + 0.75 * cr), (0.0, yt + cr),
    ]
    w = float(np.clip((90.0 - x) / 170.0, 0.0, 1.0)); w = w * w * (3 - 2 * w)       # burunda dışbükey süperelipse geçiş
    if w > 0:
        ytop = max(p[1] for p in pts); cy = 0.5 * (yb + ytop); a = max(p[0] for p in pts); b = 0.5 * (ytop - yb); n = 2.6
        q = []
        for z, y in pts:
            th = np.arctan2(y - cy, z if abs(z) > 1e-6 else 1e-6)
            r = (abs(np.cos(th) / a) ** n + abs(np.sin(th) / b) ** n) ** (-1.0 / n)
            q.append(((1 - w) * z + w * r * np.cos(th), (1 - w) * y + w * (cy + r * np.sin(th))))
        q[0] = (0.0, q[0][1]); q[-1] = (0.0, q[-1][1])
        pts = q
    return pts

def tel(x, ic=0.0, alt=0.0):
    yar = yari_kesit(x, ic, alt)
    tam = yar[:-1] + [yar[-1]] + [(-z, y) for z, y in reversed(yar[1:-1])]
    v = [bd.Vector(x, y, z) for z, y in tam]
    return bd.Wire([bd.Edge.make_spline(v, periodic=True)])

XS = sorted(set([float(v) for v in IST[:, 0]] + [130.0, 400.0, 540.0, 700.0, 880.0, 1100.0, 1330.0, 1600.0, 1880.0, 2110.0, 2340.0, 2570.0, 2730.0, 2860.0]))

def burun_teli(k, dx):
    """Burun kapağı: ilk kesit, burun ucu merkezine doğru k oranında küçültülmüş, dx kadar önde."""
    x0 = XS[0]; yar = yari_kesit(x0)
    tam = yar[:-1] + [yar[-1]] + [(-z, y) for z, y in reversed(yar[1:-1])]
    v = [bd.Vector(x0 - dx, UC[1] + k * (y - UC[1]), k * z) for z, y in tam]
    return bd.Wire([bd.Edge.make_spline(v, periodic=True)])

def govde_kati(ic=0.0, alt=0.0):
    xs = [x for x in XS if XS[0] + 2 * ic <= x <= XS[-1] - 2 * ic] if ic else XS
    burun = [burun_teli(k, 45.0 * (1 - np.sqrt(max(0.0, 1 - (1 - k) ** 2)))) for k in (0.25, 0.5, 0.7, 0.86, 0.96)]   # yuvarlak burun (tepe noktası boolean'ı bozar)
    return bd.Solid.make_loft(burun + [tel(x, ic, alt) for x in xs], ruled=False)

AKS = (475.0, 2475.0)
def kabuk_ham():
    """Konsept görsel: dolu gövde (dışarıdan kabukla aynı). Davlumbaz cepleri iç çamurluk yüzeyini kendiliğinden verir."""
    s = govde_kati()
    for x in AKS:
        for sz in (1, -1):
            s = s - bd.Solid.make_cylinder(322.0, 300, bd.Plane(origin=(x, 115.0, sz * 430.0), z_dir=(0, 0, sz)))
    return s

def bolge(poligon_xy, z0, z1):
    w = bd.Wire.make_polygon([bd.Vector(x, y, z0) for x, y in poligon_xy], close=True)
    return bd.extrude(bd.Face(w), z1 - z0, dir=(0, 0, 1))

def bel_y(x):
    return ist(x)[4]

def cam_bolgesi():
    """Kabini saran koyu cam: ön cam + yan camlar + arka cam tek bant; tavan omurgası (|Z|<250, X>1300) gövde renginde."""
    xs = np.linspace(805, 2400, 40)
    alt = [(x, bel_y(x) + 18) for x in xs]
    ust = [(2400, 1100), (805, 1100)]
    reg = bolge(alt + ust, -900, 900)
    omurga = bolge([(1290, 700), (2500, 700), (2500, 1200), (1290, 1200)], -250, 250)
    return reg - omurga

def kas_led():
    """Burunda LED kaş: yan görünüşte ince bant, |Z| < 520."""
    xs = np.linspace(-110, 330, 30)
    ust = [(x, 268 + 0.20 * max(x, 0) + 8) for x in xs]; alt = [(x, 268 + 0.20 * max(x, 0) - 4) for x in xs[::-1]]
    return bolge(ust + alt, -520, 520) - bd.Box(800, 800, 2 * 150).moved(bd.Location((100, 300, 0)))

def omuz_cizgisi():
    """Şampanya altın kılıç çizgisi: ön davlumbaz arkasında altta başlar, kapı boyunca kavisle yükselip arka çamurluğun omzuna çıkar."""
    xs = np.linspace(860, 2860, 60)
    t = (xs - 860) / 2000.0
    y0 = 120 + 330 * t ** 1.8
    kal = 5 + 6 * np.sin(np.pi * np.clip(t * 1.1, 0, 1))
    ust = list(zip(xs, y0 + kal)); alt = list(zip(xs[::-1], (y0 - kal)[::-1]))
    return bolge(ust + alt, -900, 900) - bd.Box(5000, 3000, 2 * 540).moved(bd.Location((1500, 0, 0)))

def on_hava_girisi():
    """Ön alt hava girişi (parlak siyah): önden bakışta gülümseyen ağız, burun boyunca X'e doğru uzatılmış."""
    zs = np.linspace(-400, 400, 41)
    ust = [(z, 150 - 70 * (z / 400) ** 2 + 25 * (abs(z) / 400) ** 6) for z in zs]
    alt = [(z, 40 + 30 * (z / 400) ** 2) for z in zs[::-1]]
    w = bd.Wire.make_polygon([bd.Vector(-140, y, z) for z, y in ust + alt], close=True)
    return bd.extrude(bd.Face(w), 260, dir=(1, 0, 0))

def difuzor():
    return bolge([(2700, -40), (2960, -40), (2960, 150), (2700, 60)], -520, 520)

def stop_led():
    return bolge([(2840, 455), (2840, 475), (2960, 478), (2960, 458)], -700, 700)

def alt_etek():
    """Alt kısım parlak siyah karbon (iki ton): Y < 95."""
    return bd.Box(4000, 300, 2000).moved(bd.Location((1400, 95 - 150, 0)))

KAPI = [(1150, 140), (1150, 470), (1230, 840), (1300, 930), (2040, 930), (2090, 480), (2090, 140)]
def kapi_dersi():
    out = []
    w = bd.Wire.make_polygon([bd.Vector(x, y, 0) for x, y in KAPI], close=True)
    f = bd.Face(w); f2 = bd.offset(f, -3.0)
    halka = bd.extrude(f, 900, dir=(0, 0, 1)) - bd.extrude(f2, 900, dir=(0, 0, 1))
    halka = halka & bd.Box(4000, 3000, 450, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((1500, 500, 470)))   # yalnız yüzeye yakın 3 mm derz
    return [halka, halka.mirror(bd.Plane.XY)]

def sensor_tacı():
    """Tavana gömülü sensör tacı (LiDAR + kamera): damla formlu kaporta, üstte Hesai JT128."""
    def elips(x, y, a, b):
        return bd.Wire.make_polygon([bd.Vector(x + a * np.cos(t), y, b * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)[:-1]], close=True)
    yt = ist(1700)[6]
    taban = bd.Solid.make_loft([elips(1690, yt - 12, 230, 120), elips(1700, yt + 25, 170, 90), elips(1715, yt + 48, 95, 62)], ruled=False)
    taban.label = "govde_sensor_taci"; taban.color = "#1b1d21"
    pl = lambda y: bd.Plane(origin=(1715, y, 0), z_dir=(0, 1, 0))
    l1 = bd.Solid.make_cylinder(50, 18, pl(yt + 48)); l1.label = "lidar_hesai_jt128_govde"; l1.color = "#2d3136"
    l2 = bd.Solid.make_cylinder(48.5, 36, pl(yt + 66)); l2.label = "lidar_hesai_jt128_pencere"; l2.color = bd.Color(0.1, 0.12, 0.16, 0.9)
    l3 = bd.Solid.make_cylinder(50, 12, pl(yt + 102)); l3.label = "lidar_hesai_jt128_kapak"; l3.color = "#2d3136"
    return [taban, l1, l2, l3]

def ayna_kameralari():
    """Dikiz: ince kanatlı kamera aynası (Madde 28d elektronik dikiz) — gövde rengi."""
    out = []
    for sz in (1, -1):
        y = bel_y(1080) + 30; zc = ist(1080)[3]
        kol = bd.Solid.make_loft([bd.Wire.make_polygon([bd.Vector(1060 + dx, y + dy, sz * (zc - 10)) for dx, dy in ((0, -6), (60, -6), (60, 6), (0, 6))], close=True),
                                  bd.Wire.make_polygon([bd.Vector(1075 + dx, y + 20 + dy, sz * (zc + 70)) for dx, dy in ((0, -5), (45, -5), (45, 5), (0, 5))], close=True)], ruled=True)
        kafa = bd.Box(70, 34, 40).moved(bd.Location((1100, y + 20, sz * (zc + 85))))
        a = kol + kafa; a.label = f"govde_ayna_kamera_{'sol' if sz > 0 else 'sag'}"; a.color = "#1b1d21"; out.append(a)
    return out

def jant_kapaklari():
    out = []
    for x in AKS:
        for sz in (1, -1):
            pl = bd.Plane(origin=(x, 115.0, sz * 568.5), z_dir=(0, 0, sz))
            d = bd.Solid.make_cone(214.0, 165.0, 6.0, pl)
            d.label = f"jant_kapagi_{'on' if x < 1000 else 'arka'}_{'sol' if sz > 0 else 'sag'}"; d.color = "#16181b"; out.append(d)
            r = bd.Solid.make_cylinder(214.0, 2.0, bd.Plane(origin=(x, 115.0, sz * 566.0), z_dir=(0, 0, sz))) - bd.Solid.make_cylinder(200.0, 2.0, bd.Plane(origin=(x, 115.0, sz * 566.0), z_dir=(0, 0, sz)))
            r.label = f"jant_kapagi_halka_{'on' if x < 1000 else 'arka'}_{'sol' if sz > 0 else 'sag'}"; r.color = "#cbb98b"; out.append(r)
    return out

RENK = dict(ust="#3c4047", alt="#141518", cam=bd.Color(0.16, 0.2, 0.26, 0.9), led=bd.Color(0.96, 0.97, 1.0, 1.0),
            stop=bd.Color(0.85, 0.06, 0.08, 1.0), altin="#cbb98b")

def parcalar():
    kab = kabuk_ham()
    bolumler = []
    for ad, reg in (("cam", cam_bolgesi()), ("kas_led", kas_led()), ("omuz_cizgisi", omuz_cizgisi()), ("stop_led", stop_led()),
                    ("on_hava_girisi", on_hava_girisi()), ("difuzor", difuzor())):
        p = kab & reg; kab = kab - reg; bolumler.append((ad, p))
    for r in kapi_dersi(): kab = kab - r
    alt = kab & alt_etek(); ust = kab - alt_etek()
    ust.label, ust.color = "govde_karbon_ust", RENK["ust"]; alt.label, alt.color = "govde_karbon_alt", RENK["alt"]
    out = [ust, alt]
    for ad, p in bolumler:
        p.label = f"govde_{ad}"; p.color = {"cam": RENK["cam"], "kas_led": RENK["led"], "omuz_cizgisi": RENK["altin"], "stop_led": RENK["stop"],
                   "on_hava_girisi": "#08090a", "difuzor": "#08090a"}[ad]; out.append(p)
    return out + sensor_tacı() + ayna_kameralari() + jant_kapaklari()

@model
def govde_k2():
    return bd.Compound(children=parcalar(), label="govde_K2")

@model
def gorsel_govde_k2():
    return bd.Compound(children=parcalar(), label="govde_K2").rotate(bd.Axis.X, 90)

@model
def gorsel_k2_tekerli():
    import arac_tam as AT
    p = parcalar()
    for ad in ("on", "arka"):
        for side in (1, -1):
            p += [q for q in AT.gobek_kosesi(ad, side) if (q.label or "").startswith(("lastik", "jant_", "kollu_merkez", "fren_diski", "kaliper"))]
    return bd.Compound(children=p, label="vaccino_K2").rotate(bd.Axis.X, 90)

if __name__ == "__main__":
    for f in (govde_k2, gorsel_govde_k2, gorsel_k2_tekerli):
        print(f.__name__, f().id)

