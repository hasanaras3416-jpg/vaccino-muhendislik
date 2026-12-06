"""Vaccino GT yönü — 2B tasarım eskizi v1 (ölçekli: teker, aks, sürücü, kurallar gerçek).
Yan, ön ve arka görünüş + ışık imzası seçenekleri. Koordinat: X geri (0 = eski burun), Y yukarı (zemin −164), Z sola; mm."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, PathPatch, FancyBboxPatch, Ellipse
from matplotlib.path import Path
import os, sys
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cikti"); os.makedirs(OUT, exist_ok=True)
BG, BODY, BODY2, GLASS, GOLD, LED, RED, DARK = "#0d0e10", "#3a3e45", "#25282d", "#1c2a36", "#cbb98b", "#f4f6ff", "#d01820", "#060607"
ZEMIN, R, AKS = -164.0, 279.0, (475.0, 2475.0)

def cr_path(pts, kapali=True, gerilim=0.5):
    """Catmull-Rom noktalarından kübik Bezier Path."""
    P = np.asarray(pts, float); n = len(P)
    if kapali: P = np.vstack([P[-1], P, P[0], P[1]])
    else: P = np.vstack([P[0], P, P[-1]])
    verts = [tuple(P[1])]; codes = [Path.MOVETO]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = p1 + (p2 - p0) * gerilim / 3; c2 = p2 - (p3 - p1) * gerilim / 3
        verts += [tuple(c1), tuple(c2), tuple(p2)]; codes += [Path.CURVE4] * 3
    if kapali: verts.append(verts[0]); codes.append(Path.CLOSEPOLY)
    return Path(verts, codes)

def teker(ax, x, kapak=True):
    ax.add_patch(Circle((x, 115), R, fc="#111214", ec="#2c2f34", lw=1.2, zorder=4))
    ax.add_patch(Circle((x, 115), 214, fc="#1a1c20" if kapak else "#9aa1a8", ec=GOLD, lw=1.4, zorder=5))
    for a in np.linspace(0, 2 * np.pi, 6)[:-1]:                         # türbin kapak kanatları
        t = np.linspace(0, 1, 12); r = 40 + 160 * t; th = a + 0.9 * t
        ax.plot(x + r * np.cos(th), 115 + r * np.sin(th), color="#2b2e33", lw=2.2, zorder=6)
    ax.add_patch(Circle((x, 115), 38, fc=BODY2, ec=GOLD, lw=1, zorder=7))

# ---------------- YAN GÖRÜNÜŞ (araç sola bakar: X ekseni çizimde sola doğru artmaz → x_ç = X)
YAN = [(-105, 150), (-95, 255), (-55, 315), (60, 372), (300, 418), (600, 455), (900, 492), (1040, 520),
       (1250, 690), (1480, 880), (1700, 968), (1900, 985), (2150, 958), (2450, 870), (2700, 760), (2862, 700),
       (2900, 690), (2915, 600), (2918, 420), (2905, 250), (2880, 120), (2830, -5), (2700, -28), (2475, -28),
       (1400, -30), (475, -28), (120, -20), (-40, 10), (-90, 60)]
def yan(ax, isik="pence"):
    ax.add_patch(PathPatch(cr_path(YAN, gerilim=0.55), fc=BODY, ec="#55595f", lw=1.2, zorder=2))
    # cam evi: ön cam + yan cam + fastback cam, CR-Z ikinci (dikey) cam kuyrukta
    cam = [(1070, 545), (1280, 715), (1490, 880), (1700, 952), (1900, 968), (2140, 944), (2420, 862), (2640, 770),
           (2600, 700), (2250, 640), (1900, 600), (1500, 575), (1200, 560)]
    ax.add_patch(PathPatch(cr_path(cam, gerilim=0.5), fc=GLASS, ec="#0a0f14", lw=1, zorder=3))
    ax.add_patch(PathPatch(cr_path([(2905, 665), (2915, 600), (2916, 500), (2908, 470), (2895, 520), (2893, 650)], gerilim=0.4), fc=GLASS, ec="none", zorder=3))
    ax.plot([1880, 1905], [602, 965], color=BODY, lw=7, zorder=3, solid_capstyle="round")     # B direği (gövde rengi)
    # kapı derzi ve kol
    ax.add_patch(PathPatch(cr_path([(1180, 150), (1180, 545), (1260, 705), (1900, 960), (1905, 600), (2080, 590), (2095, 150)], kapali=False, gerilim=0.3), fc="none", ec="#1b1d21", lw=1.3, zorder=3))
    ax.plot([1690, 1780], [505, 505], color=GOLD, lw=2.2, zorder=4, solid_capstyle="round")
    # karakter çizgisi: ön çamurluktan geriye omuz kası, arka çamurluk üstünde kabarır
    ax.add_patch(PathPatch(cr_path([(330, 470), (800, 478), (1500, 500), (2150, 535), (2475, 585), (2780, 610)], kapali=False), fc="none", ec="#5e636b", lw=1.6, zorder=3))
    # kapı altı oyuk (içbükey gölge) ve altın kılıç çizgisi
    ax.add_patch(PathPatch(cr_path([(820, 60), (1500, 95), (2150, 150), (2150, 120), (1500, 60), (820, 30)], gerilim=0.3), fc="#2a2d32", ec="none", zorder=3))
    ax.add_patch(PathPatch(cr_path([(840, 102), (1500, 140), (2000, 210), (2260, 300), (2240, 308), (1980, 222), (1480, 152), (835, 112)], gerilim=0.35), fc=GOLD, ec="none", zorder=4))
    # davlumbazlar ve kemer dudakları
    for x in AKS:
        ax.add_patch(Circle((x, 115), 330, fc=DARK, ec="#4a4e55", lw=2.5, zorder=3))
        teker(ax, x)
    # far (yan görünüşte pençe uçları) ve stop (kuyruğu saran C)
    ax.add_patch(PathPatch(cr_path([(-70, 300), (60, 352), (190, 372), (170, 345), (40, 320), (-60, 278)], gerilim=0.4), fc=DARK, ec="#666", lw=0.8, zorder=4))
    for k in range(3):
        ax.plot([-40 + 55 * k, 30 + 55 * k], [292 + 14 * k, 332 + 12 * k], color=LED, lw=2.4, zorder=5, solid_capstyle="round")
    ax.add_patch(PathPatch(cr_path([(2800, 640), (2880, 655), (2905, 600), (2900, 470), (2860, 455), (2830, 520), (2835, 610)], gerilim=0.4), fc="#3a0608", ec=RED, lw=1.2, zorder=4))
    for k in range(3):
        ax.plot([2845, 2895], [610 - 45 * k, 600 - 45 * k], color=RED, lw=2.6, zorder=5)
    # alt ızgara girişi ve difüzör
    ax.add_patch(PathPatch(cr_path([(-85, 70), (-60, 200), (40, 190), (60, 60)], gerilim=0.3), fc=DARK, ec="none", zorder=3))
    ax.add_patch(Polygon([(2760, -25), (2905, 20), (2905, 140), (2830, 90)], fc=DARK, zorder=3))
    # sensör tacı
    ax.add_patch(PathPatch(cr_path([(1570, 955), (1650, 990), (1780, 1000), (1830, 975)], gerilim=0.5), fc="#1b1d21", ec="none", zorder=3))
    ax.add_patch(FancyBboxPatch((1660, 995), 100, 110, boxstyle="round,pad=0,rounding_size=12", fc="#2d3136", ec="none", zorder=3))
    ax.add_patch(FancyBboxPatch((1664, 1018), 92, 50, boxstyle="round,pad=0,rounding_size=4", fc="#c46a12", alpha=0.55, ec="none", zorder=4))
    # ayna kamera
    ax.add_patch(PathPatch(cr_path([(1150, 640), (1235, 655), (1250, 690), (1170, 690)], gerilim=0.3), fc=BODY2, zorder=5))
    # sürücü (ölçek referansı, kesik çizgi)
    from matplotlib.patches import Circle as C2
    ax.add_patch(C2((1888, 702), 130, fc="none", ec="#8b8f96", lw=0.8, ls="--", zorder=6))
    ax.plot([1508, 1858, 1888], [130, 510, 600], color="#8b8f96", lw=0.8, ls="--", zorder=6)
    ax.plot([1508, 1168, 728], [130, 240, 110], color="#8b8f96", lw=0.8, ls="--", zorder=6)
    ax.axhline(ZEMIN, color="#3a3d42", lw=1.2)

def olcu(ax, x0, x1, y, t, renk="#8b8f96"):
    ax.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", color=renk, lw=0.8))
    ax.text((x0 + x1) / 2, y + 18, t, color=renk, ha="center", fontsize=8)

# ---------------- ÖN / ARKA GÖRÜNÜŞ (Z yatay, Y dikey)
def govde_on():
    yar = [(0, -30), (560, -25), (640, 60), (650, 300), (630, 455), (560, 520), (470, 560), (430, 760), (395, 930), (300, 985), (0, 1000)]
    return yar + [(-z, y) for z, y in reversed(yar[1:-1])]

def on(ax, tip="pence"):
    ax.add_patch(PathPatch(cr_path(govde_on(), gerilim=0.5), fc=BODY, ec="#55595f", lw=1.2, zorder=2))
    ax.add_patch(PathPatch(cr_path([(0, 560), (430, 560), (415, 760), (380, 920), (0, 960), (-380, 920), (-415, 760), (-430, 560)], gerilim=0.45), fc=GLASS, ec="none", zorder=3))
    for sz in (1, -1):                                                   # tekerler ve çamurluk
        ax.add_patch(FancyBboxPatch((sz * 505 - 48, ZEMIN), 96, 300, boxstyle="round,pad=0,rounding_size=30", fc="#111214", ec="none", zorder=1))
    # ızgara: aslan yelesi petek, üstte amblem
    iz = [(0, 40), (330, 55), (420, 150), (360, 215), (150, 240), (0, 245), (-150, 240), (-360, 215), (-420, 150), (-330, 55)]
    ax.add_patch(PathPatch(cr_path(iz, gerilim=0.45), fc=DARK, ec="#5e636b", lw=1.2, zorder=4))
    clip = PathPatch(cr_path(iz, gerilim=0.45), transform=ax.transData)
    for i in range(-9, 10):                                              # yele dokusu: merkezden dışa yayılan altın çizgiler
        for j in range(4):
            x0 = i * 42 + (21 if j % 2 else 0); y0 = 70 + j * 42
            l, = ax.plot([x0, x0 + 0.25 * x0 / 10], [y0, y0 + 30], color=GOLD, lw=1.0, alpha=0.55, zorder=5); l.set_clip_path(clip)
    ax.add_patch(Circle((0, 285), 34, fc=BODY2, ec=GOLD, lw=1.6, zorder=6)); ax.text(0, 285, "V", color=GOLD, ha="center", va="center", fontsize=12, fontweight="bold", zorder=7)
    for sz in (1, -1):
        if tip == "pence":                                               # far: badem göz gövdesi + üç pençe bıçağı
            ev = [(sz * 120, 330), (sz * 330, 350), (sz * 560, 400), (sz * 600, 380), (sz * 520, 320), (sz * 300, 300)]
            ax.add_patch(PathPatch(cr_path(ev, gerilim=0.45), fc="#121417", ec="#6c7178", lw=1, zorder=5))
            for k in range(3):
                x0 = sz * (230 + 95 * k)
                ax.plot([x0, x0 + sz * 70], [322 + 10 * k, 362 + 12 * k], color=LED, lw=3.2, zorder=6, solid_capstyle="round")
            ax.add_patch(Ellipse((sz * 450, 350), 70, 34, fc="#dfe6ff", alpha=0.35, zorder=6))
        else:                                                            # aslan gözü: iç kenarı altın çerçeveli göz + bağlayan çizgi
            ev = [(sz * 150, 345), (sz * 380, 380), (sz * 590, 390), (sz * 560, 340), (sz * 350, 315)]
            ax.add_patch(PathPatch(cr_path(ev, gerilim=0.5), fc="#121417", ec=GOLD, lw=1.6, zorder=5))
            ax.add_patch(PathPatch(cr_path([(sz * 180, 348), (sz * 380, 372), (sz * 560, 378), (sz * 380, 360)], gerilim=0.5), fc=LED, ec="none", zorder=6))
    if tip != "pence":
        ax.plot([-150, 150], [348, 348], color=LED, lw=1.4, zorder=6)
    ax.add_patch(Polygon([(-300, -20), (300, -20), (260, 20), (-260, 20)], fc=DARK, zorder=4))     # splitter
    ax.add_patch(FancyBboxPatch((-90, 1000), 180, 105, boxstyle="round,pad=0,rounding_size=14", fc="#2d3136", ec="none", zorder=3))
    ax.add_patch(FancyBboxPatch((-86, 1022), 172, 46, boxstyle="round,pad=0,rounding_size=6", fc="#c46a12", alpha=0.55, ec="none", zorder=4))
    ax.axhline(ZEMIN, color="#3a3d42", lw=1.2)

def arka(ax, tip="yele"):
    g = [(0, 20), (560, 25), (640, 90), (648, 330), (610, 520), (520, 640), (430, 720), (400, 860), (300, 950), (0, 965)]
    ax.add_patch(PathPatch(cr_path(g + [(-z, y) for z, y in reversed(g[1:-1])], gerilim=0.5), fc=BODY, ec="#55595f", lw=1.2, zorder=2))
    ax.add_patch(PathPatch(cr_path([(0, 720), (380, 720), (360, 860), (0, 905), (-360, 860), (-380, 720)], gerilim=0.4), fc=GLASS, zorder=3))   # fastback cam
    ax.add_patch(PathPatch(cr_path([(0, 480), (400, 480), (390, 650), (0, 665), (-390, 650), (-400, 480)], gerilim=0.35), fc=GLASS, zorder=3))   # CR-Z dikey cam
    for sz in (1, -1):
        ax.add_patch(FancyBboxPatch((sz * 505 - 48, ZEMIN), 96, 300, boxstyle="round,pad=0,rounding_size=30", fc="#111214", zorder=1))
        govde = [(sz * 400, 470), (sz * 560, 470), (sz * 640, 560), (sz * 600, 640), (sz * 470, 680), (sz * 405, 640)]
        ax.add_patch(PathPatch(cr_path(govde, gerilim=0.4), fc="#2a0507", ec="#7a1015", lw=1.2, zorder=4))
        if tip == "yele":                                                # yele: dıştan içe yayılan kırmızı dilimler
            for k in range(5):
                a = np.radians(200 - 22 * k) if sz > 0 else np.radians(-20 + 22 * k)
                c = np.array([sz * 520, 570])
                ax.plot([c[0] + 25 * np.cos(a), c[0] + 95 * np.cos(a)], [c[1] + 25 * np.sin(a), c[1] + 95 * np.sin(a)], color=RED, lw=3.2, zorder=5, solid_capstyle="round")
        else:                                                            # pençe: üç eğik kırmızı bıçak
            for k in range(3):
                ax.plot([sz * (430 + 50 * k), sz * (480 + 50 * k)], [500 + 15 * k, 640 + 5 * k], color=RED, lw=3.4, zorder=5, solid_capstyle="round")
    ax.plot([-400, 400], [478, 478], color=RED, lw=1.6, zorder=5)            # cam altını kesintisiz bağlayan ince çizgi
    ax.text(0, 420, "V A C C I N O", color=GOLD, ha="center", fontsize=11, fontweight="bold", zorder=6)
    ax.add_patch(Polygon([(-470, 20), (470, 20), (420, 160), (-420, 160)], fc=DARK, zorder=3))
    for i in range(-3, 4): ax.plot([i * 110, i * 120], [25, 150], color="#26282c", lw=3, zorder=4)
    ax.add_patch(FancyBboxPatch((-90, 965), 180, 105, boxstyle="round,pad=0,rounding_size=14", fc="#2d3136", zorder=3))
    ax.axhline(ZEMIN, color="#3a3d42", lw=1.2)

def cerceve(ax, xl, yl, baslik):
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); ax.set_facecolor(BG)
    ax.set_title(baslik, color="#d8d9dc", fontsize=11, loc="left")

fig = plt.figure(figsize=(18, 11), facecolor=BG)
ax = fig.add_axes([0.02, 0.42, 0.96, 0.53]); yan(ax); cerceve(ax, (-250, 3100), (-260, 1180), "VACCINO GT — yan görünüş (ölçekli · sürücü ve teker gerçek konumda)")
olcu(ax, -105, 2918, -230, "boy ≈ 3020 mm"); olcu(ax, 475, 2475, -205, "dingil 2000"); ax.text(3010, 995, "≈1150", color="#8b8f96", fontsize=8)
ax.text(1060, 455, "kaput: ön aksın 575 mm gerisine kadar (GT oranı)", color="#8b8f96", fontsize=8, rotation=3)
b = fig.add_axes([0.02, 0.02, 0.30, 0.38]); on(b, "pence"); cerceve(b, (-760, 760), (-200, 1130), "Ön — A: pençe far + yele ızgara")
c = fig.add_axes([0.34, 0.02, 0.30, 0.38]); on(c, "goz"); cerceve(c, (-760, 760), (-200, 1130), "Ön — B: aslan gözü far + yele ızgara")
d = fig.add_axes([0.66, 0.02, 0.32, 0.38]); arka(d, "yele"); cerceve(d, (-760, 760), (-200, 1130), "Arka — CR-Z dikey cam + yele stop (A)")
fig.savefig(os.path.join(OUT, "gt_eskiz_v1.png"), dpi=130, facecolor=BG)

fig2 = plt.figure(figsize=(9, 6), facecolor=BG)
e = fig2.add_axes([0.02, 0.02, 0.96, 0.9]); arka(e, "pence"); cerceve(e, (-760, 760), (-200, 1130), "Arka — B: pençe stop")
fig2.savefig(os.path.join(OUT, "gt_arka_B.png"), dpi=130, facecolor=BG)
print("ok")
