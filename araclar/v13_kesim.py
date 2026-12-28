"""V13 alt şase kesim paketi: her profil/plaka pozisyonu için ayrı STEP (plakada DXF de), ölçülü pafta PDF, xlsx liste, 6 m yerleşim.
cad run --with openpyxl araclar/v13_kesim.py"""
import build123d as bd, sys, os, csv, json, shutil, math; sys.path.insert(0, "src")
import numpy as np, alt_sase_v13 as A
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.backends.backend_pdf import PdfPages
SET = "A" if A.KZ == 600 else "D"; GEN = int(2 * A.KZ + 30); D = "export/v13_RevD/1_ALT_SASE" if SET == "D" else f"export/v13_alt_sase/KESIM_{SET}_kabin{GEN}"
shutil.rmtree(D, ignore_errors=True); [os.makedirs(f"{D}/{x}") for x in ("1_profiller_STEP", "2_plakalar_STEP_DXF", "3_montaj")]
RHO = 2.7e-6; tr = lambda v, n=1: f"{v:.{n}f}".replace(".", ",")
P = A.profiller(); G = {}
for p in P: G.setdefault(p.imza(), []).append(p)
GR = sorted(G.values(), key=lambda g: (-g[0].a * g[0].b, -g[0].boy)); satir = []; no = {}
def ac(p): return [" + ".join(f"{tr(abs(t))}°" for t, w in e) for e in p.uclar()]
def ayni(p, q):                                         # aynı pozisyondaki parçalar gerçekten eş mi: hacim + boy + boylar
    return abs(p.yerel().volume - q.yerel().volume) < 0.5 and abs(p.boy - q.boy) < 0.01
# poz kodları kilitli: 27 Ara Rev D paketiyle aynı şekil = aynı kod; yeni/değişen parça yeni numara (kesilmiş parçalar geçerli kalsın)
ESKI = json.load(open("araclar/v13_poz_kodlari.json")); KULL = set(); YENI = {"P": max(int(k[3:]) for k in ESKI if k[2] == "P"), "L": max(int(k[3:]) for k in ESKI if k[2] == "L")}; DEG = []
def kod(tip, adlar, esit):
    for k, e in ESKI.items():
        if k[2] == tip and k not in KULL and esit(e) and set(e["yerler"]) & set(adlar): break
    else: YENI[tip] += 1; k = f"D-{tip}{YENI[tip]:02d}"; DEG.append(("YENİ", k, len(adlar), adlar)); return k
    KULL.add(k)
    if e["adet"] != len(adlar): DEG.append(("ADET", k, f"{e['adet']} → {len(adlar)}", sorted(set(adlar) ^ set(e["yerler"]))))
    return k
for i, g in enumerate(GR, 1):
    p = g[0]; assert all(ayni(p, q) for q in g[1:]), p.ad
    kes = "30x50x2" if {p.a, p.b} == {30.0, 50.0} else "30x30x2"; k = kod("P", [q.ad for q in g], lambda e: e["kesit"] == kes and abs(e["boy"] - p.boy) < .11 and abs(e["kg"] - p.yerel().volume * RHO) < .0011 and sorted(e["uc"]) == sorted(ac(p))); f = f"{k}_{kes}_L{p.boy:.1f}_{len(g)}ADET.step"
    s = p.yerel()
    if p.ad.startswith("motor_kizagi"):                      # P1 cıvataları: iki yan yüzden boydan boya 2 × Ø13, uçtan 19 mm, eksende
        for x in (19, p.boy - 19): s = (s - bd.Cylinder(6.5, 60).moved(bd.Location((x, 0, 0)))).solids()[0]
    s.label = k; bd.export_step(s, f"{D}/1_profiller_STEP/{f}")
    b = bd.import_step(f"{D}/1_profiller_STEP/{f}"); bb = b.bounding_box(); assert abs(bb.size.X - p.boy) < 0.02 and abs(b.volume - s.volume) < 0.5 and len(b.solids()) == 1, f
    e0, e1 = ac(p); kuz = p.boylar(); mz = "düz (dik) kesim" if all(t == 0 for e in p.uclar() for t, w in e) else ("tek düzlem açılı" if max(len(e) for e in p.uclar()) == 1 else "uçta iki düzlem")
    satir.append(dict(poz=k, kesit=kes, adet=len(g), boy=round(p.boy, 1), uc1=e0, uc2=e1, kenar_ust=round(kuz[0], 1), kenar_alt=round(kuz[1], 1), kesim=mz, acili_yuz=f"{p.a:.0f} mm", kg=round(s.volume * RHO, 3), yerler=", ".join(q.ad for q in g), dosya=f, p=p))
    for q in g: no[q.ad] = k
# plakalar
def pimza(q):                                          # çevirince (ayna) aynı olan plakalar tek poz
    f = q.yuz; o = f.outer_wire(); c = f.center(); r = sorted(round((v.center() - c).length, 1) for v in o.vertices()); d = sorted(round((w.bounding_box().center() - c).length, 1) for w in f.inner_wires())
    return (q.t, round(f.area), round(o.length, 1), tuple(r), tuple(d))
H = {}
for q in A.plakalar(): H.setdefault(pimza(q), []).append(q)
ps = []
for i, g in enumerate(sorted(H.values(), key=lambda g: (g[0].t, -g[0].yuz.area)), 1):
    q = g[0]; s = q.yerel(); bb = q.yuz.bounding_box(); k = kod("L", [r.ad for r in g], lambda e: e["t"] == q.t and abs(e["kg"] - s.volume * RHO) < .0006 and sorted((round(e["en"]), round(e["boy"]))) == sorted((round(bb.size.X), round(bb.size.Y)))); s = s.moved(bd.Location((-bb.min.X, -bb.min.Y, 0))); s.label = k; ad = f"{k}_t{q.t:.0f}_{len(g)}ADET"
    bd.export_step(s, f"{D}/2_plakalar_STEP_DXF/{ad}.step"); x = bd.ExportDXF(unit=bd.Unit.MM); x.add_shape(q.yuz.moved(bd.Location((-bb.min.X, -bb.min.Y, 0)))); x.write(f"{D}/2_plakalar_STEP_DXF/{ad}.dxf")
    ps.append(dict(poz=k, t=q.t, adet=len(g), en=round(bb.size.X, 1), boy=round(bb.size.Y, 1), kg=round(s.volume * RHO, 3), yerler=", ".join(r.ad for r in g), g=q, dosya=ad))
    for r in g: no[r.ad] = k
DEG += [("ÇIKTI", k, e["adet"], e["yerler"]) for k, e in ESKI.items() if k not in KULL]; satir.sort(key=lambda r: r["poz"]); ps.sort(key=lambda r: r["poz"]); json.dump(DEG, open("out/v13/revD_fark.json", "w"), ensure_ascii=False, indent=1); [print(*d) for d in DEG]
bd.export_step((bd.Cylinder(6.5, 30) - bd.Cylinder(4.25, 40)).solids()[0], f"{D}/2_plakalar_STEP_DXF/{SET}-B01_motor_burcu_O13x8.5_L30_4ADET.step")
S = A.sase()
for a, s, t in S: s.label = (no.get(a.removeprefix("plk_"), f"{SET}-B01") + " " + a)
bd.export_step(bd.Compound(children=[s for _, s, _ in S], label=f"alt_sase_{SET}"), f"{D}/3_montaj/alt_sase_{SET}_montaj.step")
# 6 m yerleşim (testere 3 mm, uç temizleme 10 mm)
yer = {}
for kes in ("30x50x2", "30x30x2"):
    L = sorted([(r["boy"], r["poz"]) for r in satir if r["kesit"] == kes for _ in range(r["adet"])], reverse=True); cu = []
    for b, k in L:
        c = next((c for c in cu if c["kalan"] >= b + 3), None)
        if c is None: c = dict(kalan=5990.0, par=[]); cu.append(c)
        c["kalan"] -= b + 3; c["par"].append(f"{k} ({tr(b)})")
    yer[kes] = cu
# ---- PDF
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8}); W = lambda ax, *a, **k: ax.text(*a, **k)
def parca_ciz(ax, r):
    p = r["p"]; L = p.boy; h = p.a / 2; Z = 105.0; bol = L > 300; f = (lambda x: x if x <= Z else (x - L + 2 * Z + 60 if x >= L - Z else Z + 30)) if bol else (lambda x: x * 270 / max(L, 270))
    V = [(q[0] - p.x0, q[1]) for q in p.dis]; I = [(q[0] - p.x0, q[1]) for q in p.ic]; T = f(L)
    for Q, st in ((V, dict(c="k", lw=1.3)), (I, dict(c="k", lw=.6, ls="--"))):
        for i in range(len(Q)):
            a, b = Q[i], Q[(i + 1) % len(Q)]
            if bol and abs(a[1] - b[1]) < 1e-6 and min(a[0], b[0]) < Z and max(a[0], b[0]) > L - Z:
                x0, x1 = sorted((a[0], b[0])); ax.plot([f(x0), Z + 22], [a[1]] * 2, **st); ax.plot([Z + 38, f(x1)], [a[1]] * 2, **st)
            else: ax.plot([f(a[0]), f(b[0])], [a[1], b[1]], **st)
    if bol: [ax.plot([Z + x - 3, Z + x + 3], [-h - 5, h + 5], c="k", lw=.7) for x in (22, 38)]
    def olcu(x0, x1, y, t, kal=False): ax.annotate("", (f(x0), y), (f(x1), y), arrowprops=dict(arrowstyle="<->", lw=.8)); W(ax, (f(x0) + f(x1)) / 2, y + 2, t, ha="center", va="bottom", weight="bold" if kal else None, size=10 if kal else 8)
    for s, y in ((1, h + 14), (-1, -h - 24)):
        xs = [q[0] for q in V if abs(q[1] - s * h) < 1e-6]
        if len(xs) > 1 and abs(max(xs) - min(xs) - L) > .05: olcu(min(xs), max(xs), y, tr(max(xs) - min(xs)))
    olcu(0, L, h + 34, f"L = {tr(L)}", True); [ax.plot([f(x)] * 2, [-h, h + 38], c="gray", lw=.4) for x in (0, L)]
    for q in V:                                          # iki düzlemli uçta kırılma noktası konumu
        if abs(abs(q[1]) - h) > .05: u = q[0] if q[0] < L / 2 else L - q[0]; W(ax, f(q[0]) + (6 if q[0] < L / 2 else -6), q[1], f"uçtan {tr(u)}\nüst yüzden {tr(h - q[1])}", ha="left" if q[0] < L / 2 else "right", va="center", size=6.5, color="b")
    for j, e in enumerate(p.uclar()): W(ax, -8 if j == 0 else T + 8, 0, "\n".join((f"{tr(abs(t))}°" if t else "0° (dik)") for t, w in e), ha="right" if j == 0 else "left", va="center", color="r", weight="bold", size=9)
    ox = T + 75; [ax.add_patch(plt.Rectangle((ox + d, -h + d), p.b - 2 * d, p.a - 2 * d, fill=False, lw=1)) for d in (0, 2)]; W(ax, ox + p.b / 2, -h - 4, f"{p.b:.0f}", ha="center", va="top"); W(ax, ox + p.b + 3, 0, f"{p.a:.0f}", va="center")
    ax.set_xlim(-60, 440); ax.set_ylim(-68, 78); ax.set_aspect("equal"); ax.axis("off")
    W(ax, -58, 72, f"{r['poz']}", size=15, weight="bold", va="top"); W(ax, 5, 72, f"{r['kesit']}  6061-T6     ADET: {r['adet']}     {tr(r['kg'],2)} kg/adet     {r['kesim']}", size=10, va="top"); W(ax, -58, -h - 34, ("DELİK: 2 × Ø13 boydan boya, her uçtan 19 mm, yüz ortasında; içine D-B01 burç kaynar.  " if "motor_kizagi" in r["yerler"] else "") + "Yer: " + r["yerler"], size=6.5, va="top", wrap=True)
PAFTA = f"{D}/{SET}_Olculu_Kesim_Paftasi.pdf"
def sayfa(b, alt=""):
    f = plt.figure(figsize=(11.69, 8.27)); f.text(.04, .955, f"VACCINO V13 alt şase – Rev {SET} (kabin dış genişliği {GEN} mm) · 28.12.2026", size=13, weight="bold"); f.text(.04, .93, b, size=9.5); f.text(.04, .02, alt or "Ölçüler mm, net (kaynak boşluğu eklenmedi). Açı: dik kesimden sapma (0° = dik). Kesik çizgi = iç yüzey (et 2). Genel tolerans: boy ±0,5 · açı ±0,3° [öneri]", size=7.5); return f
YR = {p.ad: p for p in P}
def yerlesim(ax, sec, i, j, bas):
    for ad, p in YR.items():
        if not sec(ad, p): continue
        k = p.kati()
        for e in k.edges(): a, b = e.start_point(), e.end_point(); ax.plot([tuple(a)[i], tuple(b)[i]], [tuple(a)[j], tuple(b)[j]], c="#777", lw=.5)
        m = p.O + p.u * (p.x0 + p.x1) / 2; W(ax, m[i], m[j], no[ad].split("-")[1], color="r", size=8, weight="bold", ha="center", va="center", bbox=dict(fc="w", ec="none", pad=.6, alpha=.85))
    ax.set_aspect("equal"); ax.set_title(bas, size=9); ax.tick_params(labelsize=6); ax.grid(alpha=.25)
with PdfPages(PAFTA) as pdf:
    f = sayfa("Yerleşim: hangi poz nereye. Koordinat: x geriye, y yukarı, z sola (mm).")
    ax = f.add_axes([.05, .40, .92, .50]); yerlesim(ax, lambda a, p: p.bolge in ("taban", "motor"), 0, 2, "TABAN + motor kızağı (y 216) – üstten (x–z)")
    for q, (x0, w), b, t in (("on_kule", (.05, .30), "ÖN KULE sol yan (x–y); sağ aynısı", "sol"), ("arka_kule", (.37, .30), "ARKA KULE sol yan (x–y); sağ aynısı", "sol")):
        yerlesim(f.add_axes([x0, .07, w, .28]), lambda a, p: p.bolge == q and a.endswith(t), 0, 1, b)
    ax = f.add_axes([.70, .07, .28, .28]); ax.axis("off"); W(ax, 0, 1, "Kule üst enineleri (z ±235 arası, dik kesim):\n" + "\n".join(f"  {no[a]}  {a}   y merkez {p.O[1]:.0f}" for a, p in YR.items() if "ust_enine" in a) + "\n\nEninelerin yüksekliği (merkez y):\n  x 175 ve x 243,6: y = +10 (üstü çerçeveyle aynı hiza)\n  diğer taban parçaları: y = 0 (çerçeve ortası)\n\nArka yan kiriş merkezi y 236 · ön üst ray merkezi y 240", va="top", size=7.5); pdf.savefig(f); plt.close(f)
    f = sayfa(f"Kesim listesi: {len(satir)} poz, {len(P)} parça, {tr(sum(r['kg']*r['adet'] for r in satir))} kg"); ax = f.add_axes([.03, .05, .94, .86]); ax.axis("off")
    t = ax.table([[r["poz"], r["kesit"], r["adet"], tr(r["boy"]), r["uc1"], r["uc2"], tr(r["kenar_ust"]), tr(r["kenar_alt"]), r["acili_yuz"], r["kesim"], tr(r["kg"], 2)] for r in satir], colLabels=["Poz", "Kesit", "Adet", "L (uçtan uca)", "1. uç açı", "2. uç açı", "Üst kenar", "Alt kenar", "Açının\ngöründüğü yüz", "Kesim", "kg/adet"], loc="upper center", cellLoc="center", colWidths=[.07, .08, .05, .1, .13, .13, .08, .08, .1, .13, .07]); t.auto_set_font_size(False); t.set_fontsize(8); t.scale(1, min(1.45, 38 / len(satir))); [t[0, c].set_height(t[0, c].get_height() * 1.5) for c in range(11)]; pdf.savefig(f); plt.close(f)
    for i in range(0, len(satir), 3):
        f = sayfa("Profil ölçüleri (profilin açılı kesimin göründüğü yüzünden bakış; uzun parçalar kırılarak çizildi)")
        for j, r in enumerate(satir[i:i + 3]): parca_ciz(f.add_axes([.03, .63 - .29 * j, .94, .285]), r)
        pdf.savefig(f); plt.close(f)
    f = sayfa("6 m boya yerleşim (testere payı 3 mm, baş temizleme 10 mm) – öneri"); y = .88
    for kes, cu in yer.items():
        f.text(.04, y, f"{kes}: {len(cu)} boy", weight="bold", size=10); y -= .025
        for n, c in enumerate(cu, 1):
            tx = " + ".join(c["par"]); L = [tx[i:i + 175] for i in range(0, len(tx), 175)]; f.text(.05, y, f"{n}) " + "\n     ".join(L) + f"   → artan {tr(c['kalan'],0)}", size=7, va="top"); y -= .018 * (len(L)) + .008
        y -= .02
    pdf.savefig(f); plt.close(f)
    for i in range(0, len(ps), 9):
        f = sayfa("Plakalar (lazer/su jeti, 6061-T6; kontur DXF'te)", "Delikler Ø10,2 (M10) ve Ø8,5 (M8). Ölçüler: dış zarf. Delik konumu sol alt köşeden (x; y). Ayna gereken yerde plaka ters çevrilir. Kontur için DXF esas alınır.")
        for j, r in enumerate(ps[i:i + 9]):
            ax = f.add_axes([.04 + .32 * (j % 3), .67 - .30 * (j // 3), .28, .19]); fc = r["g"].yuz; b = fc.bounding_box()
            for e in fc.edges(): q = [e.position_at(u) for u in np.linspace(0, 1, 2 if e.geom_type == bd.GeomType.LINE else 40)]; ax.plot([v.X - b.min.X for v in q], [v.Y - b.min.Y for v in q], c="k", lw=1)
            for w in fc.inner_wires(): c = w.bounding_box().center(); ax.plot(c.X - b.min.X, c.Y - b.min.Y, 'b+', ms=5); ax.annotate(f"Ø{tr(w.bounding_box().size.X)} @ ({tr(c.X-b.min.X)}; {tr(c.Y-b.min.Y)})", (c.X - b.min.X, c.Y - b.min.Y), **(dict(xytext=(.5, 1.01), textcoords="axes fraction", ha="center", va="bottom") if len(fc.inner_wires()) == 1 else dict(xytext=(5 if c.X - b.min.X < b.size.X / 2 else -5, 0), textcoords="offset points", ha="left" if c.X - b.min.X < b.size.X / 2 else "right", va="center")), size=7 if len(fc.inner_wires()) == 1 else 5.5, color="b")
            ax.set_aspect("equal"); ax.margins(.12); ax.tick_params(labelsize=6); ax.set_title(f"{r['poz']}  t={r['t']:.0f}  ADET {r['adet']}  {tr(r['en'])}×{tr(r['boy'])}", size=9, weight="bold", pad=13); ax.set_xlabel(r["yerler"][:62] + ("…" if len(r["yerler"]) > 62 else ""), size=5.5)
        pdf.savefig(f); plt.close(f)
# ---- xlsx
import openpyxl; from openpyxl.styles import Font
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Profiller"
def tablo(ws, bas, rows):
    ws.append(bas); [ws.append(r) for r in rows]
    for c in ws[1]: c.font = Font(bold=True)
    for col in ws.columns: ws.column_dimensions[col[0].column_letter].width = min(60, max(len(str(c.value or "")) for c in col) + 2)
tablo(ws, ["Poz", "Kesit", "Malzeme", "Adet", "L uçtan uca (mm)", "1. uç açı (dikten)", "2. uç açı (dikten)", "Üst kenar", "Alt kenar", "Açının göründüğü yüz", "Kesim", "kg/adet", "Yerler", "STEP"], [[r["poz"], r["kesit"], "6061-T6", r["adet"], r["boy"], r["uc1"], r["uc2"], r["kenar_ust"], r["kenar_alt"], r["acili_yuz"], r["kesim"], r["kg"], r["yerler"], r["dosya"]] for r in satir])
tablo(wb.create_sheet("Plakalar"), ["Poz", "Kalınlık", "Malzeme", "Adet", "En", "Boy", "kg/adet", "Yerler", "Dosya"], [[r["poz"], r["t"], "6061-T6", r["adet"], r["en"], r["boy"], r["kg"], r["yerler"], r["dosya"]] for r in ps])
tablo(wb.create_sheet("6m yerlesim"), ["Kesit", "Boy no", "Parçalar", "Artan (mm)"], [[k, n, " + ".join(c["par"]), round(c["kalan"])] for k, cu in yer.items() for n, c in enumerate(cu, 1)])
wb.save(f"{D}/{SET}_Kesim_Listesi.xlsx")
assert sum(r["adet"] for r in satir) == len(P)
print(SET, "poz", len(satir), "profil", len(P), "plaka poz", len(ps), "adet", sum(r["adet"] for r in ps), "| boylar:", {k: len(c) for k, c in yer.items()}, "| m:", {k: round(sum(r["boy"] * r["adet"] for r in satir if r["kesit"] == k) / 1000, 1) for k in yer})
for r in satir: print(r["poz"], r["kesit"], r["adet"], r["boy"], "|", r["uc1"], "|", r["uc2"], "|", r["kenar_ust"], r["kenar_alt"], r["kesim"], "|", r["yerler"][:70])
