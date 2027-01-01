"""Ø220 disk için göbek düzeni eskizi (ön sol köşe): şimdiki iç disk ↔ öneri dış disk. Gerçek V13 ağından kesit + öneri çizgileri.
uv run --with numpy,trimesh,shapely,matplotlib,networkx,scipy,rtree python3 araclar/gobek_dis_disk_eskiz.py T.npz CIKTI.png
Öneri ölçüleri ESKİZ: disk z 566–570, flanş Ø150 z 570–587, kaliper zarfı fotoğraftan tahmin (dışa 21–28, içe ~55)."""
import sys, numpy as np, trimesh, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Patch; from shapely.geometry import Polygon as SP
Z = np.load(sys.argv[1]); X0, Y0 = 475.0, 115.0
R = [("salincak", "#d9443a", "Salıncak"), ("porya_", "#8db8e6", "Porya"), ("rulman", "#d8b45a", "Rulman"), ("gobek_flansi", "#9aa3af", "Göbek flanşı"), ("disk_tasiyici", "#7fbf8f", "Disk taşıyıcı"), ("fren_diski", "#20262e", "Fren diski"), ("kaliper", "#e0a92e", "Kaliper"), ("kollu_merkez", "#d5d9df", "Jant merkezi"), ("jant_on", "#c3c8cf", "Jant"), ("lastik", "#4a4e55", "Lastik"), ("rotil_", "#6b7280", None), ("segman|KM6|saplama|bijon", "#6b7280", None), ("^rot_", "#333a44", "Rot")]
import re
def parca():
    O = {}
    for k in Z.files:
        if k.endswith("|v"):
            n = k[:-2].split("#")[0]; v = Z[k]
            if n.endswith("_sag") or "arka" in n or v[:, 2].mean() < 0 or abs(v[:, 0].mean() - X0) > 260 or v[:, 2].max() < 430: continue
            r = next((i for i, q in enumerate(R) if re.search(q[0], n)), None)
            if r is not None: O.setdefault(r, []).append((n, v, Z[k[:-1] + "t"]))
    return O
P = parca()
def kesit(v, t, eks, d):                                   # eks 0: x=d düzlemi → (z,y); 1: y=d → (z,x)
    m = trimesh.Trimesh(v, t, process=True); n = np.eye(3)[eks]; s = m.section(plane_origin=n * d, plane_normal=n)
    if s is None: return []
    a = [(2, 1), (2, 0)][eks]; G = []
    for e in s.discrete:
        q = np.asarray(e)[:, a]
        if len(q) > 3: g = SP(q); G.append(g if g.is_valid else g.buffer(0))
    G = [g for g in G if g.area > .5]; G.sort(key=lambda g: -g.area); out = []
    for g in G:
        i = next((j for j, h in enumerate(out) if h.contains(g.representative_point())), None)
        if i is None: out.append(g)
        else: out[i] = out[i].difference(g)
    return out
def ciz(ax, g, c, **k):
    for q in getattr(g, "geoms", [g]):
        if q.geom_type != "Polygon": continue
        from matplotlib.path import Path; from matplotlib.patches import PathPatch
        v, co = [], []
        for r in [q.exterior, *q.interiors]: p = np.array(r.coords); v += p.tolist(); co += [1] + [2] * (len(p) - 2) + [79]
        ax.add_patch(PathPatch(Path(v, co), fc=c, ec="#1f2937", lw=.7, **k))
f, A = plt.subplots(2, 2, figsize=(15, 26), gridspec_kw=dict(height_ratios=[1.28, 1], hspace=.1, wspace=.06))
KIR, YES = "#c81e1e", "#15803d"
for s in (0, 1):
    for e in (0, 1):
        ax = A[e][s]; c0 = Y0 if e == 0 else X0
        for r, L in sorted(P.items(), key=lambda q: -q[0]):
            for n, v, t in L:
                if s and re.search("fren_diski|disk_tasiyici|kaliper|gobek_flansi|saplama|bijon", n): continue
                if not s and re.search("fren_diski|disk_tas|kaliper", n) and n.startswith("civata"): continue
                for g in kesit(v, t, e, X0 if e == 0 else Y0 - (10 if r == 12 else 0)): ciz(ax, g, R[r][1], zorder=3)
        if s:
            for g in [(471, 570, 8, 17.5), (544, 570, 8, 25), (570, 587, 8, 75), (587, 593, 8, 20)]:
                for sg in (1, -1): ax.add_patch(Rectangle((g[0], c0 + (g[2] if sg > 0 else -g[3])), g[1] - g[0], g[3] - g[2], fc="#9aa3af", ec="#1f2937", lw=.7, zorder=4))
            for sg in (1, -1): ax.add_patch(Rectangle((566, c0 + (26 if sg > 0 else -110)), 4, 84, fc="#20262e", ec="#20262e", zorder=6))
            if e == 1:
                ax.add_patch(Rectangle((511, c0 + 76), 55, 66, fc="#e0a92e", ec="#1f2937", zorder=5)); ax.add_patch(Rectangle((570, c0 + 76), 15, 66, fc="#e0a92e", ec="#1f2937", zorder=5)); ax.add_patch(Rectangle((566, c0 + 112), 4, 30, fc="#e0a92e", ec="none", zorder=5))
                ax.add_patch(Rectangle((585, c0 + 76), 13, 66, fc="none", ec=KIR, lw=2.4, ls="--", zorder=9))
                ax.annotate("Kaliperin dışı\njant merkezine denk geliyor:\n≈1 cm yer lazım", (597, c0 + 100), (524, c0 + 172), color=KIR, fontsize=14, weight="bold", ha="center", va="center", arrowprops=dict(arrowstyle="-|>", color=KIR, lw=2), zorder=12, bbox=dict(fc="white", ec=KIR, pad=5))
            else:
                ax.annotate("Yeni disk Ø220\nsalıncağa değmez", (567, c0 - 106), (482, c0 - 148), color=YES, fontsize=15, weight="bold", ha="center", arrowprops=dict(arrowstyle="-|>", color=YES, lw=2), zorder=12, bbox=dict(fc="white", ec=YES, pad=5))
                ax.annotate("Büyüyen göbek flanşı\nØ100 → ≈Ø150", (582, c0 + 70), (481, c0 + 62), color="#1f2937", fontsize=14, weight="bold", ha="center", arrowprops=dict(arrowstyle="-|>", color="#1f2937", lw=2), zorder=12, bbox=dict(fc="white", ec="#1f2937", pad=5))
        elif e == 0:
            for sg in (1, -1): ax.add_patch(Rectangle((489.5, c0 + (89 if sg > 0 else -110)), 4.8, 21, fc="none", ec=KIR, lw=2.6, ls="--", zorder=9))
            ax.annotate("Ø220 disk burada\nsalıncağın ≈2 cm içine girer", (490, c0 - 102), (525, c0 - 148), color=KIR, fontsize=15, weight="bold", ha="center", arrowprops=dict(arrowstyle="-|>", color=KIR, lw=2), zorder=12, bbox=dict(fc="white", ec=KIR, pad=5))
        ax.set_aspect("equal"); ax.set_xlim(425, 625); ax.set_ylim((c0 - 172, c0 + 195) if e == 0 else (c0 - 135, c0 + 195)); ax.set_xticks([]); ax.set_yticks([]); ax.set_facecolor("#f6f8fb")
        ax.set_title(["ŞİMDİKİ: disk içeride\nen çok Ø178", "ÖNERİ: disk poryayla\nteker arasında, Ø220"][s] if e == 0 else ["Şimdiki, üstten kesit", "Öneri, üstten kesit\n(kaliper tahmini ölçüyle)"][s], fontsize=19, weight="bold", loc="left", color=[KIR, YES][s] if e == 0 else "#1f2937")
        ax.text(427, ax.get_ylim()[0] + 5, "← aracın içi", fontsize=13, color="#4b5563", zorder=12); ax.text(623, ax.get_ylim()[0] + 5, "tekerin dışı →", fontsize=13, color="#4b5563", ha="right", zorder=12)
f.legend(handles=[Patch(fc=c, ec="#1f2937", label=l) for _, c, l in R if l], ncol=4, loc="lower center", fontsize=17, frameon=False, bbox_to_anchor=(.5, .045))
f.suptitle("Vaccino · Ø220 fren diski için göbek düzeni (ön sol köşe, kesit)", fontsize=23, weight="bold", x=.125, ha="left", y=.957); f.text(.125, .925, "Üst sıra: önden kesit. Alt sıra: üstten kesit. ESKİZ, üretim çizimi değildir.", fontsize=15, color="#4b5563")
f.savefig(sys.argv[2], dpi=100, bbox_inches="tight", facecolor="white")
# sayısal denetim: disk düzlemi bandında (z 564–572) R ≤ 112 içinde kalan parça
for ad, x in (("on", 475.0), ("arka", 2475.0)):
    for k in Z.files:
        if k.endswith("|v"):
            n = k[:-2].split("#")[0]; v = Z[k]
            if n.endswith("sag") or v[:, 2].mean() < 0 or abs(v[:, 0].mean() - x) > 260 or v[:, 2].max() < 560: continue
            if re.search("disk|jant|lastik|flans|saplama|bijon|P8|P9", n): continue
            r = np.hypot(v[:, 0] - x, v[:, 1] - Y0); print(ad, n, "z_max", v[:, 2].max().round(1), "z_max'ta R", r[v[:, 2] > v[:, 2].max() - 1].min().round(1))
