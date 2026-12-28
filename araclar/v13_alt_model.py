"""Alt şase ↔ üst şase düğümlerinin katı FEA'sı. Kesilen her kola kirişten gelen gerçek kuvvet + moment, 25 mm rijit başlık + 4 göbek üzerinden verilir.
cad run --with scipy araclar/v13_alt_model.py AD   → out/v13/dugum/AD.step + sonuç (en büyük kol ankastre, diğerleri yüklü)"""
import build123d as bd, numpy as np, json, sys, os, re, subprocess, shutil; sys.path.insert(0, "src")
import alt_sase_v13 as A, ust_sase_v13 as U
O = os.environ.get("CIK", "out/v13/dugum"); K = lambda x0, x1, y0, y1, z0, z1: bd.Box(x1-x0, y1-y0, z1-z0).moved(bd.Location(((x0+x1)/2, (y0+y1)/2, (z0+z1)/2)))
M = {"M1_halka_ayagi": ((2050, 2235, -30, 150, 390, 530), "3g_cukur"), "M2_on_capraz_ayagi": ((-20, 330, 150, 345, 215, 320), "3g_cukur+0.8g_fren"),
     "M3_A_diregi_ayagi": ((1080, 1250, -30, 150, 400, 530), "3g_cukur"), "M4_cati_dugumu": ((2060, 2260, 780, 930, 180, 380), "700N_31"),
     "M5_arka_ayak": ((2650, 2830, 200, 420, 200, 280), "3g_cukur"),
     "M6_arka_ust": ((2200, 2490, 100, 280, 140, 340), "3g_cukur+0.8g_fren"), "M8_on_ust": ((412, 570, 100, 280, 140, 340), "3g_cukur+0.8g_fren"), "M9_on_LR": ((470, 610, -60, 120, 140, 340), "3g_cukur+0.8g_fren"), "M10_X_orta": ((1590, 1710, -40, 40, -70, 70), "3g_cukur+0.8g_fren"),
     "M7_arka_LF": ((2298, 2510, -60, 120, 130, 340), "3g_cukur+0.8g_fren"),
     "M11_toe": ((2590, 2640, 45, 150, 200, 320), "3g_cukur+0.8g_fren")}
# kutunun içinde etkiyen pivot yükleri (nokta); M6/M7: yuvalar kaynakla dolu sayılır (v13_dugum_fea.py ile aynı)
PIV = {"M6_arka_ust": ("SH_U", "UF"), "M7_arka_LF": ("LF",), "M8_on_ust": ("SH_U", "UR"), "M9_on_LR": ("LR",), "M11_toe": ("TRi",)}.get(sys.argv[1], ())
if PIV: A.dikmede = lambda *a: True; _dk = A.dis_kulak; A.dis_kulak = lambda *a, cent=None, **k: _dk(*a, **k)
kut, dur = M[sys.argv[1]]; n = sys.argv[1]; IC = json.load(open("out/v13/cubuk_ic_kuvvet.json")); B = K(*kut); lo, hi = np.array(kut[::2], float), np.array(kut[1::2], float)
PR = {p.ad: p for p in A.profiller()}; UK = {k: a for a, s, l, k in U.kati(True)} if False else {}
kat = [(a, s) for a, s, t in A.sase()] + [("ust_" + a, s) for a, s, _, _ in U.kati()]
par = {}
for a, s in kat:
    b = s.bounding_box()
    if any(getattr(b.max, c) < l or getattr(b.min, c) > h for c, l, h in zip("XYZ", lo, hi)): continue
    q = s & B; q = [x for x in (q.solids() if q is not None else []) if x.volume > 50]
    for i, x in enumerate(q): par[a + (f"~{i}" if i else "")] = x
if PIV:                                                   # eğik amortisör kulağı ↔ plaka kaynak dolgusu
    for a, x in list(par.items()):
        if "amortisor" in a and "kulak" in a:
            yk = 209.0 if n.startswith(("M8", "M9")) else 205.0; al = (x & K(0, 4000, 0, yk - 4, -400, 400)).solids()[0]; f = max((q for q in al.faces() if abs(q.center().Y - (yk - 4)) < .01), key=lambda q: q.area); par[a] = (al + bd.extrude(f, amount=5, dir=(0, 1, 0))).solids()[0]
if n in ("M7_arka_LF", "M9_on_LR"):                       # ağ örücü zarf kulağın yay/teğet kırıntılarında takılıyor: aynı kök + delik, uç sade çokgen
    pv = np.array((A.ON if n[1] == "9" else A.AR)[PIV[0]], float); yp, zp = pv[1], pv[2]
    for a, x in list(par.items()):
        if "_kulak_" in a and ("arka_LF" in a or "on_LR" in a):
            b = x.bounding_box(); w = bd.Polyline((b.min.X, -31, 265), (b.min.X, -31, 268), (b.min.X, yp - 12, zp + 14), (b.min.X, yp + 12, zp + 14), (b.min.X, 31, 268), (b.min.X, 31, 265), close=True)
            q = bd.extrude(bd.make_face(w), amount=b.max.X - b.min.X, dir=(1, 0, 0)).solids()[0]
            par[a] = (q - bd.Cylinder(5.1, 40, rotation=(0, 90, 0)).moved(bd.Location((x.center().X, yp, zp)))).solids()[0]
def cik(p0, p1):                                          # eleman kutudan çıkıyorsa: (çıkış noktası, içteki uç 0/1)
    i0, i1 = [bool(np.all(p > lo) and np.all(p < hi)) for p in (p0, p1)]
    if i0 == i1: return None
    a, b = (p0, p1) if i0 else (p1, p0); d = b - a; t = min((((hi if d[k] > 0 else lo)[k] - a[k]) / d[k]) for k in range(3) if abs(d[k]) > 1e-9); return a + t * d, (0 if i0 else 1)
if dur.startswith("700N"): durlar = [d for d in IC if d.startswith(dur)]
else: durlar = [dur]
KOL = []
for j, e in enumerate(IC[durlar[0]]):
    p0, p1 = np.array(e["p0"]), np.array(e["p1"]); c = cik(p0, p1)
    if c: KOL.append((j, e["ad"], c[0], c[1], (p1 - p0) / np.linalg.norm(p1 - p0) * (1 if c[1] == 0 else -1)))
def kol_kuvvet(d, j, c, ic):                              # iç tarafta kalan parçaya kesitte etkiyen kuvvet/moment
    e = IC[d][j]; f = np.array(e["f"]); o = 6 if ic == 0 else 0; x = np.array(e["p1"] if ic == 0 else e["p0"]); F, Mo = f[o:o+3], f[o+3:o+6]; return F, Mo + np.cross(x - c, F)
YON = [np.eye(3)[k] * s for k in range(3) for s in (1, -1)]; GOB = []; T = None
for a, x in par.items(): T = x if T is None else T + x
for j, ad, c, ic, u in KOL:
    q = min(YON, key=lambda y: min(abs((hi if y.sum() > 0 else lo)[int(np.abs(y).argmax())] - c[int(np.abs(y).argmax())]), 1e9)); pl = bd.Plane(origin=tuple(c), z_dir=tuple(q)); X_, Y_ = np.array(tuple(pl.x_dir)), np.array(tuple(pl.y_dir))
    T = T + pl.location * bd.Box(64, 64, 25, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)); bo = []
    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        T = T + pl.location * (bd.Cylinder(6, 8, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((22 * sx, 22 * sy, 25)))); bo.append(c + X_ * 22 * sx + Y_ * 22 * sy + q * 33)
    GOB.append(bo)
T = T.clean() if hasattr(T, "clean") else T; S = T.solids(); print(n, "katı", [round(s.volume / 1e3, 1) for s in S], "kol", [(k[1], k[2].round(0).tolist()) for k in KOL], flush=True); S = sorted(S, key=lambda v: -v.volume); assert len(S) == 1 or S[1].volume < .03 * S[0].volume   # kutuda kopuk kalan küçük plaka ucu atılır
bd.export_step(bd.Solid(S[0].wrapped), f"{O}/{n}.step")
t = subprocess.run(["cad", "step", "solve", f"{O}/{n}.step"], capture_output=True, text=True).stdout
FA = [(m[0], np.array([float(m[2]), float(m[3]), float(m[4])])) for m in re.findall(r"(\S*(?:/)?face \d+)\s+([\d.e+]+) mm\^2\s+at \(([-\d.]+), ([-\d.]+), ([-\d.]+)\)", t)]
yuz = lambda p: min(FA, key=lambda f: np.linalg.norm(f[1] - p))[0] if min(np.linalg.norm(f[1] - p) for f in FA) < 0.2 else None
FY = [[yuz(p) for p in bo] for bo in GOB]; assert all(all(f) for f in FY), FY
sab = max(range(len(KOL)), key=lambda i: (KOL[i][1].startswith("cerceve") or "ray" in KOL[i][1] or "halka" in KOL[i][1], -abs(KOL[i][2][0])))
W = [];                                                     # kaynak çizgileri
ad = list(par)
for a in ad:
    for b in ad:
        if a == b: continue
        ba, bb = par[a].bounding_box(), par[b].bounding_box()
        if any(getattr(ba.max, k) < getattr(bb.min, k) - 1 or getattr(bb.max, k) < getattr(ba.min, k) - 1 for k in "XYZ"): continue
        for e in par[a].edges():
            for u in np.linspace(0, 1, max(3, int(e.length / 3))):
                p = e.position_at(u)
                if par[b].distance_to(bd.Vertex(p)) < 0.05: W.append([p.X, p.Y, p.Z])
json.dump(dict(kaynak=np.round(W, 2).tolist(), lo=lo.tolist(), hi=hi.tolist()), open(f"{O}/{n}.json", "w"))
YP = []
for k in PIV:                                             # pivot delik silindirleri: SH_U 10 mm kulak, diğerleri 6 mm
    p = np.array((A.ON if n.startswith(("M8", "M9")) else A.AR)[k], float); tol = 9 if k == "SH_U" else .4; al = np.pi * 10.2 * (10 if k == "SH_U" else 8 if k == "TRi" else 6)
    r = [m[0] for m in re.findall(r"(\S*(?:/)?face \d+)\s+([\d.e+]+) mm\^2\s+at \(([-\d.]+), ([-\d.]+), ([-\d.]+)\)\s+cylinder", t) if abs(float(m[1]) - al) < 5 and abs(float(m[2]) - p[0]) < 35 and abs(float(m[3]) - p[1]) < tol and abs(float(m[4]) - p[2]) < tol]
    assert len(r) == 2, (k, r); YP.append((k, r))
def coz(d):
    L = [dict(faces=r, type="force", vector_N=[0, 0, 2000] if k == "TRi" else json.load(open("out/v13/pivot_yukleri.json"))[("on|" if n.startswith(("M8", "M9")) else "arka|") + d][k]) for k, r in YP]
    for i, (j, ad_, c, ic, u) in enumerate(KOL):
        if i == sab: continue
        F, Mo = kol_kuvvet(d, j, c, ic); E = np.zeros((6, 12))
        for k, p in enumerate(GOB[i]): r = p - c; E[:3, 3*k:3*k+3] = np.eye(3); E[3:, 3*k:3*k+3] = [[0, -r[2], r[1]], [r[2], 0, -r[0]], [-r[1], r[0], 0]]
        f = np.linalg.lstsq(E, np.r_[F, Mo], rcond=None)[0].reshape(4, 3); L += [dict(faces=[FY[i][k]], type="force", vector_N=f[k].round(4).tolist()) for k in range(4)]
    json.dump(dict(fixtures=[dict(faces=FY[sab], type="fixed")], loads=L, material=dict(name="6061-T6", E_MPa=68900, nu=0.33, yield_MPa=240, density_t_per_mm3=2.7e-9), mesh=dict(size_mm=float(os.environ.get("AG", "4.0"))), margin=1), open(f"{O}/{n}_{d}.json", "w"))
    out = f"{O}/{n}_{d}_s"; shutil.rmtree(out, ignore_errors=True); r = subprocess.run(["cad", "step", "solve", f"{O}/{n}.step", "--study", f"{O}/{n}_{d}.json", "--out", out, "--json"], capture_output=True, text=True); print(d, r.returncode, (r.stdout + r.stderr)[-250:] if not os.path.exists(out + "/result.json") else "tamam", flush=True)
for d in durlar: coz(d)
