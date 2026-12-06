"""Vaccino GT — arka tasarım eskizi v4 (ölçekli, v6 gövde ölçüleri: genişlik ≈1220, iz 1080, tavan 952).
Ekipten gelen referans yönü: gövdeden doğan ducktail + ducktail altında tam genişlik ince ışık bandı + altta plaka,
kanatçıklı difüzör, arka yüzde kırmızı acil durdurma butonu (Robotaksi). 3 varyant: arkadan + yandan kuyruk profili.
Koordinat: arkadan görünüş u = Z (sağ-sol, mm), v = Y (yukarı, zemin −164); yan görünüş X geri, Y yukarı."""
import numpy as np, matplotlib, os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, PathPatch, Rectangle, Ellipse
from matplotlib.path import Path
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cikti"); os.makedirs(OUT, exist_ok=True)
BG, BODY, BODY_HI, BODY_LO, GLASS, GOLD, RED, RED_HI, DARK = "#0e0f12", "#3b3f46", "#555a62", "#2a2d32", "#1b2834", "#cbb98b", "#c1121f", "#ff4d4d", "#070708"
ZEMIN = -164.0

def cr(pts, kapali=True, g=0.5):
    P = np.asarray(pts, float)
    P = np.vstack([P[-1], P, P[0], P[1]]) if kapali else np.vstack([P[0], P, P[-1]])
    v = [tuple(P[1])]; c = [Path.MOVETO]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        v += [tuple(p1 + (p2 - p0) * g / 3), tuple(p2 - (p3 - p1) * g / 3), tuple(p2)]; c += [Path.CURVE4] * 3
    if kapali: v.append(v[0]); c.append(Path.CLOSEPOLY)
    return Path(v, c)

def ayna(pts):  # sağ yarı noktalarından simetrik kapalı çevre (u>0 yarısı yukarıdan aşağı verilir)
    return list(pts) + [(-u, v) for u, v in reversed(pts)]

def patch(ax, pts, fc, ec="none", lw=1.0, z=2, g=0.5, kapali=True, alpha=1.0):
    ax.add_patch(PathPatch(cr(pts, kapali, g), fc=fc if kapali else "none", ec=ec, lw=lw, zorder=z, alpha=alpha))

# ---------------------------------------------------------------- ARKADAN GÖRÜNÜŞ
def arka(ax, V):
    lip = V["dudak_y"]; bant = V["bant_y"]
    # tekerler (gövdenin altından ve yanından görünen kısım)
    for s in (1, -1):
        ax.add_patch(Rectangle((s * 540 - 47, ZEMIN), 94, 420, fc="#111214", ec="#25272b", lw=1, zorder=1))
    # gövde silueti: geniş kalça omuzları (±608, y≈380) → üstte daralan bagaj kapağı, altta içe dönen kuyruk (tumblehome)
    sil = ayna([(0, lip + 16), (250, lip + 14), (420, lip + 2), (520, lip - 30), (585, 520), (608, 400), (604, 300),
                (580, 180), (548, 60), (505, -30), (420, -62), (0, -66)])
    patch(ax, sil, BODY, "#5d626a", 1.2, z=2, g=0.5)
    # kalça omuzlarında ışık (gövde hacmi), alt yarıda gölge
    for s_ in (1, -1):
        patch(ax, [(s_ * 470, 560), (s_ * 560, 500), (s_ * 600, 400), (s_ * 585, 330), (s_ * 545, 420), (s_ * 480, 520)], BODY_HI, z=2.2, g=0.5, alpha=0.7)
    patch(ax, ayna([(0, 230), (450, 225), (570, 190), (548, 60), (505, -30), (420, -62), (0, -66)]), BODY_LO, z=2.1, g=0.5, alpha=0.8)
    # cam evi (fastback camı arkadan): kalça omuzlarının içinden yükselir
    patch(ax, ayna([(0, 952), (230, 948), (325, 925), (415, 790), (455, lip + 10), (0, lip + 10)]), BODY, "#5d626a", 1, z=1.5, g=0.4)
    patch(ax, ayna([(0, 920), (240, 914), (312, 892), (392, 780), (405, lip + 36), (0, lip + 36)]), GLASS, "#0b1118", 1, z=1.6, g=0.4)
    ax.add_patch(Rectangle((-50, 952), 100, 12, fc="#16181b", zorder=1.6)); ax.add_patch(Rectangle((-48, 964), 96, 75, fc="#202328", zorder=1.6))
    ax.add_patch(Rectangle((-50, 990), 100, 14, fc="#e2541f", zorder=1.7))                               # LiDAR + otonom lamba
    # ducktail: bagaj kapağı kuyrukta kalkar → üst yüzde ışık, dudak altında gölge şeridi
    patch(ax, ayna([(0, lip + 16), (250, lip + 14), (420, lip + 2), (430, lip - 8), (250, lip + 2), (0, lip + 4)]), BODY_HI, z=3, g=0.4)
    patch(ax, ayna([(0, lip - 2), (250, lip - 4), (430, lip - 12), (500, lip - 34), (260, lip - 22), (0, lip - 20)]), BODY_LO, z=3, g=0.4)
    # ışık bandı
    bw, bh = V["bant_w"], V["bant_h"]
    if V["bant"] == "tam":
        patch(ax, ayna([(0, bant + bh / 2), (bw - 30, bant + bh / 2 + V.get("uc_egim", 0)), (bw, bant + V.get("uc_egim", 0) / 2),
                        (bw - 30, bant - bh / 2), (0, bant - bh / 2)]), RED, z=4, g=0.25)
        ax.plot([-bw + 40, bw - 40], [bant + 1, bant + 1], color=RED_HI, lw=1.2, zorder=5)
    elif V["bant"] == "kesik":
        for s in (1, -1):
            patch(ax, [(s * 70, bant + bh / 2), (s * (bw - 30), bant + bh / 2 + 4), (s * bw, bant), (s * (bw - 30), bant - bh / 2), (s * 70, bant - bh / 2)], RED, z=4, g=0.25)
            ax.plot([s * 80, s * (bw - 40)], [bant + 1, bant + 1], color=RED_HI, lw=1.2, zorder=5)
        ax.add_patch(Ellipse((0, bant), 110, 34, fc="#111", ec=GOLD, lw=1.5, zorder=5))
        ax.text(0, bant - 1, "V", color=GOLD, ha="center", va="center", fontsize=8, fontweight="bold", zorder=6)
    if V.get("pence"):
        for s in (1, -1):
            for k in range(3):
                u0 = s * (bw - 30 - 34 * k)
                ax.add_patch(PathPatch(cr([(u0, bant - bh / 2 - 6), (u0 - s * 10, bant - bh / 2 - 6), (u0 - s * 34, bant - bh / 2 - 46), (u0 - s * 24, bant - bh / 2 - 46)], g=0.1), fc=RED, ec="none", zorder=4))
    # yazı / amblem
    if V.get("yazi"):
        ax.text(0, bant - 52, "V A C C I N O", color=GOLD, ha="center", va="center", fontsize=7.5, fontweight="bold", zorder=5)
    # alt bölge: plaka nişi, acil durdurma butonu, valans, difüzör
    py = V["plaka_y"]
    ax.add_patch(Rectangle((-285, py - 70), 570, 150, fc="#121316", ec="#2b2e33", lw=1, zorder=4))
    ax.add_patch(Rectangle((-260, py - 55), 520, 110, fc="#c9ccd2", ec="#888", lw=0.8, zorder=5))
    ax.text(0, py, "OİB VACCİNO", color="#33373d", ha="center", va="center", fontsize=6, zorder=6)
    bx = V["buton"]
    ax.add_patch(Circle(bx, 30, fc="#7a0c10", zorder=5)); ax.add_patch(Circle(bx, 22, fc=RED, ec=RED_HI, lw=0.8, zorder=6))
    patch(ax, ayna([(0, 120), (380, 122), (530, 108), (548, 60), (505, -30), (420, -62), (0, -66)]), "#16171a", z=3, g=0.3)   # valans
    for u in (-300, -150, 0, 150, 300):                                                                      # difüzör kanatçıkları
        ax.add_patch(PathPatch(cr([(u - 5, 70), (u + 5, 70), (u + 7, -64), (u - 7, -64)], g=0.05), fc="#2c2f34", ec="none", zorder=4))
    for s in (1, -1):
        ax.add_patch(Rectangle((s * 455 - 6, 20), 12, 70, fc="#6a0a0e", zorder=4))                           # yan reflektörler
    ax.set_xlim(-760, 760); ax.set_ylim(-190, 1060); ax.set_aspect("equal"); ax.axis("off")

# ---------------------------------------------------------------- YANDAN KUYRUK PROFİLİ (x 2200…3100)
def yan(ax, V):
    lip = V["dudak_y"]; xk = V["kuyruk_x"]; kick = V["kick"]; by = V["bant_y"]
    # tavan → fastback → kuyrukta kalkan ducktail ucu; arka yüz bant altında içe döner (undercut), tampon yuvarlanır
    ust = [(2100, 942), (2300, 912), (2520, 848), (2720, 770), (2870, lip + 24), (xk - 60, lip + 14), (xk - 10, lip + kick)]
    arka = [(xk + 6, lip + kick - 6), (xk + 4, lip - 18), (xk - 6, by - 30), (xk - 4, 420), (xk + 6, 260), (xk + 4, 140),
            (xk - 20, 40), (xk - 70, -45), (2780, -62)]
    alt = [(2820, -62), (2475 + 330, -60), (2140, -55), (2100, 300)]
    patch(ax, ust + arka + alt, BODY, "#5d626a", 1.2, z=2, g=0.45)
    # arka çamurluk kası (yanda ışık)
    patch(ax, [(2200, 560), (2475, 600), (2800, 590), (2950, 540), (2800, 520), (2475, 540), (2220, 500)], BODY_HI, z=2.2, g=0.5, alpha=0.6)
    patch(ax, [(2110, 930), (2300, 900), (2520, 838), (2710, 762), (2840, lip + 30), (2700, 722), (2400, 690), (2120, 680)], GLASS, "#0b1118", 1, z=3, g=0.45)
    ax.add_patch(Circle((2475, 115), 335, fc=DARK, ec="#4a4e55", lw=2, zorder=3))
    ax.add_patch(Circle((2475, 115), 279, fc="#111214", ec="#2c2f34", lw=1.2, zorder=4))
    ax.add_patch(Circle((2475, 115), 214, fc="#1a1c20", ec=GOLD, lw=1.2, zorder=5))
    patch(ax, [(xk - 90, by + 7), (xk + 4, by + 5), (xk + 2, by - 7), (xk - 80, by - 8)], RED, z=5, g=0.2)       # bandın yana dönüşü
    patch(ax, [(xk - 40, 120), (xk - 18, 118), (xk - 30, -40), (xk - 70, -42)], "#16171a", z=4, g=0.3)          # valans yanı
    ax.plot([2100, 3150], [ZEMIN, ZEMIN], color="#2a2c30", lw=1)
    ax.set_xlim(2080, 3160); ax.set_ylim(-190, 1060); ax.set_aspect("equal"); ax.axis("off")

V = {
    "A": dict(ad="A · Gövdeden doğan ducktail + tam genişlik ince bant", dudak_y=700, bant_y=665, bant="tam", bant_w=560, bant_h=16, uc_egim=6,
              plaka_y=245, buton=(400, 400), kuyruk_x=3030, kick=24, yazi=False),
    "B": dict(ad="B · Ducktail + bant uçlarında pençe (ön far imzası ile aynı dil)", dudak_y=700, bant_y=665, bant="tam", bant_w=560, bant_h=14, uc_egim=0,
              plaka_y=245, buton=(400, 400), kuyruk_x=3030, kick=24, pence=True, yazi=True),
    "C": dict(ad="C · Daha belirgin ducktail + ortası amblemle bölünen bant", dudak_y=715, bant_y=670, bant="kesik", bant_w=575, bant_h=20,
              plaka_y=245, buton=(-400, 400), kuyruk_x=3040, kick=44, yazi=True),
}
fig = plt.figure(figsize=(21, 15), facecolor=BG)
for i, (k, v) in enumerate(V.items()):
    a1 = fig.add_axes([0.01 + i * 0.33, 0.40, 0.32, 0.52]); a1.set_facecolor(BG); arka(a1, v)
    a2 = fig.add_axes([0.03 + i * 0.33, 0.04, 0.28, 0.33]); a2.set_facecolor(BG); yan(a2, v)
    fig.text(0.17 + i * 0.33, 0.945, v["ad"], color="#e8e8ea", ha="center", fontsize=12, fontweight="bold")
    fig.text(0.17 + i * 0.33, 0.385, "yandan kuyruk profili", color="#8a8f96", ha="center", fontsize=9)
fig.text(0.5, 0.985, "Vaccino GT — arka tasarım varyantları (ölçekli eskiz, v6 gövde: genişlik ≈1220 mm)", color="#cbb98b", ha="center", va="top", fontsize=15, fontweight="bold")
fig.savefig(os.path.join(OUT, "gt_arka_v4_varyantlar.png"), dpi=110, facecolor=BG)
print("yazıldı")
