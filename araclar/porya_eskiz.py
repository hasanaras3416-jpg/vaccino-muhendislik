"""Porya Rev H öneri eskizi (2B, onay için): düz gövde + cıvatalı çatallar. Noktalar out/susp_kinematik_v5.json'dan. python3 araclar/porya_eskiz.py"""
import json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle
from scipy.spatial import ConvexHull
H = json.load(open("out/susp_kinematik_v5.json")); G, B, R = "#c9d3de", "#f0a94a", "#c0392b"; e = dict(ec="#1f2933", lw=1.3)
def nok(ad): h = {k: np.array(v, float) for k, v in H[ad]["hardpoint"].items()}; return {k: h[k] - h["WC"] + [0, 0, 13] for k in ("LBJ", "UBJ", "TRo")}
fig, ax = plt.subplots(1, 3, figsize=(17, 8.6), gridspec_kw=dict(width_ratios=[1.12, 1.0, .85])); fig.patch.set_facecolor("white")
def zarf(a, dl, **k):
    p = np.vstack([np.c_[c[0] + r * np.cos(t := np.linspace(0, 2*np.pi, 60)), c[1] + r * np.sin(t)] for c, r in dl]); a.add_patch(Polygon(p[ConvexHull(p).vertices], **k))
def don(p, c, a): a = np.radians(a); return np.array(p) @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) + c
def yaz(a, t, xy, yer, renk="#1f2933", **k): a.annotate(t, xy, yer, fontsize=11, color=renk, arrowprops=dict(arrowstyle="-", color=renk, lw=.9), va="center", **k)
def gorunus(a, ad):
    n = nok(ad); on = ad == "on"; kas = 3.99 if on else 0; s = 1 if on else -1       # s: kaliper yönü
    U, L, T = n["UBJ"], n["LBJ"], n["TRo"]
    for dl in ([((0, 0), 48), ((U[0]*.7, 118), 24)], [((0, 0), 48), ((L[0]*.8, -84), 26)], [((s*20, 0), 38), ((s*66, 31.75), 12), ((s*66, -31.75), 12)]): zarf(a, dl, fc=G, **e)
    zarf(a, [((-s*20, -12), 34), ((T[0] - np.sign(T[0]) * -0 + (34 if T[0] < 0 else -34), T[1]), 22)], fc=G, **e)
    d = np.sign(T[0]); x0 = T[0] - d*34
    for y in (T[1] + 18, T[1] - 18): a.add_patch(Rectangle((min(x0, T[0] + d*12), y - 4), 46, 8, fc=G, **e))
    a.add_patch(Rectangle((min(x0, T[0] + d*13), T[1] - 14), 47, 28, fc="white", ec="none")); a.plot([x0, x0], [T[1]-14, T[1]+14], c="#1f2933", lw=1.3)
    a.plot([T[0]]*2, [T[1]-27, T[1]+27], c=R, lw=1, ls="-.")
    a.add_patch(Circle((0, 0), 46.5, fc=G, ec="none")); a.add_patch(Circle((0, 0), 36, fc="white", **e)); a.add_patch(Circle((0, 0), 33, fc="none", ec="#1f2933", lw=.6))
    for y in (31.75, -31.75): a.add_patch(Circle((s*58, y), 4.2, fc="white", **e))
    for P, yon, ey in ((U, -1, 118), (L, 1, -84)):
        c = P[:2]; a.add_patch(Polygon(don([(-15, 20), (15, 20), (15, -20), (-15, -20)] if yon < 0 else [(-15, 20), (15, 20), (15, -20), (-15, -20)], c, -kas), fc=B, **e))
        a.add_patch(Polygon(don([(-15, 14), (15, 14), (15, -14), (-15, -14)], c, -kas), fc="#fbe3c0", ec="#1f2933", lw=.8))
        f = [(-15, -20), (15, -20), (15, -58), (-15, -58)] if yon < 0 else [(-15, 20), (15, 20), (15, 52), (-15, 52)]
        a.add_patch(Polygon(don(f, c, -kas), fc=B, alpha=.55, **e))
        for v in ((-29, -48) if yon < 0 else (28, 44)): a.add_patch(Circle(don([(0, v)], c, -kas)[0], 4.2, fc="white", **e))
        q = don([(0, -34), (0, 34)], c, -kas); a.plot(q[:, 0], q[:, 1], c=R, lw=1.1, ls="-.")
    a.set_title(("ÖN" if on else "ARKA") + " porya, yandan bakış (sol taraf)", fontsize=13, fontweight="bold"); a.set_aspect("equal"); a.axis("off"); return n
a = ax[0]; n = gorunus(a, "on"); a.set_xlim(-182, 175); a.set_ylim(-160, 215)
yaz(a, "üst çatal: ayrı parça,\n2×M8 ile bağlı", (22, 165), (62, 192)); yaz(a, "alt çatal: aynı fikir", (8, -112), (45, -140)); yaz(a, "rot çatalı gövdeyle bir:\ndüz yarık, tek bağlama", (-105, 5), (-178, 60))
yaz(a, "kaliper kulağı\n2×Ø8,4 / 63,5", (72, 31.75), (98, 72)); yaz(a, "rulman yuvası\nØ72 M7", (-25, 24), (-120, 128)); yaz(a, "kaster 4°: yalnız\ncıvata deliklerini döndürür", (14, 122), (82, 130), R)
a = ax[2]; n = gorunus(a, "arka"); a.set_xlim(-125, 175); a.set_ylim(-160, 215); yaz(a, "toe kolu", (120, -30), (110, -75)); yaz(a, "kaster 0°; çatallar önle aynı\n(arka salıncak ucu da öndeki\ngibi yapılırsa)", (15, 150), (45, 192))
# kesit z–y
a = ax[1]; n = nok("on"); U, L = n["UBJ"], n["LBJ"]; al = 7.15
a.add_patch(Rectangle((-21, -48), 43, 96, fc=G, **e)); a.add_patch(Rectangle((-21, -36), 43, 72, fc="white", **e)); a.add_patch(Rectangle((-21, 48), 26, 92, fc=G, **e)); a.add_patch(Rectangle((6, -110), 16, 62, fc=G, **e))
a.add_patch(Rectangle((-16.5, -36), 33, 72, fc="#e8edf2", ec="#7b8794", lw=.8)); a.text(0, 0, "rulman", ha="center", va="center", fontsize=10, color="#52606d")
a.add_patch(Rectangle((-37.5, -88.9), 4.8, 177.8, fc="#e6b8b0", ec=R, lw=.8)); a.text(-41, -60, "fren diski", rotation=90, ha="right", va="center", fontsize=10, color=R)
def catal(P, yon):
    c = np.array([P[2], P[1]]); r = lambda p: don(p, c, al)
    zd = -21 if yon < 0 else 6; d1, d0 = (15, 13), (-15, -13)
    for s in (1, -1): a.add_patch(Polygon(r([(-15, s*14), (22, s*14), (22, s*20), (-15, s*20)]), fc=B, **e))
    a.add_patch(Polygon(r([(15, -20), (22, -20), (22, 20), (15, 20)]), fc=B, **e))
    if yon < 0: p = np.vstack([r([(3, -20), (22, -20), (22, 0)]), [(-21, 140), (-21, 88), (-31, 88)]]); p = p[ConvexHull(p).vertices]
    else: p = np.vstack([r([(15, 20), (15, -20)]), [(6, -110), (6, -50), (-4, -50)], r([(8, 20)])]); p = p[ConvexHull(p).vertices]
    a.add_patch(Polygon(p, fc=B, **e))
    for s in (1, -1): a.add_patch(Polygon(r([(-15, s*14), (15, s*14), (15, s*20), (-15, s*20)]), fc=B, **e))
    a.add_patch(Polygon(r([(-13.5, -10), (13.5, -10), (13.5, 10), (-13.5, 10)]), fc="#d6eaf8", ec="#2e6da4", lw=1)); q = r([(0, -36), (0, 36)]); a.plot(q[:, 0], q[:, 1], c=R, lw=1.1, ls="-.")
catal(U, -1); catal(L, 1)
q = lambda P, t: (P[2] - np.sin(np.radians(al)) * t, P[1] + np.cos(np.radians(al)) * t)
for y in (96, 122): a.plot([-46, 14], [y, y], c="#1f2933", lw=2.4)
for y in (-60, -74): a.plot([-10, 32], [y, y], c="#1f2933", lw=2.4)
yaz(a, "KPI 7,15° çatalın yan\nprofilinde: tek bağlama", (-50, 176), (0, 192), R); yaz(a, "salıncak ucu\n(GE 10 E yuvası)", (-60, 150), (-112, 118), "#2e6da4"); yaz(a, "takılıp sökülür;\naltına pul ile\nkamber ayarı", (-22, 110), (30, 118)); yaz(a, "2×M8", (30, -67), (50, -82))
a.set_xlim(-115, 95); a.set_ylim(-160, 215); a.set_aspect("equal"); a.axis("off"); a.set_title("ÖN porya, kesit (sol: aracın içi, sağ: teker)", fontsize=13, fontweight="bold")
fig.suptitle("Porya Rev H önerisi: gri = 7075 düz gövde, turuncu = cıvatalı çatal (dört köşede aynı biçim)", fontsize=15, fontweight="bold", y=.98); fig.tight_layout(rect=(0, 0, 1, .96)); fig.savefig("rapor/porya_revH_eskiz.png", dpi=130)
