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
YAN = [(-110, 140), (-100, 245), (-60, 305), (60, 360), (300, 405), (560, 440), (820, 478), (980, 515),
       (1180, 640), (1420, 810), (1650, 920), (1900, 952), (2150, 935), (2450, 860), (2750, 750), (2960, 680),
       (3000, 665), (3012, 580), (3012, 420), (2998, 250), (2970, 115), (2910, -5), (2700, -28), (2475, -28),
       (1400, -30), (475, -28), (120, -20), (-40, 10), (-95, 55)]
def yan(ax, isik="pence"):
    ax.add_patch(PathPatch(cr_path(YAN, gerilim=0.55), fc=BODY, ec="#55595f", lw=1.2, zorder=2))
    # cam evi: ön cam + yan cam + fastback cam, CR-Z ikinci (dikey) cam kuyrukta
    cam = [(1000, 528), (1200, 655), (1430, 815), (1660, 908), (1900, 935), (2140, 918), (2420, 848), (2700, 748),
           (2660, 690), (2300, 640), (1900, 605), (1500, 580), (1150, 560)]
    ax.add_patch(PathPatch(cr_path(cam, gerilim=0.5), fc=GLASS, ec="#0a0f14", lw=1, zorder=3))
    ax.add_patch(PathPatch(cr_path([(2930, 690), (2985, 672), (2975, 660), (2925, 676)], gerilim=0.3), fc=DARK, ec="none", zorder=4))   # kuyruk spoiler dudağı
    ax.plot([1880, 1900], [605, 935], color=BODY, lw=7, zorder=3, solid_capstyle="round")     # B direği (gövde rengi)
    # kapı derzi ve kol
    ax.add_patch(PathPatch(cr_path([(1160, 150), (1160, 545), (1230, 660), (1890, 935), (1900, 605), (2080, 595), (2095, 150)], kapali=False, gerilim=0.3), fc="none", ec="#1b1d21", lw=1.3, zorder=3))
    ax.plot([1690, 1780], [505, 505], color=GOLD, lw=2.2, zorder=4, solid_capstyle="round")
    # karakter çizgisi: ön çamurluktan geriye omuz kası, arka çamurluk üstünde kabarır
    ax.add_patch(PathPatch(cr_path([(330, 470), (800, 478), (1500, 500), (2150, 535), (2475, 585), (2880, 615)], kapali=False), fc="none", ec="#5e636b", lw=1.6, zorder=3))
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
    ax.add_patch(PathPatch(cr_path([(2940, 560), (3005, 570), (3010, 520), (2950, 512)], gerilim=0.4), fc="#3a0608", ec=RED, lw=1.2, zorder=4))
    ax.plot([2950, 3002], [540, 548], color=RED, lw=2.2, zorder=5)
    # alt ızgara girişi ve difüzör
    ax.add_patch(PathPatch(cr_path([(-85, 70), (-60, 200), (40, 190), (60, 60)], gerilim=0.3), fc=DARK, ec="none", zorder=3))
    ax.add_patch(Polygon([(2850, -25), (3000, 20), (3000, 140), (2920, 90)], fc=DARK, zorder=3))
    # sensör tacı
    ax.add_patch(PathPatch(cr_path([(1600, 925), (1680, 958), (1800, 965), (1850, 945)], gerilim=0.5), fc="#1b1d21", ec="none", zorder=3))
    ax.add_patch(FancyBboxPatch((1690, 960), 100, 110, boxstyle="round,pad=0,rounding_size=12", fc="#2d3136", ec="none", zorder=3))
    ax.add_patch(FancyBboxPatch((1694, 983), 92, 50, boxstyle="round,pad=0,rounding_size=4", fc="#c46a12", alpha=0.55, ec="none", zorder=4))
    # ayna kamera
    ax.add_patch(PathPatch(cr_path([(1110, 610), (1195, 625), (1210, 660), (1130, 660)], gerilim=0.3), fc=BODY2, zorder=5))
    # sürücü (ölçek referansı, kesik çizgi)
    from matplotlib.patches import Circle as C2
    ax.add_patch(C2((1888, 702), 130, fc="none", ec="#8b8f96", lw=0.8, ls="--", zorder=6))
    ax.plot([1508, 1858, 1888], [130, 510, 600], color="#8b8f96", lw=0.8, ls="--", zorder=6)
    ax.plot([1508, 1168, 728], [130, 240, 110], color="#8b8f96", lw=0.8, ls="--", zorder=6)
    sase = dict(color="#7fb3ff", lw=1.1, ls=(0, (6, 4)), zorder=7)
    ax.plot([1150, 1200, 1430, 1650], [0, 600, 770, 860], **sase)            # ön halka: A direğini izler
    ax.plot([2150, 2150, 2050, 1880], [0, 620, 850, 885], **sase)            # ana halka: sürücünün arkasında, yuvarlak
    ax.plot([1650, 1880], [860, 885], **sase)                               # çatı rayı
    ax.plot([2150, 2700, 2900], [850, 700, 560], **sase)                    # arka destek: tavan inişini izler
    ax.text(1290, 860, "şase v4 önerisi", color="#7fb3ff", fontsize=8)
    ax.axhline(ZEMIN, color="#3a3d42", lw=1.2)

def olcu(ax, x0, x1, y, t, renk="#8b8f96"):
    ax.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", color=renk, lw=0.8))
    ax.text((x0 + x1) / 2, y + 18, t, color=renk, ha="center", fontsize=8)

# ---------------- ÖN / ARKA GÖRÜNÜŞ (Z yatay, Y dikey)
def govde_on():
    yar = [(0, -30), (560, -25), (640, 60), (650, 300), (640, 440), (600, 510), (540, 545), (500, 700), (455, 880), (360, 940), (0, 952)]
    return yar + [(-z, y) for z, y in reversed(yar[1:-1])]

def on(ax, tip="pence"):
    ax.add_patch(PathPatch(cr_path(govde_on(), gerilim=0.5), fc=BODY, ec="#55595f", lw=1.2, zorder=2))
    ax.add_patch(PathPatch(cr_path([(0, 560), (500, 560), (480, 720), (440, 880), (0, 920), (-440, 880), (-480, 720), (-500, 560)], gerilim=0.45), fc=GLASS, ec="none", zorder=3))
    for sz in (1, -1):
        ax.add_patch(FancyBboxPatch((sz * 505 - 48, ZEMIN), 96, 300, boxstyle="round,pad=0,rounding_size=30", fc="#111214", ec="none", zorder=1))
    # ana ızgara: geniş, altıgen/trapez, ince altın çerçeve, örgü doku (XE esinli oran; Vaccino yele dokusu)
    iz = [(-300, 330), (300, 330), (380, 270), (400, 140), (330, 60), (-330, 60), (-400, 140), (-380, 270)]
    ax.add_patch(Polygon(iz, closed=True, fc=DARK, ec=GOLD, lw=1.8, zorder=4, joinstyle="round"))
    clip = Polygon(iz, closed=True, transform=ax.transData)
    for i in range(-14, 15):
        for j in range(8):
            x0 = i * 30 + (15 if j % 2 else 0); y0 = 72 + j * 32
            l = Polygon([(x0, y0), (x0 + 11, y0 + 9), (x0, y0 + 18), (x0 - 11, y0 + 9)], closed=True, fc="none", ec="#4b4f56", lw=0.8, zorder=5)
            l.set_clip_path(clip); ax.add_patch(l)
    ax.add_patch(Circle((0, 255), 30, fc=BODY2, ec=GOLD, lw=1.6, zorder=6)); ax.text(0, 255, "V", color=GOLD, ha="center", va="center", fontsize=11, fontweight="bold", zorder=7)
    for sz in (1, -1):
        # dış hava girişleri (dikey, köşelerde) — XE esinli
        ax.add_patch(Polygon([(sz * 440, 40), (sz * 600, 50), (sz * 620, 200), (sz * 470, 150)], closed=True, fc=DARK, ec="#5e636b", lw=1, zorder=4))
        ax.plot([sz * 450, sz * 610], [95, 110], color="#3a3d42", lw=1.2, zorder=5); ax.plot([sz * 460, sz * 615], [125, 150], color="#3a3d42", lw=1.2, zorder=5)
        # far: ince, dışa ve yukarı doğru çamurluğa sarılan; içinde pençe J imzası
        ev = [(sz * 330, 360), (sz * 470, 375), (sz * 610, 420), (sz * 640, 400), (sz * 600, 350), (sz * 420, 335)]
        ax.add_patch(PathPatch(cr_path(ev, gerilim=0.45), fc="#121417", ec="#6c7178", lw=1, zorder=5))
        ax.plot([sz * 345, sz * 600], [352, 404], color=LED, lw=2.0, zorder=6, solid_capstyle="round")      # üst kaş
        for k in range(3):
            x0 = sz * (450 + 55 * k)
            ax.plot([x0, x0 + sz * 35], [345 + 9 * k, 385 + 10 * k], color=LED, lw=2.8, zorder=6, solid_capstyle="round")
        ax.plot([sz * 610, sz * 625, sz * 600], [415, 340, 300], color=LED, lw=2.2, zorder=6, solid_capstyle="round")  # J kuyruğu (yan çerçeve)
    ax.add_patch(Polygon([(-420, -20), (420, -20), (380, 20), (-380, 20)], fc=DARK, zorder=4))
    ax.add_patch(FancyBboxPatch((-90, 952), 180, 105, boxstyle="round,pad=0,rounding_size=14", fc="#2d3136", ec="none", zorder=3))
    ax.add_patch(FancyBboxPatch((-86, 974), 172, 46, boxstyle="round,pad=0,rounding_size=6", fc="#c46a12", alpha=0.55, ec="none", zorder=4))
    ax.axhline(ZEMIN, color="#3a3d42", lw=1.2)

def arka(ax, tip="pence"):
    g = [(0, 20), (560, 25), (640, 90), (648, 330), (620, 500), (560, 560), (500, 700), (455, 860), (360, 925), (0, 935)]
    ax.add_patch(PathPatch(cr_path(g + [(-z, y) for z, y in reversed(g[1:-1])], gerilim=0.5), fc=BODY, ec="#55595f", lw=1.2, zorder=2))
    ax.add_patch(PathPatch(cr_path([(0, 700), (440, 700), (410, 850), (0, 895), (-410, 850), (-440, 700)], gerilim=0.4), fc=GLASS, zorder=3))
    ax.add_patch(PathPatch(cr_path([(0, 655), (470, 650), (480, 672), (0, 684), (-480, 672), (-470, 650)], gerilim=0.35), fc=DARK, zorder=4))   # spoiler dudağı
    ax.add_patch(PathPatch(cr_path([(0, 520), (380, 525), (430, 600), (0, 618), (-430, 600), (-380, 525)], gerilim=0.35), fc=BODY2, ec="#55595f", lw=0.8, zorder=3))   # bagaj kapağı içbükey paneli
    for sz in (1, -1):
        ax.add_patch(FancyBboxPatch((sz * 505 - 48, ZEMIN), 96, 300, boxstyle="round,pad=0,rounding_size=30", fc="#111214", zorder=1))
        # küçük, içe gömülü stop: koyu çerçeveli cep içinde ince lamba + pençe
        cep = [(sz * 300, 440), (sz * 520, 450), (sz * 540, 495), (sz * 310, 492)]
        ax.add_patch(Polygon(cep, closed=True, fc="#0a0b0c", ec="#45484e", lw=1, zorder=4))
        ax.add_patch(Polygon([(sz * 320, 452), (sz * 510, 460), (sz * 522, 485), (sz * 325, 482)], closed=True, fc="#2a0507", ec=RED, lw=1, zorder=5))
        for k in range(3):
            ax.plot([sz * (420 + 30 * k), sz * (440 + 30 * k)], [458, 482], color=RED, lw=2.4, zorder=6, solid_capstyle="round")
    ax.plot([-300, 300], [470, 470], color="#6a0c10", lw=1.4, zorder=5)
    ax.text(0, 395, "V A C C I N O", color=GOLD, ha="center", fontsize=11, fontweight="bold", zorder=6)
    ax.add_patch(Polygon([(-470, 20), (470, 20), (420, 160), (-420, 160)], fc=DARK, zorder=3))
    for i in range(-3, 4): ax.plot([i * 110, i * 120], [25, 150], color="#26282c", lw=3, zorder=4)
    ax.add_patch(FancyBboxPatch((-90, 935), 180, 105, boxstyle="round,pad=0,rounding_size=14", fc="#2d3136", zorder=3))
    ax.axhline(ZEMIN, color="#3a3d42", lw=1.2)

def cerceve(ax, xl, yl, baslik):
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); ax.set_facecolor(BG)
    ax.set_title(baslik, color="#d8d9dc", fontsize=11, loc="left")

fig = plt.figure(figsize=(18, 11), facecolor=BG)
ax = fig.add_axes([0.02, 0.42, 0.96, 0.53]); yan(ax); cerceve(ax, (-250, 3200), (-260, 1150), "VACCINO GT v3 — yan görünüş (kaput çizgisi cama akar, tavan alçak, kuyruk +95 mm)")
olcu(ax, -110, 3012, -230, "boy ≈ 3120 mm"); olcu(ax, 475, 2475, -205, "dingil 2000")
b = fig.add_axes([0.02, 0.02, 0.46, 0.38]); on(b); cerceve(b, (-780, 780), (-200, 1100), "Ön — pençe far (dışa alındı) + geniş örgü ızgara + köşe hava girişleri")
d = fig.add_axes([0.52, 0.02, 0.46, 0.38]); arka(d); cerceve(d, (-780, 780), (-200, 1100), "Arka — tek fastback cam + kesik kuyruk, küçük gömülü pençe stoplar")
fig.savefig(os.path.join(OUT, "gt_eskiz_v3.png"), dpi=130, facecolor=BG)
print("ok")
