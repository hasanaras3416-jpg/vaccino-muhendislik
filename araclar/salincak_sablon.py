"""Salıncak boru ucu şablonları, 1:1 A4. cad run --with matplotlib --with scipy araclar/salincak_sablon.py"""
import sys, json, numpy as np, build123d as bd; sys.path[:0] = ["src", "araclar"]
import salincak_v13 as V, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.backends.backend_pdf import PdfPages
K0 = "export/v13_RevD/5_SALINCAK"; tr = lambda v, n=1: f"{v:.{n}f}".rstrip("0").rstrip(".").replace(".", ",")
NO = {("on", "alt"): ("SA-ON-ALT", ""), ("on", "ust"): ("SA-ON-UST", ""), ("arka", "alt"): ("SA-AR-ALT", ""), ("arka", "ust"): ("SA-AR-UST", "")}
def cati(ad, ki):
    h = V.HP[ad]; P1, P2, J = [h[k] for k in (("LF", "LR", "LBJ") if ki == "alt" else ("UF", "UR", "UBJ"))]; X = np.array([1.0, 0, 0]); w = J - P1; w = w - X * (w @ X); H = np.linalg.norm(w); w /= H; n = np.cross(w, X); n = n if n[1] > 0 else -n
    return h, P1, P2, J, X, w, n, H
# 1:1 boru ucu şablonları (dış yüzey açınımı, A4 yatay)
def acinim(q, a, u, R):
    """Dış silindir yüzeyindeki uç eğrileri (kenarlar) açınımı: her açı için (ilk, son) boy."""
    e1 = V.bi(np.cross(u, [0, 1, 0]) if abs(u[1]) < .9 else np.cross(u, [1, 0, 0])); e2 = np.cross(u, e1); N = []
    for e in q.edges():
        p = np.array([tuple(e.position_at(t)) for t in np.linspace(0, 1, 80)]) - a; s = p @ u; r = np.hypot(p @ e1, p @ e2)
        if abs(r - R).max() > .03 or (np.ptp(np.unwrap(np.arctan2(p @ e2, p @ e1))) < 1e-3): continue
        N += list(zip(np.degrees(np.arctan2(p @ e2, p @ e1)) % 360, s))
    N = np.array(N); N = N[(N[:, 1] < N[:, 1].min() + 45) | (N[:, 1] > N[:, 1].max() - 45)]; o = (N[:, 1].min() + N[:, 1].max()) / 2; T = np.linspace(0, 360, 145); O = []
    for g in (N[N[:, 1] < o], N[N[:, 1] >= o]): g = g[np.argsort(g[:, 0])]; assert np.diff(np.r_[g[:, 0], g[0, 0] + 360]).max() < 12, "eğri kopuk"; O.append(np.interp(T, g[:, 0], g[:, 1], period=360))
    return T, np.array(O).T
sb = []
with PdfPages(f"{K0}/Boru_ucu_sablonlari_1e1_A4.pdf") as pdf:
    B = []
    for (ad, ki), (no, _) in NO.items():
        h, P1, P2, J, *_ = cati(ad, ki); z = h["SH_L"][2]; at = lambda P: P + (J - P) * (z - P[2]) / (J[2] - P[2])
        for k, t, q, mm in V.parcalar(ad, ki):
            if k in ("L1", "L2"): P = P1 if k == "L1" else P2; B.append((no, k, t, q, P, V.bi(J - P), 12.5 if ki == "alt" else 10.0))
            if k == "H": P = P2 if ad == "on" else P1; B.append((no, k, t, q, P, V.bi(J - P), 15.0))
            if k == "C": B.append((no, k, t, q, at(P1), V.bi(at(P2) - at(P1)), 10.0 if ad == "on" else 12.5))
            if k == "S": x0 = q.bounding_box().min.X; B.append((no, k, t, q, np.array([x0, 15, z]), V.bi(at(P1) - np.array([x0, 15, z])), 10.0))
    for i in range(0, len(B), 4):
        f = plt.figure(figsize=(11.69, 8.27)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 297); ax.set_ylim(0, 210); ax.axis("off"); ax.plot([10, 110], [6, 6], "k-", lw=1); [ax.plot([v, v], [4.5, 7.5], "k-", lw=1) for v in (10, 110)]; ax.text(60, 7.5, "ölçek kontrolü: 100 mm (yazdırırken %100)", ha="center", fontsize=8); ax.text(120, 5, "SOL kol: yazılı yüz dışta. SAĞ kol: kâğıdı ters çevir (yazı boruya bakar). 0° çizgisi: L, H → aracın önü; C, S → teker. 90° → aşağı. H: pivot ucunu çizgiden 3 mm kısa kes.", fontsize=6.6)
        for j, (no, k, t, q, a, u, R) in enumerate(B[i:i + 4]):
            T, O = acinim(q, a, u, R); c = 2 * np.pi * R; o0, o1 = O[:, 0].max(), O[:, 1].min(); boy = O[:, 1].max() - O[:, 0].min(); x0, y0 = 12 + (j % 2) * 146, 112 - (j // 2) * 98; xx = T / 360 * c; sb.append((no, k, t, boy))
            ax.text(x0, y0 + 88, f"{no}-{k} · {t} · boy {tr(boy)} mm (uçtan uca)", fontsize=9, weight="bold")
            for yb, yy, et in ((y0 + 8, O[:, 0] - O[:, 0].min(), "pivot / ön uç: çizginin ÜSTÜ boru"), (y0 + 78, O[:, 1] - O[:, 1].max(), "diğer uç: çizginin ALTI boru")):
                ax.plot(x0 + xx, yb + yy, "k-", lw=1); [ax.plot([x0 + c * s_] * 2, [yb - 2 if yb < y0 + 40 else yb - 26, yb + 26 if yb < y0 + 40 else yb + 2], c="#99a", lw=.4) for s_ in (0, .25, .5, .75, 1)]; ax.text(x0 + c + 3, yb + (8 if yb < y0 + 40 else -8), et, fontsize=7, rotation=0)
            for s_ in (.25,): pass
            ax.text(x0, y0 + 1, "0°", fontsize=7); ax.text(x0 + c, y0 + 1, "360°", fontsize=7)
        pdf.savefig(f); plt.close(f)
print("borular", [(a, b, round(d)) for a, b, _, d in sb]); json.dump(dict(boru=[(a, b, t, round(d, 1)) for a, b, t, d in sb]), open("out/v13/salincak/ozet.json", "w"), ensure_ascii=False, indent=1)
