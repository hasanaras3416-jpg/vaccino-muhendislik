"""V13 salıncaklar (28 Ara 2026): imal edilebilir parçalardan kurulu dört kaynaklı salıncak, sol köşe, araç koordinatı (sağ = z aynası).
Hardpoint: out/susp_kinematik_v5.json (değişmez). Kol eksenleri rotil merkezinden pivot merkezine düz gider.
Eskiye göre: uç tapası Ø15 boyun + konik (rotil yanında boşluk), amortisör kulağı 6 mm ve tabanda geniş, taban plakası 8 mm, ana bacakta boydan kovan Ø30×2,5,
arkada kulağın altına payanda borusu, yuvalarda DIN 472-19 segman kanalları.
parcalar(ad, ki) -> [(kod, tanım, katı, malzeme)]   ·   kol(ad, ki) -> tek katı"""
import json, functools
from pathlib import Path
import numpy as np, build123d as bd
import suspansiyon_cad as SC
D5 = json.loads((Path(__file__).resolve().parent.parent / "out/susp_kinematik_v5.json").read_text())
cyl = SC.cyl; X = np.array([1.0, 0, 0]); bi = lambda v: v / np.linalg.norm(v)
E355, S355 = "E355+N dikişsiz (EN 10305-1)", "S355J2"
HP = {a: {k: np.array(v, float) for k, v in D5[a]["hardpoint"].items()} for a in ("on", "arka")}
KP = {a: bi(HP[a]["UBJ"] - HP[a]["LBJ"]) for a in HP}
BOYUN = 7.5                                   # Ø15 boyun yarıçapı
BAS = {("on", "alt"): 48.0, ("arka", "alt"): 40.0, ("on", "ust"): 38.0, ("arka", "ust"): 36.0}      # borunun başladığı yer (rotil merkezinden)
T_K, T_P, L_P, KAY = 6.0, 8.0, 100.0, 20.0    # kulak ve taban plakası kalınlığı, plaka boyu, rotile doğru kaçıklık
Y0 = 20.0                                     # taban plakası altı
def tek(s):
    q = sorted(s.solids(), key=lambda a: -a.volume); assert q and all(a.volume < 60 for a in q[1:]), [round(a.volume) for a in q]; return q[0]
def ekle(*s):
    t = s[0]
    for q in s[1:]: t = t + q
    return t
def yuva(p, e, r, L):
    s = cyl(p - e * L / 2, p + e * L / 2, r) - cyl(p - e * (L / 2 + 1), p + e * (L / 2 + 1), 9.5)
    for g in (1, -1): s = s - cyl(p + e * g * 3.0, p + e * g * 4.1, 10.0)                                   # DIN 472-19×1: Ø20 × 1,1
    return tek(s)
def _pl(p, z, x): return bd.Plane(origin=tuple(map(float, p)), x_dir=tuple(map(float, x)), z_dir=tuple(map(float, z)))
@functools.lru_cache(None)
def parcalar(ad, ki):
    h, K = HP[ad], KP[ad]; al = ki == "alt"; J = h["LBJ" if al else "UBJ"]; P1, P2 = (h["LF"], h["LR"]) if al else (h["UF"], h["UR"])
    ro, t = (12.5, 3.5) if al else (10.0, 2.0); rs = BAS[ad, ki]; O = []; v = [bi(P1 - J), bi(P2 - J)]; bore = cyl(J - K * 30, J + K * 30, 13.5)
    dolu = [cyl(J + a * rs, P, ro) for a, P in zip(v, (P1, P2))]; rk = 15.0 if al else 13.5; kov = [cyl(P - X * 18, P + X * 18, rk) for P in (P1, P2)]
    O.append(("R", "Rotil yuvası Ø27/Ø19 H7 × 20", yuva(J, K, 13.5, 20.0), S355))
    for i, P in enumerate((P1, P2)): O.append((f"B{i + 1}", f"Pivot yuvası Ø{2 * rk:.0f}/Ø19 H7 × 36", yuva(P, X, rk, 36.0), S355))
    tapa = []
    for i, a in enumerate(v):                                                                              # uç tapası: Ø15 boyun, konik, boru çapı, geçme
        r1 = 31.0; r2 = r1 + (ro - BOYUN) * 1.4; s = ekle(cyl(J + a * 5, J + a * r1, BOYUN), bd.Solid.make_cone(BOYUN, ro, r2 - r1, _pl(J + a * r1, a, np.cross(a, [0, 1, 0]))), cyl(J + a * r2, J + a * rs, ro), cyl(J + a * rs, J + a * (rs + 18), ro - t))
        s = s - bore
        for q in tapa: s = s - q
        s = tek(s); tapa.append(s); O.append((f"T{i + 1}", f"Uç tapası Ø{2 * ro:.0f} torna, boyun Ø15", s, S355))
    for i, (a, P) in enumerate(zip(v, (P1, P2))):
        L = float(np.linalg.norm(P - J)); O.append((f"L{i + 1}", f"Bacak Ø{2 * ro:.0f}×{str(t).replace('.', ',').replace(',0', '')}", tek(cyl(J + a * rs, P, ro, ro - t) - kov[i] - tapa[1 - i]), E355))
    ap = J; u = rs + 45.0; b, c = ap + v[0] * u, ap + v[1] * u; n = bi(np.cross(b - ap, c - ap)); m = bi((b + c) / 2 - ap)     # bacak arası 3 mm takviye
    a0 = ap + m * (rs - 4 if ad == "on" else rs - 10); pl = _pl(a0 - n * 1.5, n, bi(b - a0)); w = [pl.to_local_coords(bd.Vector(*map(float, q))) for q in (a0, b, c)]
    g = bd.extrude(pl * bd.Polygon(*[(q.X, q.Y) for q in w], align=None), 3.0).solid()
    for q in tapa + dolu + [bore]: g = g - q
    O.append(("G", "Takviye üçgeni 3 mm", max(g.solids(), key=lambda q: q.volume), S355))
    if not al: return O
    sh = h["SH_L"]; e = SC.goz_ekseni(h["SH_U"], sh); z = sh[2]; at = lambda P, z_: P + (J - P) * (z_ - P[2]) / (J[2] - P[2])
    rc, tc = (10.0, 2.0) if ad == "on" else (12.5, 3.5); Pf, Pr = at(P1, z), at(P2, z); C = cyl(Pf, Pr, rc, rc - tc); cd = cyl(Pf, Pr, rc)
    ana = P2 if ad == "on" else P1; ad_ = dolu[1] if ad == "on" else dolu[0]; za, zb = z + KAY - L_P / 2, z + KAY + L_P / 2; xs = [at(ana, q)[0] for q in (za, zb)]
    x0, x1 = min(sh[0] - 11.5 - T_K - 7, min(xs) - 15), max(sh[0] + 11.5 + T_K + 7, max(xs) + 15)
    a_ = bi(ana - J); c0, c1 = ana, at(ana, J[2] - (rs + 20) * abs(a_[2])); kd = cyl(c0, c1, 15.0)                   # kovan: pivot yuvasından uç tapasının geçmesine kadar
    O.append(("H", f"Kovan Ø30×2,5 × {np.linalg.norm(c1 - c0):.0f} (bacağa geçer)", tek(cyl(c0, c1, 15.0, 12.5) - cyl(sh - e * 11.5, sh + e * 11.5, 12.0) - kov[1 if ad == "on" else 0] - (dolu[0] if ad == "on" else dolu[1])), E355))
    O.append(("C", f"Bağ borusu Ø{2 * rc:.0f}×{str(tc).replace('.', ',').replace(',0', '')}", tek(C - dolu[0] - dolu[1] - kd), E355))
    if ad == "arka":                                                                                       # amortisör bacağın 28 mm önünde: kulağın altına payanda
        pay = tek(cyl([x0 + 3, 15, z], at(ana, z), 10.0, 8.0) - ad_ - kd); O.append(("S", "Payanda borusu Ø20×2 (kulak altı)", pay, E355)); cd = cd + cyl([x0 + 3, 15, z], at(ana, z), 10.0)
    xa, xb = xs; zp = zb - 14.0; xp = at(ana, zp)[0]; zq = za - 10.0; xa = at(ana, zq)[0];            # plaka, kovandan 14 mm önce biter (kesit basamağı kademeli)
    Q = [(xa - 21, zq), (xa + 21, zq), (xp + 15, zp), (xp - 15, zp), (x0, z - 27), (x0, z + 27), (sh[0] + 11.5 + T_K + 7, z - 27), (sh[0] + 11.5 + T_K + 7, z + 27)]
    from scipy.spatial import ConvexHull
    Q = np.array(Q, float); Q = Q[ConvexHull(Q).vertices]; pl = _pl((0, Y0 + T_P, 0), (0, -1, 0), (1, 0, 0))                     # yerel (x, −z?) → dünya denetimi altta
    zi = pl.y_dir.Z; p = bd.extrude(pl * bd.Polygon(*[(float(a), float(b * zi)) for a, b in Q], align=None), T_P).solid(); p = bd.fillet(p.edges().filter_by(bd.Axis.Y), 6.0).solid(); b_ = p.bounding_box(); assert abs(b_.min.Y - Y0) < .01 and abs(b_.min.Z - zq) < 3, b_
    p = p - kd - (dolu[0] if ad == "on" else dolu[1]) - cd - cyl(sh - e * 11.5, sh + e * 11.5, 12.0); pp = sorted([q for q in p.solids() if q.volume > 100], key=lambda q: -q.volume)
    for i, q in enumerate(pp): bq = q.bounding_box(); O.append((f"P{i + 1}", f"Taban plakası {T_P:.0f} mm ({bq.size.X:.0f} × {bq.size.Z:.0f})", q, S355))
    f = np.cross(e, [0, 0, 1.0]); f = bi(f) if f[1] > 0 else -bi(f); w = np.cross(f, e); w = w if w[2] > 0 else -w      # kulak düzlemi: f yukarı, w ≈ z
    for i, sg in enumerate((-1, 1)):
        o = sh + e * (sg * 11.5 if sg > 0 else -(11.5 + T_K)); pl = _pl(o, e, w)
        from scipy.spatial import ConvexHull
        yy = lambda y, z_: np.array([o[0] - (e[1] * (y - o[1]) + e[2] * (z_ - o[2])) / e[0], y, z_])                       # kulak düzleminde (y, z) noktası
        N = [pl.to_local_coords(bd.Vector(*map(float, yy(y, z + dz)))) for y in (Y0 + T_P - 4, Y0 + T_P + 4) for dz in (-25, 25)]; N = [(q.X, q.Y) for q in N] + [(13 * np.cos(t), 13 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 48, endpoint=False)]
        N = np.array(N); N = N[ConvexHull(N).vertices]; k = bd.extrude(pl * bd.Polygon(*[tuple(map(float, q)) for q in N], align=None), T_K).solid()
        k = k - bd.Box(400, 100, 400, align=(bd.Align.CENTER, bd.Align.MAX, bd.Align.CENTER)).moved(bd.Location((sh[0], Y0 + T_P, z))).solid() - cyl(sh - e * 30, sh + e * 30, 5.25)
        O.append((f"K{i + 1}", "Amortisör kulağı 6 mm", tek(k - kd), S355))
    return O
def dikis(ad):
    """Kulak dış yüzü ve uçlarında a4 köşe dikişi (yalnız kaynaklı bütünde; parça listesinde yok)."""
    sh = HP[ad]["SH_L"]; e = SC.goz_ekseni(HP[ad]["SH_U"], sh); O = []; yp = Y0 + T_P
    P = lambda u, y, z: bd.Vector(float(sh[0] + (u - e[1] * (y - sh[1]) - e[2] * (z - sh[2])) / e[0]), float(y), float(z))
    z = sh[2]
    def hul(sg, ai, au, za, zb, zc, zd):                                                                      # taban: u ai..dış+4,5, z za..zb; üst: u au..dış, z zc..zd
        b, c = 11.8 + T_K, 11.5 + T_K + 4.5; A = [P(sg * u, yp - .5, z + w) for u, w in ((ai, za), (c, za), (c, zb), (ai, zb))]; B = [P(sg * u, yp + 4, z + w) for u, w in ((au, zc), (b, zc), (b, zd), (au, zd))]
        f = [A, B] + [[A[i], A[(i + 1) % 4], B[(i + 1) % 4], B[i]] for i in range(4)]; q = bd.Solid(bd.Shell([bd.Face(bd.Wire.make_polygon(w, close=True)) for w in f])); q = q if q.volume > 0 else bd.Solid(q.wrapped.Reversed()); assert q.is_valid, sg; return q
    for sg in (-1, 1):                                                                                      # dış yüz boydan, uçlarda kulağın çevresini döner (iç yüzde yalnız |z| > 14: amortisör gözüne yer)
        q = hul(sg, 11.8, 11.8, -30, 30, -25.5, 25.5) + hul(sg, 7.0, 11.2, 14, 30, 14, 25.5) + hul(sg, 7.0, 11.2, -30, -14, -25.5, -14); u_ = e * sg
        q = q - cyl(sh, sh + u_ * 40, 5.25) - cyl(sh + u_ * (11.5 + T_K), sh + u_ * 45, 10.0) - cyl(sh - u_ * 11.4, sh + u_ * 11.4, 12.0)      # cıvata başı altı (r8) boş
        O += [a_ for a_ in q.solids() if a_.volume > 5]
    return O
@functools.lru_cache(None)
def kol(ad, ki):
    q = [q for _, _, q, _ in parcalar(ad, ki)] + (dikis(ad) if ki == "alt" else []); t = sum(a.volume for a in q)
    for f in (lambda: q[0].fuse(*q[1:]), lambda: q[0].fuse(*q[1:], tol=0.005), lambda: functools.reduce(lambda a, b: a + b, q[::-1])):
        s = f(); s = s if isinstance(s, bd.Shape) else bd.Compound(children=list(s))
        if len(s.solids()) >= 1 and abs(max(a.volume for a in s.solids()) - t) < .01 * t: break
    s = tek(s)
    s.label = f"{ki}_salincak_{ad}"; return s
if __name__ == "__main__":
    import os; O = "out/v13/salincak"; os.makedirs(O, exist_ok=True)
    for ad in ("on", "arka"):
        for ki in ("alt", "ust"):
            P = parcalar(ad, ki); s = kol(ad, ki); bd.export_step(s, f"{O}/{ki}_{ad}.step"); b = s.bounding_box()
            print(ad, ki, "kütle", round(s.volume * 7.85e-6, 3), "geçerli", s.is_valid, "hacim farkı", round(sum(q.volume for _, _, q, _ in P) - s.volume), [round(x, 1) for x in (*b.min, *b.max)])
            for k, t, q, m in P: print("   ", k, t, round(q.volume * 7.85e-6, 3), q.is_valid)
    for a, f in (("alt", "out/v13/porya/arka_alt_salincak_revH.step"), ("ust", "out/v13/porya/arka_ust_salincak_revH.step")): print("eski arka", a, round(bd.import_step(f).volume * 7.85e-6, 3))
