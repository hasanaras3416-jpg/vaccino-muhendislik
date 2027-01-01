"""Kaliper braketi düzeni eskizi (TASLAK; kaliper ölçüleri temsili). uv run --with numpy,trimesh,networkx,shapely,matplotlib,scipy,rtree python3 araclar/porya_braket_eskiz.py KLASOR CIKTI.png"""
import sys, numpy as np, trimesh, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon; from scipy.spatial import ConvexHull
import shapely.geometry as sg; from shapely.ops import unary_union
fig, ax = plt.subplots(1, 3, figsize=(20, 7.6), gridspec_kw=dict(width_ratios=[1, 1, .95])); MA, KI, TU, GR = "#9cc3e6", "#c0392b", "#e67e22", "#6b7280"
def zarf(L): q = np.vstack([np.c_[x + r * np.cos(t), y + r * np.sin(t)] for x, y, r in L for t in [np.linspace(0, 6.283, 60)]]); return sg.Polygon(q[ConvexHull(q).vertices])
def ciz(a, g, **k):
    for p in (g.geoms if hasattr(g, "geoms") else [g]):
        from matplotlib.path import Path; from matplotlib.patches import PathPatch
        r = [p.exterior, *p.interiors]; a.add_patch(PathPatch(Path(np.vstack([np.array(c.coords) for c in r]), np.concatenate([[1] + [2] * (len(c.coords) - 2) + [79] for c in r])), **k))
for a, ad, s, ba in ((ax[0], "on", 1, "ÖN porya (tekerden bakış)"), (ax[1], "arka", -1, "ARKA porya (tekerden bakış)")):
    m = trimesh.load(f"{sys.argv[1]}/h2_{ad}.stl"); g = unary_union([sg.Polygon(t[:, :2]).buffer(.01) for t in m.triangles if abs((t[1,0]-t[0,0])*(t[2,1]-t[0,1])-(t[1,1]-t[0,1])*(t[2,0]-t[0,0])) > 1e-3]).simplify(.05)
    a.add_patch(Circle((0, 0), 85, fc="#e5e7eb", ec=GR, lw=1.5, zorder=1)); k = zarf([(s * 72, 0, 23.5), (s * 97, -22, 7), (s * 97, 22, 7)]).union(zarf([(s * 92, 38, 8), (s * 92, -38, 8)]))
    br = zarf([(s * 56, 36, 12), (s * 56, -36, 12), (s * 92, 38, 11), (s * 92, -38, 11)]).difference(zarf([(s * 72, 0, 26), (s * 20, 0, 40)])).difference(unary_union([sg.Point(s * x, y).buffer(r) for x, r in ((56, 4.2), (92, 5.2)) for y in ((36, -36) if x == 56 else (38, -38))]))
    ciz(a, k, fc=KI, ec="k", alpha=.45, lw=1, zorder=2); ciz(a, br, fc=TU, ec="k", lw=1.2, zorder=3); ciz(a, g, fc=MA, ec="#1f3b57", lw=1.2, zorder=4, alpha=.9)
    for y in (36, -36): a.plot(s * 56, y, "k+", ms=12, mew=1.8, zorder=6)
    a.annotate("2 × M8\nsabit delik", (s * 56, 36), (s * 112, 88), ha="center", fontsize=12, arrowprops=dict(arrowstyle="-"), zorder=7); a.annotate("R27 pencere:\npiston buradan geçer", (s * 62, 0), (s * 108, -92), ha="center", fontsize=12, arrowprops=dict(arrowstyle="-"), zorder=7)
    a.plot([s * 56, s * 56], [-36, 36], "k:", lw=.8, zorder=6); a.text(s * 59, -2, "72", fontsize=12, rotation=90, va="center", zorder=7); a.set_title(ba, fontsize=15, weight="bold"); a.set_xlim(-155, 155); a.set_ylim(-140, 165); a.set_aspect("equal"); a.axis("off")
a = ax[2]; R = lambda x, z, w, h, c, **k: a.add_patch(Rectangle((z, x), h, w, fc=c, ec="k", lw=1, **k))          # yatay z (teker sağda), dikey: yarıçap yönü
R(0, -38.7, 85, 4, "#e5e7eb"); R(44, -14, 24, 12, MA); R(0, -21, 44, 43, MA); R(44, -20, 62, 6, TU); R(60, -30.7, 25, 7, "#374151"); R(60, -49, 25, 7, "#374151"); a.add_patch(Rectangle((-63, 60), 20, 44, fc=KI, ec="k", alpha=.45)); a.add_patch(Rectangle((-46, 90), 40, 14, fc=KI, ec="k", alpha=.45)); a.add_patch(Rectangle((-24, 49), 42, 41, fc=KI, ec="k", alpha=.3, zorder=0))
for t, p, q in (("disk Ø170", (-36.7, 20), (-66, 8)), ("disk V13'e göre\n2 mm içeride", (-36.7, 30), (-68, 32)), ("porya", (0, 20), (36, 12)), ("porya kulağı\n(CNC, sabit)", (-4, 56), (38, 44)), ("çelik braket\n(lazer, kalipere göre)", (-17, 104), (10, 124)), ("kaliper", (-54, 100), (-60, 122)), ("balata", (-27, 64), (-66, 66))): a.annotate(t, p, q, fontsize=12, ha="center", arrowprops=dict(arrowstyle="-"), zorder=9)
a.set_title("Yandan kesit, şematik (teker sağda)", fontsize=15, weight="bold"); a.set_xlim(-88, 58); a.set_ylim(-8, 138); a.set_aspect("equal"); a.axis("off")
fig.suptitle("Porya Rev H2: kaliper değişirse yalnız turuncu braket değişir, porya değişmez", fontsize=19, weight="bold", y=1.0); fig.text(.5, .01, "TASLAK. Mavi: porya (gerçek model). Kırmızı ve turuncu: temsili ölçü, kaliper gelince kesinleşir.", ha="center", fontsize=13, color="#374151"); fig.savefig(sys.argv[2], dpi=90, bbox_inches="tight")
