"""Vaccino kontur koltuk (2 Ara 2026). Sürücü modelinin (input/surucu, Mileage) orta düzlem alt/sırt zarfından.
Kesit: U — taban + iki yan destek. Katmanlar: köpük (EPP/PU, taban 17 mm, yan 10 mm) + kabuk (cam elyaf/epoksi 3 mm).
Kemer yarıkları: omuz ×2 (sırtta, omuz hizası), bel ×2 (yan desteklerde, kalça hizası), bacak arası ×1 (oturak önü).
Bağlantı: ön ayaklar ×2 (x≈1450 rayına), arka dikmeler ×2 (Ø20×2 Al, x=1850 rayından sırt kabuğuna).
Koordinat: şase (X geri, Y yukarı, Z sola), mm."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
from cad.build123d import memo
sys.path.insert(0, str(Path(__file__).parent))
import ic_donanim as ID

KABUK_T, KOPUK_T, KOPUK_YAN = 3.0, 17.0, 10.0
V0 = 8.0          # köpük yüzeyi gövde zarfından 8 mm dışarıda (sürücü ağırlığıyla köpük bu kadar ezilir; modelde iç içe görünmesin)

def profil(n=34):
    """Sürücü zarfını düzgünleştirip eşit yay boyunda örnekler: (P, normal) — normal gövdeden koltuğa (dışa)."""
    P = np.asarray(ID.KOLTUK_PROFIL, float)
    P = P[np.argsort(P[:, 0] + 0.001 * P[:, 1])]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    t = np.linspace(0, s[-1], 200)
    Q = np.c_[np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])]
    k = np.exp(-0.5 * (np.arange(-12, 13) / 5.0) ** 2); k /= k.sum()
    Qs = np.c_[np.convolve(np.pad(Q[:, 0], 12, mode="edge"), k, "valid"), np.convolve(np.pad(Q[:, 1], 12, mode="edge"), k, "valid")]
    s2 = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Qs, axis=0), axis=1))]
    tt = np.linspace(0, s2[-1], n)
    R = np.c_[np.interp(tt, s2, Qs[:, 0]), np.interp(tt, s2, Qs[:, 1])]
    tg = np.gradient(R, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]
    nrm = np.c_[tg[:, 1], -tg[:, 0]]                       # sağa dönük normal: oturakta aşağı, sırtta geri (dışa)
    return R, nrm

def olcu(p):
    """İstasyona göre iç yarı genişlik w ve yan destek yüksekliği h (mm)."""
    x, y = p
    if x < 1590:                                          # oturak: uyluk önü → kalça
        f = np.clip((x - 1360) / 140, 0, 1); return 165 + 20 * f, 30 + 20 * f
    f = np.clip((y - 130) / 360, 0, 1)                    # sırt: bel → omuz
    return 172 + 8 * f, 80 - 30 * f

# ---------------- Rev B (4 Ara 2026): kumaş kaplı FIA tipi kabuk koltuk görünümü (Sparco EVO / Ortombo referans)
# İç (sürücü) yüzeyi Rev A ile aynı kalır: köpük yüzü zarftan V0 kadar dışarıda (kemer geometrisi bu yüzeye bağlı).
# Dış form: yuvarlatılmış U kesit, büyük yan destekler, sırt omuz üstüne uzatılmış, kafa kanatları, çerçeveli omuz pencereleri.
UST_Y = 770.0                  # sırtın üst ucu (Y)
RC = 34.0                      # taban–yan destek iç köşe yarıçapı
KABUK_T2 = 4.0                 # kabuk + kumaş

def istasyonlar(n=34):
    """Zarf profili + sırtın teğet doğrultusunda UST_Y'ye uzatılması: (P, normal, v0) listesi."""
    R, N = profil(n)
    t = np.array([-N[-1][1], N[-1][0]]); t /= np.linalg.norm(t)
    if t[1] < 0: t = -t
    P = [(R[i], N[i]) for i in range(len(R))]
    y = R[-1][1]; k = 1
    while y < UST_Y - 1:
        q = R[-1] + t * 30.0 * k; P.append((q, N[-1])); y = q[1]; k += 1
    out = []
    for p, nv in P:
        otr = p[0] < 1590
        v0 = 4.0 if otr else 8.0 + 22.0 * float(np.clip((p[1] - 540) / 120, 0, 1))   # baş hizasında kaska boşluk
        out.append((np.asarray(p, float), np.asarray(nv, float), v0))
    return out

def olcu2(p):
    """İç yarı genişlik w, yan destek yüksekliği h, dışa açılma f (mm)."""
    x, y = p
    if x < 1590:
        f = np.clip((x - 1360) / 140, 0, 1); return 167 + 20 * f, 62 + 38 * f, 12.0      # uyluk → kalça destekleri
    if y <= 520:
        g = np.clip((y - 130) / 360, 0, 1); return 175 + 8 * g, 118 - 48 * g, 18.0         # bel/kaburga → omuz
    g = np.clip((y - 560) / (UST_Y - 560), 0, 1)                                           # kafa kanatları
    return 183 + 17 * g, 70 + 95 * g ** 0.8, 18.0 + 10 * g

def u_egri(w, h, f, rc=RC, n=7):
    """Sürücü tarafı U eğrisi (u yanal, v normal; v<0 sürücüye doğru): sol dudak → taban → sağ dudak."""
    sol = [(-(w + f), -h), (-(w + f * 0.45), -h * 0.55), (-w, -rc)]
    ark = [(-(w - rc) - rc * np.cos(a), -rc + rc * np.sin(a)) for a in np.linspace(0, np.pi / 2, n)][1:]
    taban = [(0.0, 0.0)]
    yar = sol + ark + taban
    return yar[:-1] + [(0.0, 0.0)] + [(-u, v) for u, v in reversed(yar[:-1])]

def ofset(egri, d):
    """Açık eğriyi dışa (tabanda +v) d kadar öteler: köşe açıortayı boyunca, segmentlere dik mesafe d olacak şekilde."""
    E = np.array(egri, float)
    sg = np.diff(E, axis=0); sg /= np.linalg.norm(sg, axis=1)[:, None]
    ns = np.c_[-sg[:, 1], sg[:, 0]]
    if ns[len(ns) // 2][1] < 0: ns = -ns
    nv = np.vstack([ns[:1], ns[:-1] + ns[1:], ns[-1:]]); nv /= np.linalg.norm(nv, axis=1)[:, None]
    cos = np.ones(len(E)); cos[1:-1] = np.maximum(np.einsum("ij,ij->i", nv[1:-1], ns[1:]), 0.5)
    return E + (d / cos)[:, None] * nv

def bant(egri, d):
    """Açık eğriyi dışa (v+ ve dışa doğru) d kalınlığında kapalı banda çevirir; dudaklar yuvarlak."""
    E = np.array(egri, float)
    D = ofset(E, d)
    cap = lambda p, q, k: [tuple(p + (q - p) / 2 + (np.linalg.norm(q - p) / 2) * (np.cos(a) * (p - q) / np.linalg.norm(p - q) + np.sin(a) * k))
                          for a in np.linspace(0, np.pi, 7)[1:-1]]
    up = np.array([0.0, -1.0])
    pts = [tuple(p) for p in E] + cap(E[-1], D[-1], up) + [tuple(p) for p in D[::-1]] + cap(D[0], E[0], up)
    return pts

def kesit2(p, nv, v0, kat):
    w, h, f = olcu2(p)
    otr = p[0] < 1590
    kt = 12.0 if otr else 17.0
    if kat == "kopuk":
        E = u_egri(w + 5.0, h, f); pts = bant(E, kt); off = v0
    else:
        E0 = np.array(u_egri(w + 5.0, h, f)); E = ofset(E0, kt + 0.3)
        uc = E[0] + np.array([0.0, -6.0]); E = np.vstack([[E[0] + (uc - E[0])], E, [E[-1] + np.array([0.0, -6.0])]])   # kabuk dudağı 6 mm yüksek
        pts = bant(E, KABUK_T2); off = v0
    return bd.Wire.make_polygon([bd.Vector(p[0] + (v + off) * nv[0], p[1] + (v + off) * nv[1], u) for u, v in pts], close=True)

@memo
def katman(kat):
    I = istasyonlar()
    return bd.Solid.make_loft([kesit2(p, nv, v0, kat) for p, nv, v0 in I], ruled=True)

def yarik_kesiciler():
    """Kemer yarıkları (kabuk + köpükten geçer)."""
    R, N = profil(); out = []
    def kutu(p, nv, u0, du, dv, uz):
        tg = np.array([-nv[1], nv[0]])
        c = np.array([p[0], p[1]]) + nv * (KOPUK_T / 2 + V0)
        pl = bd.Plane(origin=(c[0], c[1], u0), x_dir=(tg[0], tg[1], 0), z_dir=(nv[0], nv[1], 0))
        return pl * bd.Box(uz, du, 80)
    i_omuz = int(np.argmin(np.abs(R[:, 1] - 470)))         # omuz yarıkları: Y≈470, u=±90, 50×12
    for su in (-1, 1): out.append(kutu(R[i_omuz], N[i_omuz], su * 90, 50, 0, 12))
    i_kalca = int(np.argmin(np.abs(R[:, 0] - 1545) + 1000 * (R[:, 0] > 1590)))   # bel yarıkları yan destekte
    p, nv = R[i_kalca], N[i_kalca]; w, h = olcu(p)
    for su in (-1, 1):
        c = np.array([p[0], p[1]]) - nv * (h * 0.45)
        out.append(bd.Box(14, 45, 40).moved(bd.Location((c[0], c[1], su * (w + 8)))))
    i_bacak = int(np.argmin(np.abs(R[:, 0] - 1430)))       # bacak arası
    out.append(kutu(R[i_bacak], N[i_bacak], 0, 45, 0, 12))
    return out

def pencere(boy=82.0, en=62.0, derin=120.0):
    """Omuz kemer pencereleri (sırtta, omuz hizası Y≈470, u=±90), sırt teğetine dik."""
    R, N = profil(); out = []
    i = int(np.argmin(np.abs(R[:, 1] - 480)))
    p, nv = R[i], N[i]; tg = np.array([-nv[1], nv[0]])
    if tg[1] < 0: tg = -tg
    c = p + nv * 20.0
    for su in (-1, 1):
        pl = bd.Plane(origin=(c[0], c[1], su * 90.0), x_dir=(tg[0], tg[1], 0), z_dir=(nv[0], nv[1], 0))
        out.append((pl * bd.Box(boy, en, derin), pl))
    return out

RAY_Z, RAY_Y0 = 240.0, 15.5           # koltuk rayları: x=1450 ve x=1850 enine borularının üstünde, 30×30×2 6061 kutu profil

def raylar():
    out = []
    for sz in (1, -1):
        r = bd.Box(430, 30, 30, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((1435, RAY_Y0, sz * RAY_Z)))
        r = r - bd.Box(430, 26, 26, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((1435, RAY_Y0 + 2, sz * RAY_Z)))
        r.label = f"koltuk_rayi_{'sol' if sz > 0 else 'sag'}"; r.color = "#b8bec7"; out.append(r)
    return out

def yan_plakalar(kab):
    """Ortombo tipi yan montaj plakaları (4 mm 6061, lazer): kalça hizasında kabuğun yanına, alt flanşla koltuk rayına cıvatalı."""
    out = []
    X0, X1, YT = 1560.0, 1665.0, RAY_Y0 + 30
    for sz in (1,):
        prob = bd.Box(X1 - X0, 100, 700).moved(bd.Location(((X0 + X1) / 2, YT + 60, 0))).solid()
        k = kab & prob
        bb = k.bounding_box()
        zs = (bb.max.Z if sz > 0 else -bb.min.Z) + 0.6
        ust = min(YT + 115, bb.max.Y - 5)
        prof = bd.Polygon((X0, YT), (X1, YT), (X1 - 12, ust), (X0 + 18, ust - 8), align=None)
        pl = bd.Plane(origin=(0, 0, sz * zs), x_dir=(1, 0, 0), z_dir=(0, 0, sz))
        dikey = bd.extrude(pl * prof, 4.0)
        for xc, yc in ((X0 + 28, YT + 35), (X1 - 28, YT + 35), ((X0 + X1) / 2, YT + 75)):          # hafifletme / ayar delikleri
            dikey = dikey - bd.Solid.make_cylinder(9.0, 30, bd.Plane(origin=(xc, yc, sz * (zs - 5)), z_dir=(0, 0, sz)))
        flans = bd.Box(X1 - X0, 4, (RAY_Z + 15) - zs, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.MIN)).moved(bd.Location((X0, YT, zs if sz > 0 else -(RAY_Z + 15))))
        s = dikey + flans
        s.label = "koltuk_yan_plaka_sol"; s.color = "#9aa1aa"; out.append(s)
        m = s.mirror(bd.Plane.XY); m.label = "koltuk_yan_plaka_sag"; m.color = "#9aa1aa"; out.append(m)   # koltuk simetrik
    return out

def yazi():
    try:
        I = istasyonlar(); p, nv, v0 = I[-3]
        tg = np.array([-nv[1], nv[0]]); tg = tg if tg[1] > 0 else -tg
        c = p + nv * (v0 - 0.2)
        pl = bd.Plane(origin=(c[0], c[1], 0.0), x_dir=(0, 0, -1), z_dir=(-nv[0], -nv[1], 0))
        t = bd.extrude(pl * bd.Text("VACCINO", 26.0, font_style=bd.FontStyle.BOLD), 1.2)
        t = t.solid() if hasattr(t, "solid") else t
        t.label = "koltuk_logo"; t.color = "#cbb98b"; return [t]
    except Exception:
        return []

def oluklar(kop):
    """Sırt ve oturakta yatay dikiş olukları (3 mm)."""
    R, N = profil()
    for y in (230, 320, 410):
        i = int(np.argmin(np.abs(R[:, 1] - y) + 1000 * (R[:, 0] < 1590))); p, nv = R[i], N[i]
        tg = np.array([-nv[1], nv[0]])
        c = p + nv * 8.0
        pl = bd.Plane(origin=(c[0], c[1], 0.0), x_dir=(tg[0], tg[1], 0), z_dir=(nv[0], nv[1], 0))
        try:
            kop = kop - pl * bd.Box(5, 300, 6)
        except Exception:
            pass
    return kop

def baglanti(kabuk):
    """Arka dikmeler (Ø20×2 6061, x=1850 rayından sırt kabuğuna); boyları kabuğun gerçek alt yüzünden."""
    def alt_y(x, z, dx=3, dz=3):
        prob = bd.Box(dx, 900, dz).moved(bd.Location((x, 450, z))).solid()
        k = kabuk & prob
        return k.bounding_box().min.Y if k is not None and k.volume > 0 else None
    parts = []
    for z in (-140, 140):
        ys = alt_y(1850, z, 20, 20) - 1.0
        pl = bd.Plane(origin=(1850.0, 15.0, z), z_dir=(0, 1, 0))
        parts.append(bd.Solid.make_cylinder(10, ys - 15, pl) - bd.Solid.make_cylinder(8, ys - 15, pl))
    return parts

def parcalar():
    kab, kop = katman("kabuk"), katman("kopuk")
    kop = oluklar(kop)
    pen = pencere()
    for k, _ in pen:
        try:
            kab = kab - k; kop = kop - k
        except Exception:
            pass
    for y in yarik_kesiciler()[2:]:
        try:
            kab = kab - y; kop = kop - y
        except Exception:
            pass
    kab = kab.solids()[0] if len(kab.solids()) == 1 else max(kab.solids(), key=lambda s: s.volume)
    kop = kop.solids()[0] if len(kop.solids()) == 1 else max(kop.solids(), key=lambda s: s.volume)
    kab.label, kab.color = "koltuk_kabuk_cam_elyaf", "#18181b"
    kop.label, kop.color = "koltuk_kopuk", "#2b2b30"
    cer = []
    for su, (k, pl) in zip((-1, 1), pen):
        dis = pl * bd.Box(82.0, 62.0, 200.0); ic = pl * bd.Box(72.0, 52.0, 220.0)
        r = (dis - ic) & (katman("kabuk") + katman("kopuk"))
        r = r.solids()[0] if hasattr(r, "solids") and len(r.solids()) == 1 else r
        r.label = f"koltuk_pencere_cercevesi_{'sol' if su > 0 else 'sag'}"; r.color = "#6b7280"; cer.append(r)
    b = baglanti(kab)
    for i, s in enumerate(b):
        s.label = "koltuk_arka_dikme_" + ("sag" if i == 0 else "sol"); s.color = "#94a3b8"
    return [kab, kop] + cer + yan_plakalar(kab) + raylar() + b + yazi()

@model
def koltuk():
    return bd.Compound(children=parcalar(), label="koltuk")

@model
def gorsel_koltuk():
    return bd.Compound(children=parcalar(), label="koltuk").rotate(bd.Axis.X, 90)

if __name__ == "__main__":
    for f in (koltuk, gorsel_koltuk):
        h = f(); print(f.__name__, h.id)
