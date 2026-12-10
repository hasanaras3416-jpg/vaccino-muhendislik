"""Vaccino süspansiyon köşe maketi, 1:4 (ön sol ve arka sol), FDM 3B baskı için ayrı parçalar.

Gerçek CNC parçaları (porya, göbek flanşı, disk taşıyıcı, kollu merkez) src/gobek.py'den aynen alınır, salıncaklar,
coilover, rot/toe kolu ve şase standı aynı hardpointlerle (out/susp_kinematik_v5.json) baskıya uygun yeniden çizilir.
Her şey gerçek koordinatta (X geri, Y yukarı, Z sola; mm) kurulur, sonra S = 1/4 ile küçültülür.
Baskı kuralları (baskı mm'si): mafsal deliği Ø2,0 (pim: 1,75 mm filament), hareketli yüzeyde 0,35 mm boşluk,
en ince plaka 2 mm, fren diski 1,5 mm. Gerçekte 3,5 mm olan disk ve 4–5 mm kulaklar bu yüzden kalınlaştırıldı.
Çalıştır: cad run src/kose_maketi.py  ·  Kontrol: cad model dfm <id> --process printing --technology fdm --build-volume 256x256x256
Çıktı: export/kose_maketi/ (3MF + parça başı STL), araclar/kose_maketi_disa.py ile."""
import json, sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
from cad.build123d import memo

sys.path.insert(0, str(Path(__file__).parent))
import gobek as GB

ROOT = Path(__file__).resolve().parent.parent
HP = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text())
S = 1 / 4                          # ölçek
R = lambda baski_mm: baski_mm / S  # baskı mm → gerçek mm
PIM = R(2.0) / 2                   # mafsal deliği yarıçapı (gerçek)
BOS = R(0.35)                      # hareketli yüzey boşluğu (gerçek)
LEVHA = R(2.0)                     # çatal / kulak plakası kalınlığı
DISK_T = R(1.5)
IZ_EK = 35.0                       # gobek.py eski iz (1010) → v5 iz (1080)
ZEMIN = -164.0
RENK = dict(stand="#3f4652", alt="#d97706", ust="#f59e0b", porya="#94a3b8", gobek="#475569", rulman="#6b7280", disk="#b91c1c",
            kaliper="#ef4444", km="#0ea5e9", jant="#cbd5e1", lastik="#1f2937", co="#dc2626", yay="#111827", rot="#64748b", aks="#a3a3a3")

def cyl(a, b, r, ri=0.0):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    pl = bd.Plane(origin=tuple(a), z_dir=tuple(d / L)); s = bd.Solid.make_cylinder(r, L, pl)
    return s - bd.Solid.make_cylinder(ri, L, pl) if ri > 0 else s
def xcyl(p, x0, x1, r): p = np.asarray(p, float); return cyl([p[0] + x0, p[1], p[2]], [p[0] + x1, p[1], p[2]], r)
def ycyl(p, y0, y1, r): p = np.asarray(p, float); return cyl([p[0], p[1] + y0, p[2]], [p[0], p[1] + y1, p[2]], r)
def kutu(x0, x1, y0, y1, z0, z1): return bd.Box(x1 - x0, y1 - y0, z1 - z0, align=bd.Align.MIN).moved(bd.Location((x0, y0, z0))).solid()
def tek(s): return s.solids()[0] if len(s.solids()) == 1 else s
def kaydir(s, dz=IZ_EK): return s.moved(bd.Location((0, 0, dz)))
def ad_ver(s, ad, renk): s = tek(s); s.label = ad; s.color = renk; return s

def hp(ad): return {k: np.array(v, float) for k, v in HP[ad]["hardpoint"].items()}
def geri(p, q, d=30.0):
    v = np.asarray(q, float) - p; v[0] = 0; return p + v / np.linalg.norm(v) * d

def catal(goz, yon_ref, goz_boy=12.0, r=15.0):
    """Salıncak dış ucu: porya gözünü (x ekseni, boy goz_boy) iki yandan saran iki plaka + kollara köprü."""
    g = goz_boy / 2 + BOS
    v = np.asarray(yon_ref, float) - goz; v[0] = 0; v /= np.linalg.norm(v)
    s = cyl(goz + v * (16 + BOS + 1), goz + v * 36, 10)            # köprü: porya gözü (r16) dışından başlar
    for x0, x1 in ((-g - LEVHA, -g), (g, g + LEVHA)):
        dilim = kutu(goz[0] + x0, goz[0] + x1, goz[1] - 60, goz[1] + 60, goz[2] - 60, goz[2] + 60)
        s += xcyl(goz, x0, x1, r) + cyl(goz, goz + v * 36, 12).intersect(dilim)   # dil r12: köprüyle (r10) çakışık yüzey kalmasın
    return s - xcyl(goz, -40, 40, PIM)

def yuva(p): return xcyl(p, -18, 18, 15)

def salincak(h, alt):
    if alt:
        zl = h["SH_L"][2]
        Pf = h["LF"] + (zl - h["LF"][2]) / (h["LBJ"][2] - h["LF"][2]) * (h["LBJ"] - h["LF"])
        Pr = h["LR"] + (zl - h["LR"][2]) / (h["LBJ"][2] - h["LR"][2]) * (h["LBJ"] - h["LR"])
        F, Rr, BJ, rb = h["LF"], h["LR"], h["LBJ"], 12.5
    else:
        F, Rr, BJ, rb = h["UF"], h["UR"], h["UBJ"], 10.0
    m = (F + Rr) / 2; BJc = geri(BJ, m)
    s = cyl(F, BJc, rb) + cyl(Rr, BJc, rb) + yuva(F) + yuva(Rr) + catal(BJ, m)
    if alt:
        s += cyl(Pf, Pr, 10)
        sh = h["SH_L"]; xb = (Pr if abs(Pr[0] - sh[0]) < abs(Pf[0] - sh[0]) else Pf)[0]
        g = 11 + BOS; x0, x1 = min(sh[0] - g - LEVHA, xb - 14), max(sh[0] + g + LEVHA, xb + 14)
        s += kutu(x0, x1, h["LF"][1], h["LF"][1] + 13, zl - 13, zl + 13)                 # boru üstü taban
        for xa, xz in ((-g - LEVHA, -g), (g, g + LEVHA)):                                  # amortisör alt kulakları
            s += kutu(sh[0] + xa, sh[0] + xz, h["LF"][1], sh[1], zl - 13, zl + 13) + xcyl(sh, xa, xz, 13)
        s -= xcyl(sh, -30, 30, PIM) + xcyl(sh, -g, g, 13.5)                                # coilover gözü boşluğu
    for p in (F, Rr): s -= xcyl(p, -25, 25, PIM)
    return s

def porya(ad, h):
    p = kaydir(GB.porya(ad))
    for e in (h["LBJ"], h["UBJ"]):                                  # GE10 yatak gözlerini doldur, pim deliği aç
        p = p + xcyl(e, -6, 6, GB.P["goz_ic"] / 2 + 0.5) - xcyl(e, -10, 10, PIM)
    t = h["TRo"]
    p = p + ycyl(t, -6, 6, GB.P["rot_delik"] / 2 + 0.5) - ycyl(t, -10, 10, PIM)
    re_ = t - [0, 13.0, 0]; d = (h["TRi"] - t) / np.linalg.norm(h["TRi"] - t)
    return p - cyl(re_, re_ + d * 45, 9.0) - ycyl(t, -30, -6.2, 15.0)          # gobek.py'deki rot geçiş boşlukları yeniden

def kaliper(ad):
    x0, y0 = GB.kose(ad)[1][:2]; zc = GB.P["disk_z0"] + GB.P["disk_t"] / 2; sx = 1 if ad == "on" else -1
    al = bd.Align.MIN if sx > 0 else bd.Align.MAX
    b = bd.Box(44, 60, 40, align=(al, bd.Align.CENTER, bd.Align.MAX)).moved(bd.Location((x0 + sx * 52, y0, zc + 20))).solid()
    b -= bd.Box(31, 64, DISK_T + 2 * BOS, align=(al, bd.Align.CENTER, bd.Align.CENTER)).moved(bd.Location((x0 + sx * 51, y0, zc))).solid()
    return kaydir(b)

def disk_grubu(ad):
    """Disk taşıyıcı + disk tek parça (maket): taşıyıcı Ø50 boru + Ø66 flanş, disk 1,5 mm (baskı), hafifletme delikleri."""
    x0, y0 = GB.kose(ad)[1][:2]; P = GB.P; zc = P["disk_z0"] + P["disk_t"] / 2; c = [x0, y0]
    z1 = P["zb"] - P["rul_gen"] / 2 - BOS
    t = cyl(c + [P["tasiyici_z0"]], c + [z1], 25.0) + cyl(c + [P["tasiyici_z0"]], c + [P["tasiyici_z0"] + 4.5], P["tasiyici_cap"] / 2)
    t += cyl(c + [zc - DISK_T / 2], c + [zc + DISK_T / 2], P["disk_R"])
    for k in range(6):                                                                      # hafifletme delikleri (görsel)
        a = np.radians(30 + 60 * k); q = [x0 + 55 * np.cos(a), y0 + 55 * np.sin(a)]
        t -= cyl(q + [zc - 10], q + [zc + 10], 6.0)
    t -= cyl(c + [440], c + [520], P["rul_ic"] / 2 + R(0.05))
    return kaydir(t)

def gobek_flansi(ad):
    x0, y0 = GB.kose(ad)[1][:2]; g = GB.gobek_flansi(ad)
    if ad == "arka":   # kamalı delik yerine aks için Ø20,4 (maket aksı yapıştırılır)
        g = g + cyl([x0, y0, 449], [x0, y0, 570], 14.5) - cyl([x0, y0, 430], [x0, y0, 570], 10 + R(0.05))
    return kaydir(g)

def rulman(ad):
    x0, y0 = GB.kose(ad)[1][:2]; P = GB.P
    return kaydir(cyl([x0, y0, P["zb"] - P["rul_gen"] / 2], [x0, y0, P["zb"] + P["rul_gen"] / 2], P["rul_dis"] / 2 - R(0.1), P["rul_ic"] / 2 + BOS))

def kollu_merkez(ad):
    x0, y0 = GB.kose(ad)[1][:2]
    return kaydir(GB.kollu_merkez(ad, fea=True) - cyl([x0, y0, 540], [x0, y0, 580], GB.P["km_ic"] / 2 + R(0.05)))

def jant(ad):
    dis = [(-33, 214), (-27, 214), (-27, 203), (-20, 203), (-16, 192), (16, 192), (20, 203), (27, 203), (27, 214), (33, 214)]
    ic = [(33, 196), (23, 196), (18, 185), (-18, 185), (-23, 196), (-33, 196)]
    return kaydir(GB._devir(ad, dis + ic))

def lastik(ad):
    prof = [(-26.5, 203), (26.5, 203), (26.5, 214.5), (34, 217), (42, 228), (47.5, 245), (46, 262), (40, 272), (28, 277.5), (0, 279),
            (-28, 277.5), (-40, 272), (-46, 262), (-47.5, 245), (-42, 228), (-34, 217), (-26.5, 214.5)]
    return kaydir(GB._devir(ad, prof))

def kilit_somunu(ad):
    s = GB.kilit_somunu(ad)
    return None if s is None else kaydir(s)

def coilover(h):
    a, b = h["SH_U"], h["SH_L"]; L = float(np.linalg.norm(b - a)); u = (b - a) / L; s0 = 0.62 * L
    gov = xcyl(a, -14, 14, 11) + cyl(a, a + u * 24, 8) + cyl(a + u * 24, a + u * 42, 19) + cyl(a + u * 42, a + u * s0, 16)
    gov += cyl(a + u * 41, a + u * 54, 27)                                                   # ön yük somunu = yay üst tablası
    gov -= cyl(a + u * 26, a + u * (s0 + 1), 6.35 + BOS) + xcyl(a, -20, 20, PIM)
    mil = cyl(a + u * 36, b - u * 20, 6.35) + cyl(b - u * 36, b - u * 19, 9) + cyl(b - u * 40, b - u * 36, 27) + cyl(b - u * 20, b, 8)
    mil += xcyl(b, -11, 11, 11)
    mil -= xcyl(b, -20, 20, PIM)
    y0, y1, tel = 54.0, L - 40, 3.5; hy = (y1 - y0) - 2 * tel; n = 5.5
    yol = bd.Helix(pitch=hy / n, height=hy, radius=24.0)
    yay = bd.sweep(bd.Plane(origin=yol @ 0, z_dir=yol % 0) * bd.Circle(tel), yol, is_frenet=True)
    yay = (yay.solid() if hasattr(yay, "solid") else yay)
    xd = np.cross(u, [1, 0, 0]); xd /= np.linalg.norm(xd)
    yay = yay.moved(bd.Plane(origin=tuple(a + u * (y0 + tel)), x_dir=tuple(xd), z_dir=tuple(u)).location)
    return gov, mil, yay, u

def rot(h, ad):
    tri, tro = h["TRi"], h["TRo"]; re = tro - [0, 6 + 6.5 + BOS, 0]
    d = (re - tri) / np.linalg.norm(re - tri)
    s = cyl(tri + d * 8, re - d * 8, 7) + ycyl(re, -6.5, 6.5, 12) + ycyl(tri, -6.5, 6.5, 11)
    return s - ycyl(re, -20, 20, PIM) - ycyl(tri, -20, 20, PIM)

def aks(ad):
    if ad != "arka": return None
    x0, y0 = GB.kose(ad)[1][:2]; c = np.array([x0, y0, 0.0])
    s = cyl(c + [0, 0, 400], c + [0, 0, 470], 10) + cyl(c + [0, 0, 400], c + [0, 0, 408], 16)          # dış mil + kardan çatal göbeği
    s += cyl(c + [0, 0, 372], c + [0, 0, 380], 16) + cyl(c + [0, 0, 330], c + [0, 0, 380], 10)          # iç çatal + ara mil başı
    s += cyl(c + [-18, 0, 390], c + [18, 0, 390], 5) + cyl(c + [0, -18, 390], c + [0, 18, 390], 5)       # kardan haçı
    for k in (-1, 1):
        s += kutu(x0 - 5, x0 + 5, y0 + k * 18 - 4, y0 + k * 18 + 4, 386, 408) + kutu(x0 + k * 18 - 4, x0 + k * 18 + 4, y0 - 5, y0 + 5, 372, 394)
    return kaydir(s, 0)

def stand(h, ad):
    zw0, zw1 = 219.0, 235.0
    pts = [h[k] for k in ("LF", "LR", "UF", "UR", "SH_U", "TRi")]
    xa = min(p[0] for p in pts) - 45; xb = max(p[0] for p in pts) + 45
    ytop = max(h["UF"][1], h["SH_U"][1]) + 28; taban = ZEMIN + R(3.0)
    s = kutu(xa, xb, ZEMIN, ytop, zw0, zw1) + kutu(xa, xb, ZEMIN, taban, 120, 335)
    def kulak(P, x_ic, rr):
        k = None
        for xa_, xz_ in ((-x_ic - LEVHA, -x_ic), (x_ic, x_ic + LEVHA)):
            prof = bd.Polygon((zw1 - 1, P[1] + rr), (P[2], P[1] + rr), (P[2], P[1] - rr), (zw1 - 1, max(P[1] - rr - (P[2] - zw1), taban)), align=None)
            pl = bd.Plane(origin=(P[0] + xz_, 0, 0), x_dir=(0, 0, 1), z_dir=(-1, 0, 0))   # yerel y = dünya +y; −x yönünde kalınlık
            q = bd.extrude(pl * prof, LEVHA).solid()
            q = q.moved(bd.Location((P[0] + xa_ - q.bounding_box().min.X, 0, 0))) + xcyl(P, xa_, xz_, rr)   # çokgen yönünden bağımsız yerleşim
            k = q if k is None else k + q
        return k - xcyl(P, -40, 40, PIM)
    for k_ in ("LF", "LR", "UF", "UR"): s += kulak(h[k_], 18 + BOS, 15)
    s += kulak(h["SH_U"], 14 + BOS, 13)
    t = h["TRi"]; g = 6.5 + BOS                                                              # rot/toe iç ucu: çatallı kule
    kule = kutu(t[0] - 14, t[0] + 14, taban - 1, t[1] + g + LEVHA, zw1 - 1, t[2] + 14)
    kule -= kutu(t[0] - 15, t[0] + 15, t[1] - g, t[1] + g, t[2] - 11 - BOS, t[2] + 20) + ycyl(t, -40, 40, PIM)
    s += kule
    for F, Rr, BJ, rb in ((h["LF"], h["LR"], h["LBJ"], 12.5), (h["UF"], h["UR"], h["UBJ"], 10.0)):   # salıncak borularına boşluk
        BJc = geri(BJ, (F + Rr) / 2)
        s -= cyl(F + (BJc - F) * 0.08, BJc, rb + BOS) + cyl(Rr + (BJc - Rr) * 0.08, BJc, rb + BOS)
    return s

@memo
def parcalar(ad):
    h = hp(ad); co_g, co_m, co_y, u = coilover(h)
    p = dict(stand=(stand(h, ad), "stand"), alt_salincak=(salincak(h, True), "alt"), ust_salincak=(salincak(h, False), "ust"),
             porya=(porya(ad, h), "porya"), rulman=(rulman(ad), "rulman"), gobek_flansi=(gobek_flansi(ad), "gobek"),
             disk_grubu=(disk_grubu(ad), "disk"), kaliper=(kaliper(ad), "kaliper"), kollu_merkez=(kollu_merkez(ad), "km"),
             jant=(jant(ad), "jant"), lastik=(lastik(ad), "lastik"), coilover_govde=(co_g, "co"), coilover_mil=(co_m, "co"),
             coilover_yay=(co_y, "yay"), **{("rot" if ad == "on" else "toe_kolu"): (rot(h, ad), "rot")})
    if kilit_somunu(ad) is not None: p["kilit_somunu"] = (kilit_somunu(ad), "gobek")
    if aks(ad) is not None: p["aks_kardan"] = (aks(ad), "aks")
    return {k: ad_ver(s, f"{k}_{ad}", RENK[r]) for k, (s, r) in p.items()}

def yuz(s, origin, z, x=(1, 0, 0)):
    """s'yi, origin'den çıkan z yönü baskı tablasına dik (+Z) olacak biçimde çevirir."""
    return s.moved(bd.Plane(origin=tuple(map(float, origin)), x_dir=tuple(map(float, x)), z_dir=tuple(map(float, z))).location.inverse())

YON = dict(stand="Y", alt_salincak="Y", ust_salincak="Y", rot="Y", toe_kolu="Y", porya="Z", rulman="Z", disk_grubu="Z", kaliper="Z",
           jant="Z", lastik="Z", aks_kardan="Z", kilit_somunu="Z", gobek_flansi="-Z", kollu_merkez="-Z")

def baski_hali(k, s, u):
    o = (0, 0, 0)
    if k.startswith("coilover"): s = yuz(s, o, -u, np.cross(-u, [0, 1, 0]))
    else: s = yuz(s, o, {"Y": (0, 1, 0), "Z": (0, 0, 1), "-Z": (0, 0, -1)}[YON[k]], (1, 0, 0))
    s = s.scale(S); bb = s.bounding_box()
    return s.moved(bd.Location((-bb.min.X, -bb.min.Y, -bb.min.Z)))

def montaj(ad):
    p = parcalar(ad)
    c = bd.Compound(children=[q.moved(bd.Location()) for q in p.values()])
    c = c.scale(S).moved(bd.Location((0, 0, 0), (1, 0, 0), 90)).moved(bd.Location((0, 0, -ZEMIN * S)))
    c.label = f"kose_maketi_{ad}"
    return c

TABLA, ARA = 245.0, 6.0

def tablalar(ad):
    """Parçaları 245×245 mm tablalara raf yöntemiyle dağıtır (yüksekten alçağa); her tabla bir liste."""
    p = parcalar(ad); u = (hp(ad)["SH_L"] - hp(ad)["SH_U"]); u /= np.linalg.norm(u)
    qs = []
    for k, sh in p.items():
        q = baski_hali(k, sh, u); q.label, q.color = sh.label, sh.color; qs.append(q)
    qs.sort(key=lambda q: -q.bounding_box().size.Y)
    plakalar = []
    for q in qs:
        b = q.bounding_box().size; yer = None
        for pl in plakalar:
            for raf in pl["raflar"]:
                if raf["x"] + b.X <= TABLA and b.Y <= raf["h"]: yer = (pl, raf); break
            if yer: break
            if pl["y"] + b.Y <= TABLA and b.X <= TABLA:
                raf = dict(y=pl["y"], h=b.Y, x=0.0); pl["raflar"].append(raf); pl["y"] += b.Y + ARA; yer = (pl, raf); break
        if yer is None:
            pl = dict(raflar=[], y=0.0, ogeler=[]); plakalar.append(pl)
            raf = dict(y=0.0, h=b.Y, x=0.0); pl["raflar"].append(raf); pl["y"] = b.Y + ARA; yer = (pl, raf)
        pl, raf = yer
        m = q.moved(bd.Location((raf["x"], raf["y"], 0))); m.label, m.color = q.label, q.color
        pl.setdefault("ogeler", []).append(m); raf["x"] += b.X + ARA
    return [pl["ogeler"] for pl in plakalar]

def tabla(ad, i):
    t = tablalar(ad)
    assert len(t) <= 2, f"{ad}: {len(t)} tabla"
    oge = t[i] if i < len(t) else [bd.Box(1, 1, 1, align=bd.Align.MIN).solid()]
    c = bd.Compound(children=oge); c.label = f"tabla_{ad}_{i + 1}"; return c

@model
def kose_maketi_on(): return montaj("on")
@model
def kose_maketi_arka(): return montaj("arka")
@model
def tabla_on_1(): return tabla("on", 0)
@model
def tabla_on_2(): return tabla("on", 1)
@model
def tabla_arka_1(): return tabla("arka", 0)
@model
def tabla_arka_2(): return tabla("arka", 1)

if __name__ == "__main__":
    for f in (kose_maketi_on, kose_maketi_arka, tabla_on_1, tabla_on_2, tabla_arka_1, tabla_arka_2):
        f()
