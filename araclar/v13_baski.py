"""3B baskı seti. cad run araclar/v13_baski.py [cnc|plaka|sase|dugum]  → export/v13_RevC/4_BASKI_3B
cnc: 14 CNC parçası 1:1 (tabla 256 mm'ye sığmayan 1:2) · plaka: her plaka pozu 1:1 · sase: tüm şase 1:5, dolu profil/boru, poz poz · dugum: arka LF pivot köşesi 1:1 (yuvaya oturma provası)"""
import build123d as bd, sys, os, glob, re, numpy as np; sys.path.insert(0, "src")
D = "export/v13_RevC/4_BASKI_3B"; N = sys.argv[1]
def yaz(s, f, ol=1.0):
    os.makedirs(os.path.dirname(f), exist_ok=True); s = bd.scale(s, by=ol) if ol != 1 else s; b = s.bounding_box(); s = s.moved(bd.Location((-b.center().X, -b.center().Y, -b.min.Z))); bd.export_stl(s, f, tolerance=0.05, angular_tolerance=0.2); return [round(v, 1) for v in b.size]
def yatir(s):                                           # en kısa zarf boyu yukarı, uzun boy tablada
    b = s.bounding_box().size; i = int(np.argmin([b.X, b.Y, b.Z])); return s if i == 2 else s.rotate(bd.Axis.Y if i == 0 else bd.Axis.X, 90)
if N == "cnc":
    for f in sorted(glob.glob("export/v13_RevC/3_CNC/STEP/*.step")):
        s = bd.import_step(f).solids()[0]; b = sorted(s.bounding_box().size, reverse=True); a = os.path.basename(f)[:-5]; sig = b[0] <= 250 and b[1] <= 250
        if sig: yaz(yatir(s), f"{D}/1_CNC_1e1/{a}.stl")
        if not sig or b[0] > 150: yaz(yatir(s), f"{D}/2_CNC_1e2_yarim/{a}.stl", .5)
        print(a, [round(v) for v in b], "1:1" if sig else "yalnız 1:2")
if N == "plaka":
    for f in sorted(glob.glob("export/v13_RevC/1_ALT_SASE/2_plakalar_STEP_DXF/*.step") + glob.glob("export/v13_RevC/1_ALT_SASE/4_kaynak_mastari_S235/*.step")):
        s = bd.import_step(f).solids()[0]; b = s.bounding_box().size; s = s.rotate(bd.Axis.Z, 45) if max(b.X, b.Y) > 250 else s; print(os.path.basename(f), yaz(s, f"{D}/3_plakalar_1e1/{os.path.basename(f)[:-5]}.stl"))
if N == "sase":
    import alt_sase_v13 as A, ust_sase_v13 as U, openpyxl; O = 0.2; no = {}
    for r in list(openpyxl.load_workbook("export/v13_RevC/1_ALT_SASE/C_Kesim_Listesi.xlsx")["Profiller"].iter_rows(values_only=True))[1:]:
        for a in r[12].split(", "): no[a] = (r[0], r[3])
    P = {}
    for p in A.profiller(): P.setdefault(no[p.ad], p)
    for (k, n), p in sorted(P.items()):
        s = bd.extrude(bd.make_face(bd.Polyline(*[(x[0], x[1]) for x in p.dis], close=True)), amount=p.b); yaz(s.solids()[0], f"{D}/4_sase_1e5/alt/{k}_{n}ADET.stl", O)
    U.ET = 14.0                                           # 1:5'te 2 mm et 0,4 mm kalır, basılmaz → boru dolu (dış şekil ve kurt ağzı aynı)
    ad = {re.match(r"(U\d+)_O30x2_L[\d.]+_(.*)\.step", os.path.basename(f)).groups()[::-1] for f in glob.glob("export/v13_RevC/2_UST_SASE/1_borular_STEP/*.step")}; ad = dict(ad)
    for a, s, *_ in U.kati(): yaz(yatir(s), f"{D}/4_sase_1e5/ust/{ad[a]}_{a}.stl", O)
    print(len(P), "alt poz,", len(glob.glob(f"{D}/4_sase_1e5/ust/*.stl")), "boru")
if N == "dugum":
    import alt_sase_v13 as A; K = bd.Box(190, 80, 100).moved(bd.Location((2380, 0, 230))); g = None
    for a, s, t in A.sase():
        if t == "profil":
            q = s & K; q = [x for x in (q.solids() if q is not None else []) if x.volume > 50]
            for x in q: g = x if g is None else g + x
    v = max(g.solids(), key=lambda x: x.volume); print("düğüm", yaz(v.rotate(bd.Axis.X, 90), f"{D}/5_pivot_kosesi_1e1/arka_LF_sol_profil_kesiti.stl"))
