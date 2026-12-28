"""Göbek Rev E atölye paftaları (5 sayfa A3): tam kesit + alın görünüşü, STEP'ten çizilir; her ölçü modelle karşılaştırılır.
cad run --with matplotlib araclar/gobek_cizim_revE.py   (önce araclar/gobek_denetim.py)"""
import numpy as np, build123d as bd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.backends.backend_pdf import PdfPages; from matplotlib.path import Path; from matplotlib.patches import PathPatch
C = "export/v13_RevD/3_CNC/CIZIM/GOBEK_RevE_paftalari.pdf"; tr = lambda v, n=1: f"{v:.{n}f}".rstrip("0").rstrip(".").replace(".", ",") if n else f"{v:.0f}"
CEL = "42CrMo4 +QT, 28–34 HRC (EN 10083-3), 3.1 sertifikada akma ≥ 650 MPa"
# ad: (dosya, başlık, adet, malzeme, çaplar [(z, r, yazı, üstte mi, x kaydırma)], boylar [(z0, z1, kat, yazı)], notlar, alın görünüşü [(yazı, xy, yazı yeri)], z yönü açıklaması)
P = {
 "FL-F": ("Ön göbek flanşı", "2 adet (sağ-sol aynı)", CEL,
   [(-50, 15, "M30×1,5-6g", 1), (-28, 17.5, "Ø35 h6\n(taşıyıcı)", 1), (0, 17.5, "Ø35 k5\nRa 0,4 taşlama", 1), (30, 21, "Ø42", 1), (55.5, 47, "Ø100", 1), (63, 20, "Ø40 g6", 1), (20, 8, "Ø16 boydan", 0)],
   [(-56, -40, 1, None), (-40, 16.5, 1, None), (16.5, 51, 1, None), (51, 60, 1, None), (60, 66, 1, None), (-56, 66, 2, None)],
   ["Kama kanalı: 10 P9, dip eksenden 12,5 (t1 5 +0,2/0). Ø10 parmak freze; freze merkezi sol uçtan 16 → 33 mm (iki uç R5).", "Sol uçtan kanala kadar 6 mm genişlikte oluk, dip eksenden 12,5: MB 6 kilit pulunun tırnağı.", "Diş en az 14 mm tam diş; omuz dibinde diş çıkışı ≤ 2 mm.", "Köşeler: rulman omzu R0,8, boyun–flanş R6. ZORUNLU, çentik kabul edilmez.", "Rulman omzu ve flanş yüzü, Ø35 eksenine göre salgı ≤ 0,02.", "Ø35: sol uçtan 16–39 mm arası h6 (taşıyıcı sökülebilsin), 39 mm'den omza kadar k5 (rulman).", "Boyunda (Ø42, R6) işleme izi enine kalmasın, Ra ≤ 0,8 (döner eğilme)."],
   [("4 × Ø10 H8, PCD 80 ±0,05\nM10 pres saplama", (28.3, 28.3), (44, 62)), ("4 × R22 oyuk\nmerkez r 62", (0, 40), (-62, 62)), ("Ø100", (-35.4, -35.4), (-66, -58))]),
 "FL-R": ("Arka göbek flanşı", "2 adet (sağ-sol aynı)", CEL,
   [(-28, 17.5, "Ø35 h6\n(taşıyıcı)", 1), (0, 17.5, "Ø35 k5\nRa 0,4 taşlama", 1), (30, 21, "Ø42", 1), (55.5, 47, "Ø100", 1), (63, 20, "Ø40 g6", 1), (-29, 14, "Kama 6×23×28 H7\nDIN ISO 14", 0), (25, 11.25, "Ø22,5 H11", 0)],
   [(-40, -17, 1, "23 kama"), (-17, 16.5, 1, None), (16.5, 51, 1, None), (51, 60, 1, None), (60, 66, 1, None), (-40, 66, 2, None)],
   ["İç kama DIN ISO 14 6×23×28 (iç çap 23, dış 28, diş eni 6): model Ø28 düz delik gösterir, diş profili STEP'te YOKTUR.", "Kama P8 aks ucuyla birlikte alıştırılır; vargel ya da tel erozyon.", "Köşeler: rulman omzu R0,8, boyun–flanş R6. ZORUNLU, çentik kabul edilmez.", "Rulman omzu, flanş yüzü ve sağ alın (pul oturur), Ø35 eksenine göre salgı ≤ 0,02.", "Ø35: sol uçtan ilk 23 mm h6 (taşıyıcı), sonrası omza kadar k5 (rulman).", "Boyunda (Ø42, R6) Ra ≤ 0,8 (döner eğilme)."],
   [("4 × Ø10 H8, PCD 80 ±0,05\nM10 pres saplama", (28.3, 28.3), (44, 62)), ("4 × R22 oyuk\nmerkez r 62", (0, 40), (-62, 62)), ("Ø100", (-35.4, -35.4), (-66, -58))]),
 "DT-F": ("Ön disk taşıyıcı", "2 adet (sağ-sol aynı)", CEL,
   [(-39.7, 47, "Ø94", 1), (-27, 25.35, "Ø50,7 g6\ndisk pilotu", 1), (-24, 17.5, "Ø35 H7", 0)],
   [(-42, -37.5, 1, None), (-37.5, -16.5, 1, None), (-42, -16.5, 2, None)],
   ["Kama kanalı boydan boya: 10 JS9, dip eksenden 20,8 (t2 3,3 +0,2/0). Broş ya da tel erozyon; köşe R ≤ 0,4.", "Kama DIN 6885 AB 10×8×22 (bir ucu yuvarlak).", "İki alın yüzü paralel ≤ 0,01: rulman ön yükü bu yüzlerden geçer.", "Disk oturma yüzü (Ø94 flanşın sağ yüzü), Ø35 eksenine göre salgı ≤ 0,03.", "Flanş–pilot dibi R ≤ 0,4 (disk pahı 0,5)."],
   [("4 × Ø8,1, PCD 76,2 ±0,1\n5/16-24 UNF 12.9 cıvata", (26.94, 26.94), (40, 58)), ("Kama kanalı 10 JS9", (0, 20.5), (-60, 58))]),
 "DT-R": ("Arka disk taşıyıcı", "2 adet (sağ-sol aynı)", "EN AW-7075-T6511 çubuk (EN 755-2), 3.1 sertifika",
   [(-39.7, 47, "Ø94", 1), (-27, 25.35, "Ø50,7 g6\ndisk pilotu", 1), (-24, 17.5, "Ø35 H7", 0)],
   [(-42, -37.5, 1, None), (-37.5, -16.5, 1, None), (-42, -16.5, 2, None)],
   ["4 × Ø5 H7, sol yüzden derinlik 8, PCD 43 ±0,02. P8 aks ucunun pim delikleriyle AYNI şablonla.", "Pim ISO 8734 Ø5×16. Pim deliği ile pilot arası et 1,35 mm: delik konumu kaçarsa parça ıskartadır.", "İki alın yüzü paralel ≤ 0,01: rulman ön yükü bu yüzlerden geçer.", "Disk oturma yüzü (Ø94 flanşın sağ yüzü), Ø35 eksenine göre salgı ≤ 0,03.", "Flanş–pilot dibi R ≤ 0,4. Delik ve pilot anodize edilmez."],
   [("4 × Ø8,1, PCD 76,2 ±0,1\n5/16-24 UNF 12.9 cıvata", (26.94, 26.94), (40, 58)), ("4 × Ø5 H7 ↧8\nPCD 43 ±0,02", (0, 21.5), (-60, 58))]),
 "P8": ("Dış saplama (aks ucu)", "2 adet (sağ-sol aynı)", "42CrMo4 +QT, 28–32 HRC (EN 10083-3), 3.1 sertifikada akma ≥ 650 MPa",
   [(6, 10, "Ø20 h6\n(kardan)", 1), (34, 27, "Ø54", 1), (50, 14, "Kama 6×23×28 g6\nDIN ISO 14", 1), (103, 11, "Ø22 h9", 1), (153, 10, "M20×1,5-6g", 1), (15, 10, "Ø6 H7 boydan\n(kardan pimi)", 0), (162, 10, "Ø4 boydan\n(kopilya)", 0)],
   [(0, 15, 1, None), (0, 30, 2, None), (30, 38, 2, None), (38, 63, 2, None), (63, 144, 2, None), (144, 167, 2, None), (162, 167, 1, None), (0, 167, 3, None)],
   ["Dış kama DIN ISO 14 6×23×28: model Ø28 düz silindir gösterir, diş profili STEP'te YOKTUR.", "FL-R'nin iç kamasıyla birlikte alıştırılır, boşluk ≤ 0,03.", "4 × Ø5 H7 boydan, yakada PCD 43 ±0,02: DT-R ile aynı şablonla.", "Yakanın sağ yüzü, Ø28 eksenine göre salgı ≤ 0,02 (rulmanı bu yüz sıkar).", "Yaka sağ yüzü – Ø22 sonu 106 +0/−0,5: flanştan 2 mm KISA kalmalı, yoksa somun flanşı sıkmaz.", "Somun DIN 937 M20×1,5 (h 16) + pul Ø37×3; kopilya Ø4 yarıklara denk gelmeli [ürünle teyit].", "Yaka–Ø28 ve Ø22–M20 geçişlerinde R0,5."],
   [("4 × Ø5 H7, PCD 43 ±0,02", (21.5, 0), (24, 36)), ("Ø54", (-19.1, -19.1), (-38, -34))])}
def cizgi(ax, s, i, j, c="k", lw=.8):
    for e in s.edges():
        q = np.array([tuple(e.position_at(t)) for t in np.linspace(0, 1, 2 if e.geom_type == bd.GeomType.LINE else 60)]); ax.plot(q[:, i], q[:, j], "-", c=c, lw=lw)
def halka(w): 
    q = []
    for e in w.order_edges(): r = [e.position_at(t) for t in np.linspace(0, 1, 2 if e.geom_type == bd.GeomType.LINE else 40)]; q += [(p.Z, p.Y) for p in r]
    return np.array(q)
def model_r(s, z):                                          # z kesitindeki silindir yarıçapları
    return {round(f.radius, 2) for f in s.faces() if f.geom_type == bd.GeomType.CYLINDER and f.bounding_box().min.Z - .05 <= z <= f.bounding_box().max.Z + .05}
with PdfPages(C) as pdf:
    for n, (k, (bas, adet, mal, cap, boy, notlar, alin)) in enumerate(P.items(), 1):
        s = bd.import_step(f"out/v13/gobek/{k}.step").solids()[0]; b = s.bounding_box(); Z = {round(v.Z, 2) for v in s.vertices()} | {round(e.arc_center.Z, 2) for e in s.edges().filter_by(bd.GeomType.CIRCLE)}
        for z, r, y, *_ in cap: assert min(abs(q - r) for q in model_r(s, z) | {round(b.max.Y, 2)}) < .3 or y == "Ø100", (k, y, model_r(s, z))
        for z0, z1, *_ in boy: assert all(min(abs(q - z) for q in Z) < .06 or z in (15, 162) for z in (z0, z1)), (k, z0, z1, sorted(Z))
        f = plt.figure(figsize=(16.5, 11.7)); f.add_artist(plt.Rectangle((.015, .02), .97, .96, fill=False, lw=1.2, transform=f.transFigure)); rm = b.max.Y; L = b.size.Z
        ax = f.add_axes([.03, .36, .60, .56]); fc = bd.Plane(origin=(0, 0, b.center().Z), x_dir=(0, 0, 1), z_dir=(1, 0, 0)) * bd.Rectangle(L + 40, 2 * rm + 40)
        ks = fc.faces()[0] & s
        for q in ks.faces():
            v, c = [], []
            for w in [q.outer_wire()] + list(q.inner_wires()): h = halka(w); v += list(h) + [h[0]]; c += [Path.MOVETO] + [Path.LINETO] * (len(h) - 1) + [Path.CLOSEPOLY]
            ax.add_patch(PathPatch(Path(v, c), fc="#eef1f5", hatch="///", ec="#667", lw=0)); ax.add_patch(PathPatch(Path(v, c), fill=False, ec="k", lw=1.3))
        for r_, z0_, z1_ in {(round(e.radius, 2), round(e.arc_center.Z, 2), 0) for e in s.edges().filter_by(bd.GeomType.CIRCLE) if abs(e.arc_center.X) + abs(e.arc_center.Y) < .01 and e.is_closed}: ax.plot([z0_] * 2, [-r_, r_], "k-", lw=.5)
        ar = {"FL-F": [(-56, -44.5, 14.70), (-40, -18, 16.77)], "DT-F": [(-42, -16.5, 16.77)]}.get(k, [])      # kesit düzleminin arkasında kalan kanal kenarı
        for z0_, z1_, r_ in ar: ax.plot([z0_, z1_], [r_, r_], "k-", lw=.7)
        ax.plot([b.min.Z - 8, b.max.Z + 8], [0, 0], "-.", c="#c22", lw=.8); u = max(L / 100, .9)
        sr = sorted([c for c in cap if c[3]], key=lambda c: c[0]); g = np.linspace(b.min.Z - 2, b.max.Z + 2, len(sr)) if len(sr) > 1 else [sr[0][0]]
        for (z, r, y, _), gx in zip(sr, g): ax.annotate(y, (z, r if y != "Ø100" else rm), (gx, rm + 13 * u), ha="center", va="bottom", fontsize=11, arrowprops=dict(arrowstyle="-|>", lw=.8))
        al = sorted([c for c in cap if not c[3]], key=lambda c: c[0]); g = {1: [b.center().Z], 2: [b.min.Z + .22 * L, b.min.Z + .78 * L]}.get(len(al), [])
        yb = -rm - 7 * u
        for z0, z1, kat, y in boy:
            yy = yb - 9 * u * (kat - 1); assert k != "P8" or kat < 4; ax.annotate("", (z0, yy), (z1, yy), arrowprops=dict(arrowstyle="<->", lw=.8, shrinkA=0, shrinkB=0)); [ax.plot([z, z], [yy - 1.5 * u, -rm * .15 if kat == 1 else -rm - 1], "-", c="#889", lw=.4) for z in (z0, z1)]; dar = z1 - z0 < 10 * u; ax.text(z1 + 1.2 * u if dar and z1 > b.max.Z - 1 else (z0 + z1) / 2, yy + (0 if dar and z1 > b.max.Z - 1 else 1.0 * u), y or tr(z1 - z0), ha="left" if dar and z1 > b.max.Z - 1 else "center", va="center" if dar and z1 > b.max.Z - 1 else "bottom", fontsize=9 if dar else 11)
        ya = yb - 9 * u * max(q[2] for q in boy) - 3 * u
        for (z, r, y, _), gx in zip(al, g): ax.annotate(y, (z, -r), (gx, ya), ha="center", va="top", fontsize=11, arrowprops=dict(arrowstyle="-|>", lw=.8, color="#246"), color="#246")
        ax.set_xlim(b.min.Z - 14 * u, b.max.Z + 14 * u); ax.set_ylim(ya - 12 * u, rm + 27 * u); ax.set_aspect("equal"); ax.axis("off"); f.text(.33, .925, "Kesit A–A (dingil ekseni yatay; solda aracın içi, sağda teker)", ha="center", fontsize=10, color="#445")
        ax = f.add_axes([.65, .45, .33, .46]); cizgi(ax, s, 0, 1, lw=.7); ax.plot([-rm - 6, rm + 6], [0, 0], "-.", c="#c22", lw=.7); ax.plot([0, 0], [-rm - 6, rm + 6], "-.", c="#c22", lw=.7)
        for y, p, t in alin: ax.annotate(y, p, t, ha="center", va="center", fontsize=10, arrowprops=dict(arrowstyle="-|>", lw=.8))
        for q in (1, -1): ax.text(3, q * (rm + 5), "A", fontsize=12, weight="bold", color="#c22")
        ax.set_aspect("equal"); ax.axis("off"); ax.margins(.12); f.text(.815, .925, "Alın görünüşü (gizli kenar ayrımı yok)", ha="center", fontsize=10, color="#445")
        f.text(.035, .325, "NOTLAR", fontsize=12, weight="bold"); f.text(.035, .312, "\n".join(f"{i + 1}. {q}" for i, q in enumerate(notlar + ["Genel tolerans ISO 2768-mK; keskin kenarlar 0,5 × 45°. Kaynak yapılmaz. Ölçek yok, STEP ile çelişirse STEP geçerlidir."])), fontsize=10.2, va="top", linespacing=1.55)
        kg = s.volume * (2.81e-6 if "7075" in mal else 7.85e-6)
        for i, (a, c) in enumerate((("Parça", f"{k}  {bas}"), ("Adet", adet), ("Malzeme", "\n".join(__import__("textwrap").wrap(mal, 46))), ("Zarf / kütle", f"Ø{tr(2 * (50 if k.startswith('FL') else rm))} × {tr(L)} mm · {tr(kg, 2)} kg"), ("Revizyon", "Rev E · 28.12.2026"), ("Durum", f"TASLAK, işletme onayı yok · sayfa {n}/5"))): y = .305 - .043 * i; f.text(.665, y, a, fontsize=9, color="#667", va="top"); f.text(.755, y, c, fontsize=11.5 if i == 0 else 10, weight="bold" if i == 0 else None, va="top")
        f.add_artist(plt.Rectangle((.655, .035), .32, .285, fill=False, lw=.8, transform=f.transFigure)); pdf.savefig(f); plt.close(f); print(k, "tamam", round(kg, 3), "kg")
