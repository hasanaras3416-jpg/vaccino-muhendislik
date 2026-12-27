"""Etek eskizi ölçüleri: çerçeveyle açıklık, genişlik, yerden yükseklik, arka lastik. python3 araclar/v13_etek_olcu.py kabuk.npz cikti.png"""
import sys, json, numpy as np; sys.path.insert(0, "src"); import kabuk_etek as E
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle, Circle, Polygon
def uz(P, q): a, b = P[:-1], P[1:]; d = b - a; t = np.clip(((q - a) * d).sum(1) / (d * d).sum(1), 0, 1); return np.linalg.norm(a + t[:, None] * d - q, axis=1).min()
K = np.load(sys.argv[1])
def kes(x):
    out = []
    for T in (K[k] for k in K.files):
        d = T[:, :, 0] - x; s = d > 0; m = s.any(1) & ~s.all(1)
        for t, dd in zip(T[m], d[m]):
            q = [t[i] + (t[j] - t[i]) * dd[i] / (dd[i] - dd[j]) for i, j in ((0, 1), (1, 2), (2, 0)) if (dd[i] > 0) != (dd[j] > 0)]
            if len(q) == 2: out.append([(q[0][2], q[0][1]), (q[1][2], q[1][1])])
    return out
son = {}
for x in (1030, 1060, 1090, 1120, 1144, 1300, 1650, 2000, 2125):
    P = E.kesit(float(E.gen(x))); c = float(E.cerceve_dis(x)); son[x] = round(min(uz(P, np.array([c, y])) for y in (-25, 0, 25)) - E.KAL, 1)
xx = np.linspace(E.X0, E.X1, 400); pl = np.c_[xx, E.gen(xx)]
son["planda_arka_kose"] = round(uz(np.vstack([pl, [E.X1, 500]]), np.array([2165.0, 615.0])) - E.KAL, 1)
r = 279.0; son["arka_lastik_etek_statik"] = round(2475 - r - E.X1, 1); son["genislik"] = 2 * E.W; son["yerden"] = E.ALT + 164
al = lambda f, n=400: np.trapezoid(f, dx=1)
P = E.kesit(E.W); son["on_alan_artisi_m2"] = round(2 * float(np.trapezoid(np.maximum(P[2:, 0] - 555, 0), P[2:, 1])) / 1e6, 4)
print(json.dumps(son, ensure_ascii=False, indent=0)); json.dump({str(k): v for k, v in son.items()}, open("out/v13/etek_olcu.json", "w"), indent=1, ensure_ascii=False)
f = plt.figure(figsize=(16, 9.6)); f.suptitle("V13 kabuk: 1230 mm çerçeve için yan etek (geniş marşpiyel) eskizi", weight="bold", size=14)
def onden(ax, genis):
    for s in kes(1650.3): ax.plot(*zip(*s), c="#9aa3ad", lw=1.2)
    for sg in (1, -1):
        ax.plot(P[:, 0] * sg, P[:, 1], c="#d2691e", lw=2.4); ax.add_patch(Rectangle((sg * 600 - 15, -25), 30, 50, fc="#bcd3ea", ec="k", lw=.8))
    ax.add_patch(Rectangle((-585, -15), 1170, 30, fc="#e8eef5", ec="gray", lw=.4)); ax.axhline(-164, c="k", lw=1); ax.set_aspect("equal")
ax = f.add_axes([.04, .47, .45, .45]); onden(ax, 1); [ax.axvline(s * 650, c="r", ls=":", lw=1) for s in (1, -1)]; ax.set_title("Önden kesit, x 1650 (sürücü hizası). Gri: V12 kabuğu, turuncu: yeni etek, mavi: 30×50 çerçeve, kırmızı: 1300 sınırı", size=8.5)
ax = f.add_axes([.53, .47, .45, .45]); onden(ax, 0); ax.set_xlim(500, 670); ax.set_ylim(-70, 130); ax.axvline(650, c="r", ls=":"); ax.axhline(100, c="g", ls="--", lw=.8); ax.text(503, 103, "kapı alt kenarı y 100", color="g", size=8)
i = E.kesit(E.W); ax.annotate(f"en dar ≈{str(son[1650]).replace('.', ',')} mm", (619, -30), (520, -60), arrowprops=dict(arrowstyle="->"), size=9); ax.text(646, 60, f"dış {E.W:.0f}\n(toplam {2*E.W:.0f})", size=8, ha="right", rotation=0, color="#a34a10"); ax.set_title("Köşe büyütme", size=9)
ax = f.add_axes([.04, .06, .94, .34]); ax.plot(pl[:, 0], pl[:, 1], c="#d2691e", lw=2.4); ax.plot([E.X1, E.X1], [500, pl[-1, 1]], c="#d2691e", lw=2.4)
ax.add_patch(Polygon([(700, 235), (775.9, 235), (1155.9, 585), (2135, 585), (2135, 235), (2300, 235), (2300, 265), (2165, 265), (2165, 615), (1144.1, 615), (764.1, 265), (700, 265)], fc="#bcd3ea", ec="k", lw=.7))
g = [(x, max([max(a[0], b[0]) for a, b in kes(x) if min(a[1], b[1]) < 0 < max(a[1], b[1])] or [np.nan])) for x in np.arange(760.3, 2190, 40)]; ax.plot(*zip(*g), c="#9aa3ad", lw=1.6)
for xc in (475, 2475): ax.add_patch(Rectangle((xc - r, 492), 2 * r, 96, fc="#444", alpha=.35))
ax.axhline(650, c="r", ls=":"); ax.set_xlim(690, 2420); ax.set_ylim(420, 670); ax.set_aspect("equal"); ax.set_title("Üstten, sol yan (y 0). Etek önde çerçevenin genişlemesini izler, arkada tekerin önünde R50 ile kapanır", size=9)
f.savefig(sys.argv[2], dpi=100)
