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

def kesit(p, nv, kat):
    w, h = olcu(p); w += 5.0
    otr = p[0] < 1590
    V0 = 4.0 if otr else 8.0                       # oturakta 4 mm (taban borularından açıklık için), sırtta 8 mm
    KOPUK_T = 12.0 if otr else 17.0
    if kat == "kabuk":
        uv = [(-(w + 13.2), -h), (-(w + 13.2), KOPUK_T + 0.2 + KABUK_T), (w + 13.2, KOPUK_T + 0.2 + KABUK_T), (w + 13.2, -h),
              (w + 10.2, -h), (w + 10.2, KOPUK_T + 0.2), (-(w + 10.2), KOPUK_T + 0.2), (-(w + 10.2), -h)]
    else:
        uv = [(-(w + 10), -h + 5), (-(w + 10), KOPUK_T), (w + 10, KOPUK_T), (w + 10, -h + 5),
              (w, -h + 5), (w, 0.0), (-w, 0.0), (-w, -h + 5)]
    return bd.Wire.make_polygon([bd.Vector(p[0] + (v + V0) * nv[0], p[1] + (v + V0) * nv[1], u) for u, v in uv], close=True)

def katman(kat):
    R, N = profil()
    return bd.Solid.make_loft([kesit(R[i], N[i], kat) for i in range(len(R))], ruled=True)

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

def baglanti(kabuk):
    """Ön ayaklar (6061 kutu 40×30, x=1450 rayına) ve arka dikmeler (Ø20×2 6061, x=1850 rayından); boyları kabuğun gerçek alt yüzünden."""
    def alt_y(x, z, dx=3, dz=3):
        prob = bd.Box(dx, 900, dz).moved(bd.Location((x, 450, z))).solid()
        k = kabuk & prob
        return k.bounding_box().min.Y if k is not None and k.volume > 0 else None
    parts = []
    for z in (-120, 120):
        yb = alt_y(1450, z, 40, 30) - 0.5
        b = bd.Box(40, yb - 15, 30, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((1450, 15, z)))
        parts.append(b.solid())
    for z in (-140, 140):
        ys = alt_y(1850, z, 20, 20) - 1.0
        pl = bd.Plane(origin=(1850.0, 15.0, z), z_dir=(0, 1, 0))
        parts.append(bd.Solid.make_cylinder(10, ys - 15, pl) - bd.Solid.make_cylinder(8, ys - 15, pl))
    return parts

def parcalar():
    kab, kop = katman("kabuk"), katman("kopuk")
    for y in yarik_kesiciler():
        try:
            kab = kab - y; kop = kop - y
        except Exception:
            pass
    kab = kab.solids()[0] if len(kab.solids()) == 1 else kab
    kop = kop.solids()[0] if len(kop.solids()) == 1 else kop
    kab.label, kab.color = "koltuk_kabuk_cam_elyaf", "#7f1d1d"
    kop.label, kop.color = "koltuk_kopuk", "#475569"
    b = baglanti(kab)
    for i, s in enumerate(b):
        s.label = ("koltuk_on_ayak_" if i < 2 else "koltuk_arka_dikme_") + ("sag" if i % 2 == 0 else "sol"); s.color = "#94a3b8"
    return [kab, kop] + b

@model
def koltuk():
    return bd.Compound(children=parcalar(), label="koltuk")

@model
def gorsel_koltuk():
    return bd.Compound(children=parcalar(), label="koltuk").rotate(bd.Axis.X, 90)

if __name__ == "__main__":
    for f in (koltuk, gorsel_koltuk):
        h = f(); print(f.__name__, h.id)
