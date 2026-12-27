"""V13 üst şase kesim paketi: her boru ayrı STEP, liste (xlsx), ölçülü pafta ve 1:1 sarma şablonu (PDF). cad run --with openpyxl araclar/v13_ust_kesim.py"""
import build123d as bd, sys, os, shutil, math; sys.path.insert(0, "src")
import numpy as np, ust_sase_v13 as U, alt_sase_v13 as A
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.backends.backend_pdf import PdfPages
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector; from OCP.gp import gp_Lin, gp_Pnt, gp_Dir
D = "export/v13_RevD/2_UST_SASE"; shutil.rmtree(D, ignore_errors=True); [os.makedirs(f"{D}/{x}") for x in ("1_borular_STEP", "2_flans_STEP_DXF", "3_montaj")]
tr = lambda v, n=1: f"{v:.{n}f}".replace(".", ","); R = 15.0; NT = 360; TH = np.arange(NT) * 2 * np.pi / NT; CEV = 2 * np.pi * R
C = {k: (p, q) for k, p, q in U.cubuklar()}; K = U.kati(); C["s", "s"] = None
def eksen(ad, s, k):
    if k in C and C[k] is not None: p, q = C[k]
    else: x, y, z = U.Q[33]; sg = -1 if ad.endswith("sag") else 1; p, q = (np.array([x, y, -300.0]), np.array([x, y, 300.0])) if "boru" in ad else (np.array([x, y, sg * 170.0]), np.array([x, y, sg * 225.0]))
    return p, (q - p) / np.linalg.norm(q - p)
SAT = []
for n, (ad, s, l, k) in enumerate(sorted(K, key=lambda x: (x[0].startswith("46h"), -x[2], x[0])), 1):
    p, u = eksen(ad, s, k); dik = abs(u[1]) > .92; r = np.array([1.0, 0, 0]) if dik else np.array([0, 1.0, 0]); r = r - (r @ u) * u; r /= np.linalg.norm(r); w = np.cross(u, r)
    I = IntCurvesFace_ShapeIntersector(); I.Load(s.wrapped, 1e-6); t0, t1 = [], []
    for th in TH:                                        # dış yüzeyin hemen altındaki (r 14,995) eksene paralel doğru
        o = p + 14.995 * (np.cos(th) * r + np.sin(th) * w) - u * 2000; I.Perform(gp_Lin(gp_Pnt(*map(float, o)), gp_Dir(*map(float, u))), 0.0, 6000.0); v = sorted(I.WParameter(i + 1) - 2000 for i in range(I.NbPnt()))
        t0.append(v[0] if v else np.nan); t1.append(v[-1] if v else np.nan)
    t0, t1 = np.array(t0), np.array(t1); assert not np.isnan(t0).any(), ad
    bx = s.moved(bd.Plane(origin=tuple(p), x_dir=tuple(u), z_dir=tuple(r)).location.inverse()).bounding_box(); a, b = bx.min.X, bx.max.X      # sivri ağız uçları dahil gerçek boy
    assert 0 <= t0.min() - a + .01 < .8 and 0 <= b - t1.max() + .01 < .8, (ad, t0.min() - a, b - t1.max()); L = b - a; H = np.c_[np.ones(NT), np.cos(TH), np.sin(TH)]; uc = []
    for t in (t0, t1):
        c, *_ = np.linalg.lstsq(H, t, rcond=None); art = np.abs(H @ c - t).max(); uc.append(("düz", math.degrees(math.atan(math.hypot(c[1], c[2]) / R)), math.degrees(math.atan2(c[2], c[1]))) if art < .12 else ("ağız", float(np.ptp(t)), 0))
    poz = f"U{n:02d}"; yer = s.moved(bd.Plane(origin=tuple(p + u * a), x_dir=tuple(u), z_dir=tuple(r)).location.inverse()); yer.label = poz; f = f"{poz}_O30x2_L{L:.1f}_{ad}.step"
    bd.export_step(yer, f"{D}/1_borular_STEP/{f}"); g = bd.import_step(f"{D}/1_borular_STEP/{f}"); bb = g.bounding_box(); assert len(g.solids()) == 1 and abs(g.volume - s.volume) < 10 and abs(bb.size.X - L) < .15, (ad, bb.size.X, L)
    SAT.append(dict(poz=poz, ad=ad, L=L, uc=uc, t0=t0 - a, t1=t1 - a, ref="geri (araç +x)" if dik else "yukarı (araç +y)", kg=s.volume * 2.7e-6, dosya=f, p=p + u * a, q=p + u * b, k=k))
no = {r["ad"]: r["poz"] for r in SAT}; D1 = {0: "1. uç", 1: "2. uç"}
for r in SAT:                                            # sol/sağ ayna kontrolü
    if r["ad"].endswith("_sol") and r["ad"][:-3] + "sag" in no: e = next(x for x in SAT if x["ad"] == r["ad"][:-3] + "sag"); assert abs(e["L"] - r["L"]) < .2 and abs(e["kg"] - r["kg"]) < 2e-3, (r["ad"], e["L"], r["L"])
ucy = lambda c: ("0° (dik)" if c[1] < .1 else f"düz {tr(c[1])}°") if c[0] == "düz" else f"ağız (derinlik {tr(c[1])})"
FL = U.flanslar(); fl = FL[0][1]; b = fl.bounding_box(); fl = fl.moved(bd.Location((-b.min.X, -b.min.Y, -b.min.Z))); bd.export_step(fl, f"{D}/2_flans_STEP_DXF/U-F1_46h_flans_t6_4ADET.step")
x = bd.ExportDXF(unit=bd.Unit.MM); x.add_shape(fl.faces().sort_by(bd.Axis.Z)[0]); x.write(f"{D}/2_flans_STEP_DXF/U-F1_46h_flans_t6_4ADET.dxf")
M = []
for r in SAT: s = next(s for a, s, *_ in K if a == r["ad"]); s.label = f"{r['poz']} {r['ad']}"; M.append(s)
for a, s in FL: s.label = "U-F1 " + a; M.append(s)
AL = A.sase()
for a, s, t in AL: s.label = "ALT " + a
bd.export_step(bd.Compound(children=M, label="ust_sase"), f"{D}/3_montaj/ust_sase_montaj.step"); bd.export_step(bd.Compound(children=M + [s for _, s, _ in AL], label="V13_sase"), f"{D}/3_montaj/alt_ve_ust_sase_montaj.step")
cu = []
for r in sorted(SAT, key=lambda r: -r["L"]):
    c = next((c for c in cu if c[0] >= r["L"] + 5), None)
    if c is None: c = [5990.0, []]; cu.append(c)
    c[0] -= r["L"] + 5; c[1].append(f"{r['poz']} ({tr(r['L'])})")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8}); W = lambda ax, *a, **k: ax.text(*a, **k)
with PdfPages(f"{D}/U_Kesim_Listesi_ve_Yerlesim.pdf") as pdf:
    f = plt.figure(figsize=(11.69, 8.27)); f.text(.04, .955, "VACCINO V13 Rev D üst şase – yerleşim (Ø30×2, 6061-T6)", size=13, weight="bold"); f.text(.04, .93, "Kalın: üst şase boruları. Gri: alt şase. Sol ve sağ aynadır; yandan görünüşte sol pozlar yazılıdır.", size=9)
    def ciz(ax, i, j, sec, bas):
        for p in A.profiller():
            for e in p.kati().edges(): a, b = tuple(e.start_point()), tuple(e.end_point()); ax.plot([a[i], b[i]], [a[j], b[j]], c="#cfd4da", lw=.4)
        for r in SAT:
            if not sec(r): continue
            ax.plot([r["p"][i], r["q"][i]], [r["p"][j], r["q"][j]], c="#c98a12", lw=3.2, solid_capstyle="butt"); m = (r["p"] + r["q"]) / 2; W(ax, m[i], m[j], r["poz"], color="b", size=7.5, weight="bold", ha="center", va="center", bbox=dict(fc="w", ec="none", pad=.5, alpha=.85))
        ax.set_aspect("equal"); ax.set_title(bas, size=9); ax.grid(alpha=.25); ax.tick_params(labelsize=6)
    ciz(f.add_axes([.05, .48, .9, .42]), 0, 1, lambda r: not r["ad"].endswith("_sag") and abs(r["p"][2] + r["q"][2]) > 60, "SOL YAN (x–y)")
    ciz(f.add_axes([.05, .05, .58, .38]), 0, 2, lambda r: min(r["p"][1], r["q"][1]) > 380, "ÜSTTEN (x–z), yalnız y > 380")
    ciz(f.add_axes([.68, .05, .29, .38]), 2, 1, lambda r: abs(r["p"][2] + r["q"][2]) < 60 or r["ad"].startswith("ana_halka"), "ÖNDEN (z–y): enineler ve ana halka"); pdf.savefig(f); plt.close(f)
    f = plt.figure(figsize=(11.69, 8.27)); f.text(.04, .955, f"Üst şase kesim listesi: {len(SAT)} boru, {tr(sum(r['kg'] for r in SAT), 2)} kg + 4 flanş ({tr(4 * fl.volume * 2.7e-6, 2)} kg)", size=13, weight="bold"); ax = f.add_axes([.03, .07, .94, .87]); ax.axis("off")
    t = ax.table([[r["poz"], r["ad"], tr(r["L"]), ucy(r["uc"][0]), ucy(r["uc"][1]), r["ref"], tr(r["kg"], 2)] for r in SAT], colLabels=["Poz", "Yer", "L uçtan uca", "1. uç", "2. uç", "0° çizgisinin baktığı yön (montajda)", "kg"], loc="upper center", cellLoc="center", colWidths=[.06, .22, .1, .18, .18, .2, .06]); t.auto_set_font_size(False); t.set_fontsize(7.5); t.scale(1, 1.22 * min(1, 33 / len(SAT)))
    f.text(.04, .045, "Düz: testerede tek açılı kesim (açı dikten sapma). Ağız: başka boruya oturan uç, şablonla ya da boru lazeriyle. Bütün uçların şablonu U_Sablon_1e1.pdf'te.", size=7.5); f.text(.04, .02, "6 m boylar: " + "   ".join(f"{i}) {len(c[1])} parça, artan {tr(c[0], 0)}" for i, c in enumerate(cu, 1)), size=7.5); pdf.savefig(f); plt.close(f)
def sab(ax, r, uc, x0, y0):
    """1:1 sarma şablonu; yatay = çevre (θ artışı sağa, dıştan bakış), düşey = boru ekseni. T çizgisi: düz taban."""
    t = r["t0"] if uc == 0 else r["L"] - r["t1"]; T = math.ceil((t.max() + 12) / 5) * 5; th = np.r_[TH, 2 * np.pi] * R; tt = np.r_[t, t[0]]; X = th if uc == 1 else CEV - th     # 1. uç şablonunda uç yukarı çizilir: eksen ters → sağ/sol döner
    o = np.argsort(X); X, Yk = X[o] + x0, y0 + T - tt[o]; ax.plot(X, Yk, c="k", lw=.8); ax.plot([x0, x0, x0 + CEV, x0 + CEV], [Yk[0], y0, y0, Yk[-1]], c="k", lw=.5); ax.plot([x0, x0 + CEV], [y0, y0], c="r", lw=1)
    for q, a in ((0, "0°"), (.25, "90°"), (.5, "180°"), (.75, "270°"), (1, "0°")): xq = x0 + (CEV * q if uc == 1 else CEV * (1 - q)); ax.plot([xq] * 2, [y0, y0 + 7], c="b" if q in (0, 1) else "gray", lw=.9 if q in (0, 1) else .4); W(ax, xq + (.8 if xq < x0 + CEV - 1 else -.8), y0 + 1, a, size=5.5, color="b", ha="left" if xq < x0 + CEV - 1 else "right")
    W(ax, x0 + CEV / 2, y0 + 8, f"{r['poz']}  {D1[uc]}   T = {T}", ha="center", size=8.5, weight="bold"); W(ax, x0 + CEV * .625, y0 + 3.6, ucy(r["uc"][uc]), ha="center", size=5.5); W(ax, x0 + CEV / 2, min(Yk) - 2, "kes ↑ at", ha="center", va="top", size=5.5, color="gray"); return T
with PdfPages(f"{D}/U_Sablon_1e1.pdf") as pdf:
    y = -1; ax = None; f = None
    def yeni():
        f = plt.figure(figsize=(210 / 25.4, 297 / 25.4)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 210); ax.set_ylim(0, 297); ax.axis("off")
        W(ax, 8, 289, "VACCINO V13 üst şase – 1:1 SARMA ŞABLONU", size=10, weight="bold"); W(ax, 8, 284.5, "%100 / gerçek boyutta yazdırın. Kontrol: çizgi tam 100 mm olmalı →", size=7); ax.plot([100, 200], [285.5, 285.5], c="k", lw=1); [ax.plot([q] * 2, [284, 287], c="k", lw=1) for q in (100, 200)]
        W(ax, 8, 280.5, "Yazı dışta kalacak şekilde sarın; kırmızı T çizgisi boruya dik. İki uçtaki 0° çizgisi boru boyunca AYNI doğruda olacak. T çizgileri arası uzaklık her boruda yazılı.", size=6.3); return f, ax
    for r in SAT:
        h = max(math.ceil(((r["t0"]).max() + 12) / 5) * 5, math.ceil(((r["L"] - r["t1"]).max() + 12) / 5) * 5) + 13
        if f is None or y - h < 6:
            if f is not None: pdf.savefig(f); plt.close(f)
            f, ax = yeni(); y = 276
        y -= h; T0 = sab(ax, r, 0, 8, y); T1 = sab(ax, r, 1, 108, y); r["Tm"] = r["L"] - T0 - T1
        if r["Tm"] > 0: W(ax, 105, y - 5.2, f"{r['poz']} {r['ad']}: L = {tr(r['L'])}   |   T çizgileri arası = {tr(r['Tm'])} mm   |   0° çizgisi montajda: {r['ref']}", ha="center", size=7.5, weight="bold")
        else: W(ax, 105, y - 5.2, f"{r['poz']} {r['ad']}: L = {tr(r['L'])} – kısa parça, iki şablon üst üste biner; önce bir ucu kesin, diğerini uçtan ölçün", ha="center", size=7, weight="bold")
    pdf.savefig(f); plt.close(f)
import openpyxl; from openpyxl.styles import Font
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Borular"; ws.append(["Poz", "Yer", "Kesit", "Malzeme", "Adet", "L uçtan uca", "1. uç", "2. uç", "T çizgileri arası", "0° yönü", "kg", "STEP"])
for r in SAT: ws.append([r["poz"], r["ad"], "Ø30x2", "6061-T6", 1, round(r["L"], 1), ucy(r["uc"][0]), ucy(r["uc"][1]), round(r["Tm"], 1), r["ref"], round(r["kg"], 3), r["dosya"]])
ws.append(["U-F1", "46h flanşı Ø64, 2×Ø8,5", "levha 6 mm", "6061-T6", 4, "", "", "", "", "", round(fl.volume * 2.7e-6, 3), "U-F1_46h_flans_t6_4ADET"])
for c in ws[1]: c.font = Font(bold=True)
for col in ws.columns: ws.column_dimensions[col[0].column_letter].width = min(48, max(len(str(c.value or "")) for c in col) + 2)
wb.save(f"{D}/U_Kesim_Listesi.xlsx"); open(f"{D}/OKU_BENI.md", "w").write(f"""# VACCINO V13 Rev D üst şase kesim paketi (Ø30x2, 6061-T6)
- `1_borular_STEP/`: {len(SAT)} boru, her biri ayrı STEP (U01–U{len(SAT)}). `2_flans_STEP_DXF/`: 46h sökülür boru flanşı, 4 adet, 6 mm. `3_montaj/`: üst şase ve alt + üst şase.
- `U_Kesim_Listesi.xlsx`, `U_Kesim_Listesi_ve_Yerlesim.pdf`: ölçüler, uç açıları, borunun yeri. `U_Sablon_1e1.pdf`: boruya sarılan gerçek boyutlu kesim şablonları.
- 6 m boy: {len(cu)} adet + 1 yedek önerilir. **Et 2 mm; farklı et alınırsa şablon yine geçerlidir (dış yüzeye göre), kütle ve dayanım değişir.**

## ÖNEMLİ: üst boruları alt şase kaynağından SONRA kesin
Kaynak çekmesi alt şaseyi birkaç mm oynatabilir. Alt şase tekere oturduktan sonra ayak noktaları ölçülür (ön ray x 95, ön dikme x 760, çerçeve x 838, 1150, 2150, arka ray x 2797), fark 2 mm'yi geçerse liste yenilenir. Malzeme şimdiden alınabilir.

## Şablon kullanımı
1. %100 boyutta yazdırın, 100 mm kontrol çizgisini cetvelle ölçün. 2. Yazı dışta kalacak şekilde sarın, kırmızı T çizgisi boruya dik olsun. 3. İki uçtaki 0° çizgisi boru boyunca aynı doğruda, T çizgileri arası yazılı ölçüde olsun. 4. Çizgi boyunca kesip eğeleyin. Boru lazeri varsa STEP yeterlidir.

## Kaynak sırası (öneri)
Ana halka ({", ".join(sorted(r["poz"] for r in SAT if r["ad"].startswith("ana_halka")))}) düz tezgâhta → A direkleri → tavan yanları → enineler → tavan X'i → arka. Önce bütün kafes puntalanır, sonra karşılıklı köşelerden kaynatılır.
"""); print(len(SAT), "boru, 6 m boy:", len(cu), [round(c[0]) for c in cu], "düz uç", sum(c[0] == "düz" for r in SAT for c in r["uc"]), "ağız", sum(c[0] == "ağız" for r in SAT for c in r["uc"]))
for r in SAT: print(r["poz"], r["ad"], round(r["L"], 1), "|", ucy(r["uc"][0]), "|", ucy(r["uc"][1]))
