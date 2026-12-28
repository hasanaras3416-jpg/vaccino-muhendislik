"""Markalama tablosu: her profilde hangi parça uçtan kaç mm'de başlar/biter, hangi yüze oturur + pivot kaynak mastarları (S235, DXF/STEP).
cad run --with openpyxl araclar/v13_markalama.py   (v13_kesim.py'den SONRA; poz numaralarını listeden okur)"""
import build123d as bd, numpy as np, sys, os, openpyxl; sys.path.insert(0, "src")
import alt_sase_v13 as A, ust_sase_v13 as U
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.backends.backend_pdf import PdfPages
D = "export/v13_RevD/1_ALT_SASE"; wb = openpyxl.load_workbook(f"{D}/D_Kesim_Listesi.xlsx"); no = {}
for sh, k in (("Profiller", "Yerler"), ("Plakalar", "Yerler")):
    R = list(wb[sh].iter_rows(values_only=True)); j = R[0].index(k)
    for r in R[1:]:
        for a in r[j].split(", "): no[a] = r[0]
KOM = [(a.removeprefix("plk_"), s) for a, s, _ in A.sase()] + [("ÜST " + a, s) for a, s, *_ in U.kati()]
def ornek(s):                                             # kenar noktaları
    P = []
    for e in s.edges(): P += [tuple(e.position_at(t)) for t in np.linspace(0, 1, max(2, min(24, int(e.length / 6) + 2)))]
    return np.array(P)
PT = [(a, ornek(s)) for a, s in KOM]; SAT = []
def yon(n): i = int(np.abs(n).argmax()); return (("arka", "ön"), ("üst", "alt"), ("+z", "−z"))[i][0 if n[i] > 0 else 1]
for p in A.profiller():
    i = int(np.abs(p.u).argmax()); ters = p.u[i] < 0; ref = {0: "ön uç", 1: "alt uç", 2: "sağ uç (−z)"}[i]
    for a, Q in PT:
        if a == p.ad: continue
        q = Q - p.O; x, y, z = q @ p.u, q @ p.v, q @ p.w; ic = (x > p.x0 + 2) & (x < p.x1 - 2); en = None
        for k, (c, h, o, h2, n) in enumerate(((y, p.a / 2, z, p.b / 2, p.v), (y, -p.a / 2, z, p.b / 2, -p.v), (z, p.b / 2, y, p.a / 2, p.w), (z, -p.b / 2, y, p.a / 2, -p.w))):
            m = ic & (abs(c - h) < 0.9) & (abs(o) < h2 + 0.5)
            if m.sum() >= 3 and (en is None or m.sum() > en[0]) and np.ptp(x[m]) > 2: en = (m.sum(), x[m].min(), x[m].max(), n)
        if en:
            b, s = (en[1] - p.x0, en[2] - p.x0) if not ters else (p.x1 - en[2], p.x1 - en[1])
            yz = yon(en[3]); mz = (p.O + p.u * p.x0)[2] + (p.O + p.u * p.x1)[2]
            if yz in ("+z", "−z") and abs(mz) > 100: yz = "dış yan" if (yz == "+z") == (mz > 0) else "iç yan"
            SAT.append((no[p.ad], p.ad, ref, no.get(a, "U" if a.startswith("ÜST") else "D-B01"), a, yz, round(float(b), 1), round(float(s), 1), round(p.boy, 1)))
SAT.sort(key=lambda r: (r[0], r[1], r[6]))
BAS = ["Ana profil", "Yeri", "Ölçünün başladığı uç", "Kaynayan parça", "Parçanın adı", "Oturduğu yüz", "Başlangıç (mm)", "Bitiş (mm)", "Profil boyu"]
if "Markalama" in wb.sheetnames: del wb["Markalama"]
ws = wb.create_sheet("Markalama"); ws.append(BAS); [ws.append(r) for r in SAT]
for c, w in zip("ABCDEFGHI", (10, 28, 20, 14, 34, 14, 14, 12, 12)): ws.column_dimensions[c].width = w
ws.freeze_panes = "A2"; wb.save(f"{D}/D_Kesim_Listesi.xlsx")
with PdfPages(f"{D}/D_Markalama_Tablosu.pdf") as pdf:
    for i in range(0, len(SAT), 42):
        f = plt.figure(figsize=(11.69, 8.27)); f.text(.04, .955, "VACCINO V13 alt şase Rev D – markalama tablosu", size=13, weight="bold", family="DejaVu Sans")
        f.text(.04, .93, "Ölçü, profilin yazılı ucunun EN UZUN noktasından başlar. Başlangıç–bitiş arası parçanın oturduğu yerdir. Çiz, sonra puntala. U = üst şase borusu (alt şase bitince).", size=8)
        ax = f.add_axes([.03, .03, .94, .88]); ax.axis("off"); t = ax.table([[str(v).replace(".", ",") if isinstance(v, float) else v for v in r] for r in SAT[i:i + 42]], colLabels=BAS, loc="upper center", cellLoc="center", colWidths=[.08, .19, .12, .1, .22, .09, .09, .08, .08]); t.auto_set_font_size(False); t.set_fontsize(6.8); t.scale(1, 1.02); pdf.savefig(f); plt.close(f)
M = f"{D}/4_kaynak_mastari_S235"; os.makedirs(M, exist_ok=True)
for ad, f, t, n in A.mastarlar():
    b = f.bounding_box(); f = f.moved(bd.Location((-b.min.X, -b.min.Y, 0))); s = bd.extrude(f, t).solids(); assert len(s) == 1; bd.export_step(s[0], f"{M}/{ad}_t{t:.0f}_{n}ADET.step"); x = bd.ExportDXF(unit=bd.Unit.MM); x.add_shape(f); x.write(f"{M}/{ad}_t{t:.0f}_{n}ADET.dxf"); print(ad, [round(v, 1) for v in f.bounding_box().size])
print("markalama satırı", len(SAT), "profil", len({r[1] for r in SAT}))
