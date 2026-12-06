"""Teker–göbek–salıncak bağlantı şeması: önden (arkadan bakış, YZ) ve üstten (XZ), numaralı. Sol köşe."""
import json, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
HP = json.load(open("out/susp_kinematik.json"))
C = dict(tire="#9ca3af", rim="#cbd5e1", up="#94a3b8", fl="#1e3a8a", arm="#ea580c", sh="#dc2626", rod="#475569", disk="#7f1d1d", ax="#78716c", br="#0f766e")

def cal(ax, p, q, n, txt):
    ax.annotate("", xy=p, xytext=q, arrowprops=dict(arrowstyle="-", color="#111827", lw=0.8))
    ax.add_patch(Circle(q, 9, color="#111827", zorder=10)); ax.text(*q, str(n), color="w", ha="center", va="center", fontsize=8, weight="bold", zorder=11)

def onden(ax, ad):
    h = {k: v for k, v in HP[ad]["hardpoint"].items()}
    Y = lambda k: (h[k][2], h[k][1])
    # lastik + jant (kesit)
    for s in (1, -1):
        ax.add_patch(Rectangle((457.5, 115 + s * 203 if s > 0 else 115 - 279), 95, 76, color=C["tire"], alpha=.5))
        ax.add_patch(Rectangle((472, 115 + s * 185 if s > 0 else 115 - 190), 66, 5, color=C["rim"]))
    ax.axhline(-159, color="k", lw=1); ax.text(560, -152, "zemin", fontsize=7)
    # kollu merkez
    ax.add_patch(Rectangle((552, 115 - 168), 15, 336, color=C["fl"], alpha=.35)); 
    # porya gövdesi + kolları
    ax.add_patch(Rectangle((471, 115 - 48), 39.5, 96, color=C["up"]))
    ax.plot([h["LBJ"][2], 485, h["UBJ"][2]], [h["LBJ"][1], 115, h["UBJ"][1]], color=C["up"], lw=7, solid_capstyle="round")
    # rulman
    ax.add_patch(Rectangle((492 - 16.5, 115 - 36), 33, 72, color=C["br"], alpha=.8))
    # flanş + boyun
    ax.add_patch(Rectangle((545, 115 - 50), 7, 100, color=C["fl"])); ax.add_patch(Rectangle((470, 115 - 21), 75, 42, color=C["fl"], alpha=.55))
    # disk
    ax.add_patch(Rectangle((454.5, 115 - 80), 3.5, 160, color=C["disk"]))
    # salıncaklar
    for a, b, c in (("LF", "LBJ", C["arm"]), ("UF", "UBJ", C["arm"])):
        ax.plot([h[a][2], h[b][2]], [h[a][1], h[b][1]], color=c, lw=5, solid_capstyle="round")
    ax.plot([h["SH_U"][2], h["SH_L"][2]], [h["SH_U"][1], h["SH_L"][1]], color=C["sh"], lw=9, alpha=.85)
    ax.plot([h["TRi"][2], h["TRo"][2]], [h["TRi"][1], h["TRo"][1]], color=C["rod"], lw=3, ls="--")
    if ad == "arka":
        ax.plot([96, 425], [115, 115], color=C["ax"], lw=6); ax.add_patch(Circle((425, 115), 18, color=C["ax"])); ax.add_patch(Circle((96, 115), 18, color=C["ax"]))
        ax.plot([425, 560], [115, 115], color=C["ax"], lw=4, ls=":")
    for k in ("LF", "UF", "LBJ", "UBJ", "SH_L", "SH_U", "TRo"):
        ax.plot(*Y(k), "o", ms=6, mfc="w", mec="k", zorder=6)
    # çağrılar
    cal(ax, Y("LBJ"), (h["LBJ"][2] - 60, -120), 1, ""); cal(ax, Y("UBJ"), (h["UBJ"][2] - 70, 330), 2, "")
    cal(ax, Y("TRo"), (h["TRo"][2] + 60, 15), 3, ""); cal(ax, Y("LF"), (h["LF"][2] - 40, -70), 4, ""); cal(ax, Y("UF"), (h["UF"][2] - 40, 300), 4, "")
    cal(ax, (492, 115), (500, 225), 5, ""); cal(ax, (548, 115), (590, 215), 6, ""); cal(ax, Y("SH_L"), (h["SH_L"][2] + 20, -60), 7, "")
    if ad == "arka": cal(ax, (425, 115), (400, 200), 8, ""); cal(ax, (456, 70), (430, 15), 9, "")
    else: cal(ax, (456, 70), (430, 15), 9, "")
    ax.set_xlim(220 if ad == "on" else 60, 640); ax.set_ylim(-175, 400); ax.set_aspect("equal"); ax.grid(alpha=.25)
    ax.set_xlabel("z (yanal, mm) → dış"); ax.set_ylabel("y (mm)")
    ax.set_title(f"{'ÖN' if ad=='on' else 'ARKA'} sol köşe — arkadan bakış (x yönünde)", fontsize=10)

def ustten(ax, ad):
    h = HP[ad]["hardpoint"]; X = lambda k: (h[k][0], h[k][2])
    wc = h["WC"]
    ax.add_patch(Rectangle((wc[0] - 279, 457.5), 558, 95, color=C["tire"], alpha=.4))
    for a, b in (("LF", "LBJ"), ("LR", "LBJ")):
        ax.plot([h[a][0], h[b][0]], [h[a][2], h[b][2]], color=C["arm"], lw=5)
    for a, b in (("UF", "UBJ"), ("UR", "UBJ")):
        ax.plot([h[a][0], h[b][0]], [h[a][2], h[b][2]], color="#f59e0b", lw=3, ls="--")
    ax.plot([h["TRi"][0], h["TRo"][0]], [h["TRi"][2], h["TRo"][2]], color=C["rod"], lw=3)
    ax.add_patch(Rectangle((wc[0] - 48, 471), 96, 39.5, color=C["up"]))
    ax.plot([wc[0], h["TRo"][0]], [490, h["TRo"][2]], color=C["up"], lw=6)
    if ad == "arka": ax.plot([wc[0]] * 2, [60, 560], color=C["ax"], lw=5)
    else: ax.plot([h["TRi"][0]] * 2, [-60, 333], color=C["rod"], lw=8, alpha=.5); ax.text(h["TRi"][0] + 8, 0, "kremayer", fontsize=7)
    ax.axhline(282, color="k", lw=.6, ls=":"); ax.text(h["LF"][0] - 10, 262, "pivot hattı z=282", fontsize=7, ha="right")
    for k in ("LF", "LR", "UF", "UR", "LBJ", "UBJ", "TRo", "TRi"):
        ax.plot(*X(k), "o", ms=6, mfc="w", mec="k", zorder=6)
    cal(ax, X("LBJ"), (h["LBJ"][0] + 70, 400), 1, ""); cal(ax, X("TRo"), (h["TRo"][0] + (-60 if ad == "on" else 60), 600), 3, "")
    cal(ax, X("LF"), (h["LF"][0] - 50, 220), 4, ""); cal(ax, X("LR"), (h["LR"][0] + 50, 220), 4, "")
    xs = [h[k][0] for k in ("LF", "LR", "TRo")]
    ax.set_xlim(min(xs) - 330, max(xs) + 330); ax.set_ylim(-80 if ad == "on" else 40, 640); ax.set_aspect("equal"); ax.grid(alpha=.25)
    ax.set_xlabel("x (mm) → arka"); ax.set_ylabel("z (mm)")
    ax.set_title(f"{'ÖN' if ad=='on' else 'ARKA'} sol köşe — üstten", fontsize=10)

LEG = ["1  Alt rotil: poryada GE 10 E küresel yatak gözü; salıncak ucu ÇATAL, M10 10.9 cıvata gözden geçer",
       "2  Üst rotil: aynısı (GE 10 E + çatal + M10); 1–2 hattı = king-pin ekseni",
       "3  Ön: SIKAC 10 M rot başı, porya kolunun ALTINA M10 ile (direksiyon) · Arka: toe kolu, aynı rot başı, boyu ayarlı",
       "4  Şase pivotları: salıncak burçları (çelik burç + M10), şase borusuna kaynaklı kulak",
       "5  DAC35720033 çift sıra rulman: poryanın Ø72 yuvasına preslenir, segman ile tutulur (porya SABİT)",
       "6  Dönen göbek flanşı: rulman içine preslenir + iç somun; 4×M10 PCD80 saplamalarla kollu merkez/jant bağlanır",
       "7  Amortisör alt gözü: alt salıncaktaki kulakta (M10)",
       "8  Arka: dış kardan mafsal; kamalı saplama flanşın ortasından geçer, dışta somunla sıkılır",
       "9  Fren diski Ø160 (flanşla döner) + kaliper poryaya 2×M8 ile"]

fig = plt.figure(figsize=(16, 13))
gs = fig.add_gridspec(3, 2, height_ratios=[1, .8, .32])
for i, ad in enumerate(("on", "arka")):
    onden(fig.add_subplot(gs[0, i]), ad); ustten(fig.add_subplot(gs[1, i]), ad)
axl = fig.add_subplot(gs[2, :]); axl.axis("off")
for i, t in enumerate(LEG):
    axl.text(0.0 if i < 5 else 0.52, 0.95 - (i % 5) * 0.22, t, fontsize=9, va="top", transform=axl.transAxes)
fig.suptitle("Vaccino — teker / göbek / salıncak bağlantı noktaları (sol köşe; sağ köşe aynası)", fontsize=13, weight="bold")
fig.tight_layout(); fig.savefig("out/montaj/baglanti_semasi.png", dpi=130)
print("ok")
