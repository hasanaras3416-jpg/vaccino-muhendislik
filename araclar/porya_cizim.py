"""Porya Rev H atölye paftası (4 sayfa A3): model kenarları + ölçüler + delik koordinatları modelden. cad run --with matplotlib araclar/porya_cizim.py
(cad.eng_drawing bu katının izdüşümünde çöküyor; bu yüzden kenar örneklemesiyle çizildi: gizli çizgi ayrımı yok, şekil STEP'ten okunur.)"""
import sys; sys.path[:0] = ["src"]
import numpy as np, build123d as bd, porya_revh as P, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
def kenar(ax, s, i, j):
    for e in s.edges():
        n = 2 if e.geom_type == bd.GeomType.LINE else 40
        try: q = np.array([tuple(e.position_at(t)) for t in np.linspace(0, 1, n)])
        except Exception: q = np.array([tuple(v) for v in e.vertices()])
        ax.plot(q[:, i], q[:, j], "k-", lw=.7)
    ax.set_aspect("equal"); ax.axis("off")
def olcu(ax, a, b, yer, dik=False, on=""):              # yatay/dikey ölçü
    (p, q), k = (a, b), dict(arrowprops=dict(arrowstyle="<->", lw=.6, shrinkA=0, shrinkB=0))
    if dik: ax.annotate("", (yer, p[1]), (yer, q[1]), **k); [ax.plot([w[0], yer], [w[1], w[1]], "-", c=".5", lw=.35) for w in (p, q)]; ax.text(yer, (p[1] + q[1]) / 2, f"{on}{abs(p[1] - q[1]):.1f}", rotation=90, ha="right", va="center", fontsize=8)
    else: ax.annotate("", (p[0], yer), (q[0], yer), **k); [ax.plot([w[0], w[0]], [w[1], yer], "-", c=".5", lw=.35) for w in (p, q)]; ax.text((p[0] + q[0]) / 2, yer, f"{on}{abs(p[0] - q[0]):.1f}", ha="center", va="bottom", fontsize=8)
def sayfa(pdf, s, ad, no, adet, notlar, tablo, eks, balon=()):
    b = s.bounding_box(); m, M = np.array(tuple(b.min)), np.array(tuple(b.max)); fig = plt.figure(figsize=(16.5, 11.7)); g = fig.add_gridspec(1, 3, width_ratios=[2.2, 1, 1.35], left=.03, right=.98, top=.93, bottom=.05); (i, j), (k, l) = eks
    ax = fig.add_subplot(g[0]); kenar(ax, s, i, j); olcu(ax, (m[i], m[j]), (M[i], m[j]), m[j] - 14); olcu(ax, (m[i], m[j]), (m[i], M[j]), m[i] - 14, True); ax.set_title("Üstten (z)" if i == 0 and j == 1 and "gövde" in ad else "Önden", fontsize=10)
    for n, x, y in balon: ax.annotate(n, (x, y), (x + 9, y + 9), fontsize=9, color="b", arrowprops=dict(arrowstyle="-", color="b", lw=.4))
    ax = fig.add_subplot(g[1]); kenar(ax, s, k, l); olcu(ax, (m[k], m[l]), (M[k], m[l]), m[l] - 14); olcu(ax, (m[k], m[l]), (m[k], M[l]), m[k] - 8, True); ax.set_title("Yandan", fontsize=10)
    ax = fig.add_subplot(g[2]); ax.axis("off"); t = ax.table(cellText=tablo[1:], colLabels=tablo[0], loc="upper center", cellLoc="center"); t.auto_set_font_size(False); t.set_fontsize(8.5); t.auto_set_column_width(range(len(tablo[0]))); t.scale(1, 1.45)
    ax.text(0, .36, "NOTLAR\n" + "\n".join(f"{n + 1}. {q}" for n, q in enumerate(notlar)), transform=ax.transAxes, va="top", fontsize=9, linespacing=1.5)
    fig.text(.03, .955, f"{no}  {ad}   ({adet})", fontsize=16, weight="bold"); fig.text(.98, .955, "EN AW-7075-T651 · Rev H2 · 01.01.2027 · genel tolerans ISO 2768-mK · mm · kaptan onaylı 02.01.2027; rulman ölçülmeden işlenmez", ha="right", fontsize=9); pdf.savefig(fig); plt.close(fig)
ORT = ["STEP dosyası geçerlidir; pafta ölçü ve tolerans içindir."]
with PdfPages("export/v13_RevD/3_CNC/CIZIM/PO-H_porya_paftalari.pdf") as pdf:
    for ad, no in (("on", "PO-HF"), ("arka", "PO-HR")):
        s = P.govde(ad); T = P.nokta(ad)["TRo"]; X = P.KX if ad == "on" else -P.KX; tb = [["No", "x", "y", "Ø", "z aralığı", "Ne"]]; bl = []
        for J, C, z, a in (("UBJ", P.CIV_U, "-21 … -2", "U"), ("LBJ", P.CIV_L, "8 … 22", "A")):
            for n, (u, t) in enumerate(C): x, y = P.govde_nokta(ad, J, u, t); tb.append([f"{a}{n + 1}", f"{x:.2f}", f"{y:.2f}", "8,4", z, "M8 geçiş"]); bl.append((f"{a}{n + 1}", x, y))
        for n, y in enumerate((P.KY, -P.KY)): tb.append([f"K{n + 1}", f"{X:.2f}", f"{y:.2f}", "8,4", "-14 … -2", "kaliper braketi M8"]); bl.append((f"K{n + 1}", X, y))
        tb += [["R", "0", "0", "72 M7", "-16,5 … 22", "rulman yuvası"], ["O", "0", "0", "66", "-21 … -16,5", "omuz"], ["S", "0", "0", "75 H12", "16,5 … 19,15", "segman kanalı"], ["T", f"{T[0]:.2f}", f"z={T[2]:.2f}", "10 H7", "boydan", "rot cıv. (y eks.)"]]
        sayfa(pdf, s, f"{'Ön' if ad == 'on' else 'Arka'} porya gövde (sol)", no, "1 sol + 1 SAĞ (ayna, ayrı STEP)", ORT + ["Sıfır noktası: rulman ekseni; z = 0 rulman ortası, z+ tekere doğru.", "Rulman (33 geniş) omuz ile segman arasında boşluksuz.\n    Yuva ekseni U ve A oturma yüzlerine dik 0,05.", "U yüzü z -21, A yüzü z 8: iki yüz arası 29 ±0,05 (kamber açısını verir).", f"Rot çatalı arası 28 +0,1/0, dip köşesi R6; y merkezi {T[1]:.2f}.", "Segman DIN 472-72 (72×2,5): kanal Ø75 H12, genişlik 2,65.", f"Kaliper penceresi: merkez x {P.PX if ad == 'on' else -P.PX:.0f}, y 0, R27, dışa açılır.\n    Kaliper gövdeye değil, K1–K2'deki çelik brakete bağlanır.", "Cepler z+ yönünden: taban z -16 (kalınlık 5), duvar 6, köşe R5.\n    Göbek dışı Ø88 (z -21 … 22). Ölçü STEP'ten.\n    Diğer iç köşe en az R4. Ø88 göbek ile kol yüzü arasındaki dip köşe R2 (modelde keskin). Kenarlar 0,5 × 45°.", "Bağlama: 1) z+ yüzü  2) z- yüzü  3) yan (rot deliği)."], tb, ((0, 1), (2, 1)), bl)
    for s, no, ad, C, d in ((P.ust_catal(), "PO-HU", "Üst çatal", P.CIV_U, P.DU), (P.alt_catal(), "PO-HA", "Alt çatal", P.CIV_L, P.DL)):
        tb = [["No", "x", "t", "Ø", "Ne"]] + [[f"{n + 1}", f"{u:.1f}", f"{t:.1f}", "M8 Helicoil", "gövdeye bağlama"] for n, (u, t) in enumerate(C)] + [["P", "0", "0", "10 H7", "rotil cıvatası"]]; p = [P.t_noktasi(d, u, t) for u, t in C]
        sayfa(pdf, s, ad, no, "4 adet, hepsi aynı; sağ-sol yok", ORT + [f"Sıfır noktası: rotil merkezi; oturma yüzü merkezden {abs(d):.0f} mm.", "t: pim ekseninin oturma yüzündeki izi boyunca, yukarı +.", "Oturma yüzü pim eksenine 7,153° ±0,05° (KPI).", "Çatal arası 28 +0,1/0; kulak 6 mm, uç R15.", "M8 × 1,25 Helicoil, boy 8 mm (1D).\n    STEP'te delik Ø8 anma; matkap Helicoil tablosundan.", "Kenarlar 0,5 × 45°."], tb, ((0, 1), (2, 1)), [(str(n + 1), q[0], q[1]) for n, q in enumerate(p)])
print("tamam")
