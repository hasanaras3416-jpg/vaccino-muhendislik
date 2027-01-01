"""Porya Rev H1 (28 Ara hafifletme; Rev H kaptan onayı 27 Ara): 7075-T6 düz gövde (z yönünden 2 bağlama) + cıvatalı üst/alt çatal (dört köşede ve sağ/solda AYNI parça).
Yerel eksen: orijin teker merkezi x,y ve rulman ortası (araç z = 527); x geri, y yukarı, z tekere doğru. Noktalar out/susp_kinematik_v5.json.
KPI 7,15° çatalın yan profilinde; kaster çatalın gövde yüzünde z etrafında dönüşü (ön 3,99°, arka 0). Çalıştır: cad run src/porya_revh.py"""
import json, sys
from pathlib import Path
import numpy as np, build123d as bd
KOK = Path(__file__).resolve().parent.parent
_H = json.loads((KOK / "out/susp_kinematik_v5.json").read_text())
ZR = 527.0
def nokta(ad): h = {k: np.array(v, float) for k, v in _H[ad]["hardpoint"].items()}; o = np.array([h["WC"][0], h["WC"][1], ZR]); return {k: h[k] - o for k in ("LBJ", "UBJ", "TRo", "TRi")} | {"o": o}
def eksen(ad): n = nokta(ad); k = n["UBJ"] - n["LBJ"]; return k / np.linalg.norm(k)
ALFA = float(np.arcsin(-eksen("arka")[2])); SA, CA = np.sin(ALFA), np.cos(ALFA)
def kaster(ad): k = eksen(ad); return float(np.degrees(np.arctan2(-k[0], k[1])))         # z etrafında dönüş (derece)
# ortak ölçüler
G2, PT, PR, UY = 14.0, 6.0, 15.0, 15.0        # çatal yarı aralığı, plaka kalınlığı, uç yarıçapı, yarı genişlik
ZU, ZL = -21.0, 8.0                            # gövdede üst ve alt çatal oturma yüzleri
CIV_U = [(-14.0, -37.0), (14.0, -37.0), (0.0, -54.0)]                     # (u, t): t oturma yüzünde yukarı; J'ye göre
CIV_L = [(-22.0, 35.0), (22.0, 35.0), (-22.0, -22.0), (22.0, -22.0)]
M8 = 8.4
Bx = lambda x0, x1, y0, y1, z0, z1: bd.Box(x1 - x0, y1 - y0, z1 - z0).moved(bd.Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))).solid()
Cz = lambda x, y, r, z0, z1: bd.Cylinder(r, z1 - z0).moved(bd.Location((x, y, (z0 + z1) / 2))).solid()
def tek(s): q = s.solids(); assert len(q) == 1, [round(x.volume) for x in q]; return q[0]
def zarf(dl, z0, z1):                          # daireler zarfı → z'de levha
    e = []
    for x, y, r in dl: e += list(bd.Circle(r).moved(bd.Location((x, y, 0), (0, 0, float(np.degrees(np.arctan2(-y, -x)))))).edges())   # dikiş içe baksın
    return bd.extrude(bd.make_hull(e), z1 - z0).moved(bd.Location((0, 0, z0))).solid()
import os
HAFIF = json.loads(os.environ.get("PORYA_HAFIF", '{"ring": 44, "ut": 5, "uw": 6}'))   # Rev H1 (28 Ara): göbek dış yarıçapı; üst kol (u) ve arka toe gövdesi (t) cep tabanı ve duvarı, mm. Alt kol dolu: cep 30 g'a karşı esnemeyi iki katına çıkarıyordu. {} = Rev H
def cep(s, dl, w, koru, z0, z1, r=5.0, ustu=None):
    """Kol içine z+ yönünden cep: dl dairelerinin zarfı w kadar içeri, koru daireleri dışarıda; köşeler R≥5 (Ø10 freze)."""
    f = bd.make_hull([e for x, y, q in dl for e in bd.Circle(q - w).moved(bd.Location((x, y, 0), (0, 0, float(np.degrees(np.arctan2(-y, -x)))))).edges()])
    for x, y, q in koru: f = f - bd.Circle(q).moved(bd.Location((x, y)))
    if ustu: f = f - bd.make_hull([e for x, y, q in ustu for e in bd.Circle(q + 1).moved(bd.Location((x, y, 0), (0, 0, float(np.degrees(np.arctan2(-y, -x)))))).edges()])      # üstünde başka kat olan yere cep girmez
    n = 0
    for k in f.faces():
        try: g = bd.offset(k, -r, kind=bd.Kind.ARC); g = bd.offset(g, r, kind=bd.Kind.ARC)
        except Exception: continue
        for m in g.faces():
            if m.area > 150: s = s - bd.extrude(m, z1 - z0 + 1).moved(bd.Location((0, 0, z0))); n += 1
    q = sorted(s.solids(), key=lambda v: -v.volume); assert sum(v.volume for v in q[1:]) < 300; print("   cep", n, "taban z", z0); return q[0]
def icbukey_kenar(s, sec=lambda e: True):       # z'ye paralel içbükey kenarlar
    L = []
    for e in s.edges().filter_by(bd.GeomType.LINE):
        a, b = e.position_at(0), e.position_at(1)
        if abs(a.X - b.X) + abs(a.Y - b.Y) > 1e-4 or e.length < .5 or not sec(e): continue
        m = e.position_at(.5); n = sum(s.is_inside(bd.Vector(m.X + .15 * np.cos(t), m.Y + .15 * np.sin(t), m.Z)) for t in np.linspace(0, 2 * np.pi, 36, endpoint=False))
        if 20 < n < 35: L.append(e)
    return L
def icbukey(s, r, sec=lambda e: True): L = icbukey_kenar(s, sec); return s.fillet(r, L).solids()[0] if L else s

# ---------- çatallar: yerel (u, v, w); v = kingpin (yukarı), w = kingpin'e dik, tekere doğru; orijin rotil merkezi
def _wv(poly, u):                              # (w, v) çokgenini ±u genişliğinde katıya çevirir → eksenler (u, v, w)
    f = bd.make_face(bd.Polyline(*[(-u, v, w) for w, v in poly], close=True)); return bd.extrude(f, 2 * u, dir=(1, 0, 0)).solid()
def yuz_w(dz, v): return (dz + v * SA) / CA     # oturma yüzü: z − Jz = w·cosα − v·sinα = dz
DU, DL = ZU - nokta("arka")["UBJ"][2], ZL - nokta("arka")["LBJ"][2]           # 26, 23 (ön/arka aynı)
def t_noktasi(dz, u, t, z=0.0):                 # oturma yüzünde (u, t) + yüz normalinde z → (u, v, w)
    return np.array([u, t * CA - (dz + z) * SA, t * SA + (dz + z) * CA])
def _delik(s, dz, u, t, r, z0, z1): a, b = t_noktasi(dz, u, t, z0), t_noktasi(dz, u, t, z1); d = b - a; L = np.linalg.norm(d); return s - bd.Solid.make_cylinder(r, L, bd.Plane(origin=tuple(a), z_dir=tuple(d / L)))
W0 = 17.0                                       # köprü iç yüzü (yuva R 13,5 + 3,5)
def _catal(dz, bacak, us):
    """bacak: (t0, t1) oturma bacağının uçları; us: bacak yarı genişliği (çatal kısmı UY)."""
    t0, t1, kal = bacak; vt, vb = G2 + PT, -G2 - PT
    p = [(-PR, vb), (yuz_w(dz, vb), vb), (yuz_w(dz, vt), vt), (-PR, vt), (-PR, G2), (W0, G2), (W0, -G2), (-PR, -G2)]
    s = _wv(p, UY)
    for v in (vb - 1, G2 - 1):                  # plaka uçları R15 (u–w düzleminde)
        kes = Bx(-UY - 1, UY + 1, v, v + PT + 2, -PR - 1, 0) - bd.Solid.make_cylinder(PR, PT + 6, bd.Plane(origin=(0, v - 2, 0), z_dir=(0, 1, 0))); s = s - kes
    q = [t_noktasi(dz, 0, t, z) for t, z in ((t0, 0), (t1, 0), (t1, -kal), (t0, -kal))]
    b = _wv([(x[2], x[1]) for x in q], us)
    return tek(s), b
def ust_catal():
    s, b = _catal(DU, (-62.0, 0.0, 11.0), 22.0)
    b = b - Bx(-30, 30, -15.5, 40, -60, W0)      # yatak yuvasına yer
    b = b - Bx(-30, -UY, -15.5, 40, -60, 60) - Bx(UY, 30, -15.5, 40, -60, 60)
    s = tek(s + b)
    for u, t in CIV_U: s = _delik(s, DU, u, t, 4.0, -13, 1)     # M8 Helicoil 1,5D (model: anma çapı)
    s = s - bd.Solid.make_cylinder(5.1, 60, bd.Plane(origin=(0, -30, 0), z_dir=(0, 1, 0))); s = tek(s)
    s = kose(s, lambda e: abs(e.center().X) > 20 and e.center().Y < -40, 8.0); s.label = "ust_catal"; return s
def alt_catal():
    s, b = _catal(DL, (-33.0, 45.0, 12.0), 31.0)
    b = b - Bx(-40, 40, -G2, G2, -60, W0)        # yatak yuvası: boydan boya açık kanal (kör cep köşesi yok)
    s = tek(s + b)
    for u, t in CIV_L: s = _delik(s, DL, u, t, 4.0, -14, 1)
    s = s - bd.Solid.make_cylinder(5.1, 60, bd.Plane(origin=(0, -30, 0), z_dir=(0, 1, 0))); s = tek(s)
    s = kose(s, lambda e: abs(e.center().X) > 29, 8.0); s.label = "alt_catal"; return s
def kose(s, sec, r):                             # bacağın dış köşeleri (oturma yüzü normaline paralel kenarlar)
    n = np.array([0, -SA, CA]); L = [e for e in s.edges().filter_by(bd.GeomType.LINE) if abs(abs(np.dot(np.array(tuple(e.tangent_at(.5))), n)) - 1) < 1e-4 and e.length > 9 and sec(e)]
    return s.fillet(r, L)
def yerlestir(s, ad, J):
    c = np.radians(kaster(ad)); u = np.array([np.cos(c), np.sin(c), 0]); k = np.array([-np.sin(c) * CA, np.cos(c) * CA, -SA]); w = np.cross(u, k)   # KPI iki aksta ortak 7,153° (fark 0,02°)
    o = nokta(ad)[J].copy(); o[2] = ZU - DU if J == "UBJ" else ZL - DL            # ön/arka z farkı 0,007 mm: yüze tam otur
    r = s.moved(bd.Location(bd.Plane(origin=tuple(o), x_dir=tuple(u), z_dir=tuple(w)))); r.label = s.label; return r
def govde_nokta(ad, J, u, t): c = np.radians(kaster(ad)); p = nokta(ad)[J]; return p[0] + u * np.cos(c) - t * np.sin(c), p[1] + u * np.sin(c) + t * np.cos(c)

# ---------- gövde
# Rev H2 (1 Oca 2027): arka toe kolunda cep YOK (2,1 kN toe darbesinde cepli 309 MPa). Kaliper doğrudan gövdeye değil, araya giren çelik brakete bağlanır. Gövdede sabit arayüz: 2 × M8 geçiş (±56; ±36), pistona R27 pencere. Kaliper değişirse yalnız braket değişir.
KX, KY, KR, PX, PRR = 56.0, 36.0, 12.0, 72.0, 27.0
KOL = dict(on=(13.0, 36.5), arka=(-36.5, -13.5))   # rot/toe çatalı z aralığı
def govde(ad):
    n = nokta(ad); T = n["TRo"]; on = ad == "on"; s1 = 1 if on else -1; d = np.sign(T[0]); g = lambda J, L, r: [(*govde_nokta(ad, J, u, t), r) for u, t in L]
    RD = HAFIF.get("ring", 48); s = Cz(0, 0, RD, -21, 22)
    UK = [(0, 0, min(47, RD - 1))] + g("UBJ", [(-13, -31), (13, -31), (-13, -52), (13, -52)], 11.5); LK = [(0, 0, 40)] + g("LBJ", CIV_L, 11.5)
    s = s + zarf(UK, ZU, -2)
    s = s + zarf(LK, ZL, 22)
    s = s + zarf([(0, 0, 40), (s1 * KX, KY, KR), (s1 * KX, -KY, KR)], -14, -2)
    kok = T[0] - d * 34; yl, yh = T[1] - 22, T[1] + 22            # çatal: yarık 28, plaka 8
    z0, z1 = KOL[ad]
    s = s + Bx(*sorted((kok - d * 13, T[0] + d * 12)), yl, yh, z0, z1)
    TK = [(0, 0, min(44, RD - 1)), (kok - d * 4, yh - 4, 4), (kok - d * 4, yl + 4, 4)]
    s = s + zarf(TK, *((z0, 22) if on else (ZU, -2)))
    if HAFIF:                                   # üst kat (z ≤ −2) ile alt kat (z ≥ 8/13) üst üste geldiği yerde ara dolu: alttan kesilen yarık (özel çakı) kalmasın
        EK = [(0, 0, 40), (s1 * KX, KY, KR), (s1 * KX, -KY, KR)]; ust = zarf(UK, -2, 13) + zarf(EK, -2, 13)
        if on: dol = [(ust & zarf(LK, -2, ZL)), (ust & zarf(TK, -2, z0))]
        else: dol = [((ust + zarf(TK, -2, 13)) & zarf(LK, -2, ZL))]
        for q in dol: s = s + q
    s = s + Bx(*sorted((kok - d * 4, kok)), yl, yh, *((z0, 22) if on else (z0, -2)))
    a_, b_ = sorted((kok, T[0] + d * 40)); yar = bd.extrude(bd.Pos((a_ + b_) / 2, T[1]) * bd.RectangleRounded(b_ - a_, 2 * G2, 6.0), 120).moved(bd.Location((0, 0, -60)))
    s = tek(tek(s - yar.solids()[0]).clean())     # yarık, dip köşesi R6
    for tur in range(40):                       # içbükey dikey kenarları tek tek, sığan en büyük yarıçapla
        L = icbukey_kenar(s)
        L = [e for e in L if tuple(round(c, 1) for c in tuple(e.center())) not in atla] if tur else L
        if tur == 0: atla = set()
        L = [e for e in L if abs(e.center().X - kok) > 9]      # rot çatalı kökü: yarık zaten R6
        if not L: break
        e = L[0]
        for r in (8.0, 6.0, 5.0, 4.0):
            try:
                q = s.fillet(r, [e]); assert q.is_valid and len(q.solids()) == 1; s = q.solids()[0]; break
            except Exception: pass
        else: atla.add(tuple(round(c, 1) for c in tuple(e.center()))); print(ad, "R4 sığmayan içbükey kenar", [round(c, 1) for c in tuple(e.center())], round(e.length, 1))
    if HAFIF:
        UB, LB, KB = g("UBJ", CIV_U, 11.5), g("LBJ", CIV_L, 11.5), [(s1 * KX, y, 11) for y in (KY, -KY)]; hb = [(0, 0, RD)]
        s = cep(s, UK, HAFIF["uw"], hb + UB + KB, ZU + HAFIF["ut"], -2)
        if "at" in HAFIF: s = cep(s, LK, HAFIF["aw"], hb + LB, ZL + HAFIF["at"], 22)
        if not on and "tt" in HAFIF: tk = [(TK[0][0], TK[0][1], TK[0][2]), (kok - d * 4, yh - 8, 8), (kok - d * 4, yl + 8, 8)]; s = cep(s, tk, HAFIF["tw"], hb, ZU + HAFIF["tt"], -2, ustu=LK)
    s = s - Cz(0, 0, 36, -16.5, 23) - Cz(0, 0, 33, -22, -16) - Cz(0, 0, 37.5, 16.5, 19.15)     # Ø72 M7, omuz Ø66, DIN 472 kanalı
    s = s - zarf([(s1 * PX, 0, PRR), (s1 * 130, 0, 45)], -40, 40)
    for y in (KY, -KY): s = s - Cz(s1 * KX, y, 4.2, -20, 5)
    for J, L in (("UBJ", CIV_U), ("LBJ", CIV_L)):
        for u, t in L: s = s - Cz(*govde_nokta(ad, J, u, t), M8 / 2, -30, 30)
    s = s - bd.Solid.make_cylinder(5.1, 60, bd.Plane(origin=(T[0], T[1] - 30, T[2]), z_dir=(0, 1, 0)))
    q = sorted(s.solids(), key=lambda v: -v.volume); assert sum(v.volume for v in q[1:]) < 300, [v.volume for v in q]; s = q[0]; s.label = f"porya_govde_{ad}"; return s

if __name__ == "__main__":
    O = KOK / "out/v13/porya"; a, u = alt_catal(), ust_catal(); print("kaster ön", round(kaster("on"), 3), "alfa", round(np.degrees(ALFA), 3))
    for p in (u, a): print(p.label, round(p.volume * 2.81e-6, 3), "kg", [round(v, 1) for v in p.bounding_box().size]); bd.export_step(p, O / f"{p.label}.step")
    for ad in ("on", "arka"):
        g = govde(ad); U, L = yerlestir(u, ad, "UBJ"), yerlestir(a, ad, "LBJ"); print(g.label, round(g.volume * 2.81e-6, 3), "kg", [round(v, 1) for v in g.bounding_box().size], "yüz", len(g.faces()), g.is_valid)
        for x, y in ((g, U), (g, L), (U, L)):
            q = x & y; print("  iç içe", x.label, y.label, [(round(z.volume, 1), [round(c, 1) for c in (*z.bounding_box().min, *z.bounding_box().max)]) for z in q.solids()] if q is not None else 0, "aralık", round(x.distance_to(y), 4))
        bd.export_step(g, O / f"govde_{ad}.step"); bd.export_step(bd.Compound(children=[g, U, L], label=f"porya_revH_{ad}"), O / f"porya_revH_{ad}.step")
