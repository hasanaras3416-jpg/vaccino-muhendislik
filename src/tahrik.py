"""Vaccino arka tahrik: diferansiyelli motor birimi (Aras ölçüleri), motor yuvası (iki asma plaka + motor uç desteği),
aks milleri (Ø20, 42CrMo4) ve kardan mafsallar. Koordinat: şase ekseni. Aks: x=2475, y=115.
Ölçüler: a=122 (kutu, aks yönü), f=114 (kutu derinliği), e=98 (motor boyu), b=68 (motorun kutudan taşması), c=125 (motor çapı).
VARSAYIM: birim yüksekliği 114, motor ekseni aks ekseninden 110 mm, motor aksın önünde (θ=180°), aracın sağında (−z)."""
import numpy as np
import build123d as bd
from cad import model

XA, YA = 2475.0, 115.0
T = dict(a=122.0, f=114.0, h=114.0, e=98.0, b=68.0, c=125.0, d_motor=110.0, theta=180.0,
         plaka_t=8.0, ic_mafsal_z=96.0, dis_mafsal_z=425.0, mil_cap=20.0, mafsal_cap=44.0)

def cyl(a, b, r, ri=0.0):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    pl = bd.Plane(origin=tuple(a), z_dir=tuple(d / L)); s = bd.Solid.make_cylinder(r, L, pl)
    return s - bd.Solid.make_cylinder(ri, L, pl) if ri > 0 else s

def motor_merkez():
    t = np.radians(T["theta"]); return np.array([XA + T["d_motor"] * np.cos(t), YA + T["d_motor"] * np.sin(t)])

def _altigen(p, axis, s, h):
    a = np.asarray(axis, float); a /= np.linalg.norm(a)
    xd = np.cross(a, [0, 0, 1]) if abs(a[2]) < 0.9 else np.array([1.0, 0, 0])
    pl = bd.Plane(origin=tuple(np.asarray(p, float)), x_dir=tuple(xd), z_dir=tuple(a))
    return bd.extrude(pl * bd.RegularPolygon(s / np.sqrt(3), 6), h).solid()

def birim(ayri=False):
    """48 V 1000 W fırçasız diferansiyelli motor (temsili detay, satıcı ölçüleri a/b/c/e/f korunur):
    döküm Al dişli kutusu (diferansiyel R57 + ara dişli R46 + pinyon R24 bölümleri, z=0'da ayrım flanşı, 10× M6),
    çevre kanatları, yağ doldurma / boşaltma tapası, havalandırma; aks ağızlarında basamaklı keçe yuvası;
    motor: bağlantı flanşı (4× M6), Ø125 gövde, arka kapak (4 bağlantı cıvatası, yatak göbeği), faz/hall kablo rakoru.
    Yan yüzler (z = ±a/2) düz: P1 asma plakaları buraya 4× M8 ile oturur."""
    a, f, h = T["a"], T["f"], T["h"]; A2_ = a / 2
    mc = motor_merkez(); du = mc[0] - XA
    daire = [((0.0, 0.0), 57.0), ((du * 0.55, 0.0), 46.0), ((du * 0.98, 0.0), 24.0)]
    def profil(off=0.0):
        e = sum([(bd.Pos(u, v) * bd.Circle(r + off)).edges() for (u, v), r in daire], bd.ShapeList())
        return bd.make_hull(e)
    pl0 = lambda z: bd.Plane(origin=(XA, YA, z), x_dir=(1, 0, 0), z_dir=(0, 0, 1))
    kutu = bd.extrude(pl0(-A2_) * profil(), a).solid()
    flans = bd.extrude(pl0(-3.0) * profil(3.0), 6.0).solid()                          # ayrım flanşı (z = 0)
    gov = kutu + flans
    # ayrım cıvataları: profil çevresinde 10× M6 (flanş üstünde altıgen baş, +z)
    _pf = profil(3.0); cevre = (_pf.faces()[0] if hasattr(_pf, "faces") else _pf).outer_wire()
    for k in range(10):
        p = cevre.position_at((k + 0.5) / 10); n_ = np.array([p.X, p.Y, 0.0])
        q = np.array([XA + p.X, YA + p.Y, 0.0]) - 1.5 * n_ / np.linalg.norm(n_)
        gov += cyl(q - [0, 0, 3], q + [0, 0, 3], 4.5) + _altigen(q + [0, 0, 3], [0, 0, 1], 10, 4)
    # diferansiyel bölümü çevre kanatları (z boyunca, 5 mm, 3 mm taşma)
    for ang in (35, 145, 215, 325):
        t_ = np.radians(ang); c_ = np.array([XA + 58.5 * np.cos(t_), YA + 58.5 * np.sin(t_)])
        gov += bd.Box(6, 5, a - 16).moved(bd.Location((c_[0], c_[1], 0), (0, 0, ang))).solid()
    # yağ doldurma (üst) ve boşaltma (alt) tapaları M14, havalandırma (ara bölüm üstü)
    gov += cyl([XA - 18, YA + 50, 20], [XA - 18, YA + 60, 20], 9) + _altigen([XA - 18, YA + 60, 20], [0, 1, 0], 17, 7)
    gov += cyl([XA - 18, YA - 50, 20], [XA - 18, YA - 60, 20], 9) + _altigen([XA - 18, YA - 60, 20], [0, -1, 0], 17, 7)
    xb = XA + du * 0.55
    gov += cyl([xb, YA + 40, -20], [xb, YA + 56, -20], 4) + cyl([xb, YA + 56, -20], [xb, YA + 60, -20], 6.5)
    # aks ağızları: basamaklı keçe yuvası (Ø44 × 8 plaka deliğinden geçer, Ø40 × 12) + keçe yüzü
    for sz in (1, -1):
        gov += cyl([XA, YA, sz * A2_], [XA, YA, sz * (A2_ + 8)], 22) + cyl([XA, YA, sz * (A2_ + 8)], [XA, YA, sz * (A2_ + 20)], 20)
    # motor: flanş (4× M6), Ø125 gövde, arka kapak, yatak göbeği, bağlantı cıvataları, kablo rakoru
    z_ic, z_dis = -A2_, -A2_ - T["b"]
    R = T["c"] / 2
    mot = cyl([mc[0], mc[1], z_ic - 6], [mc[0], mc[1], z_ic + 30], R)                 # gövde içe giren kısım (kutuyla birleşir)
    mot += cyl([mc[0], mc[1], z_ic - 6], [mc[0], mc[1], z_ic], 66)                     # flanş
    for k in range(4):
        t_ = np.radians(45 + 90 * k); q = [mc[0] + 60 * np.cos(t_), mc[1] + 60 * np.sin(t_), z_ic - 6]
        mot += _altigen(q, [0, 0, -1], 10, 4)
    mot += cyl([mc[0], mc[1], z_dis + 12], [mc[0], mc[1], z_ic - 6], R)                # stator gövdesi
    for zg in (z_ic - 16, z_ic - 21):                                                 # gövde dekor/soğutma yivleri
        mot -= cyl([mc[0], mc[1], zg - 1], [mc[0], mc[1], zg + 1], R + 1, R - 1.2)
    mot += cyl([mc[0], mc[1], z_dis + 1.5], [mc[0], mc[1], z_dis + 12], R)             # arka kapak
    mot += cyl([mc[0], mc[1], z_dis], [mc[0], mc[1], z_dis + 1.5], R - 1.5)            # pah
    mot += cyl([mc[0], mc[1], z_dis - 6], [mc[0], mc[1], z_dis], 22)                   # yatak göbeği
    for k in range(4):
        t_ = np.radians(90 * k); q = [mc[0] + 50 * np.cos(t_), mc[1] + 50 * np.sin(t_), z_dis]
        mot += cyl(q, np.array(q) - [0, 0, 3], 4.5)
    gl = np.array([mc[0], mc[1] + 38, z_dis])                                          # kablo rakoru (faz + hall), arka kapaktan eksenel
    mot += cyl(gl, gl - [0, 0, 16], 6.5) + _altigen(gl - [0, 0, 2], [0, 0, -1], 17, 5)
    s = gov + mot
    for sz in (1, -1):                                               # aks ağzı yan dişli deliği Ø20 (saplama 30 mm girer)
        s = s - cyl([XA, YA, sz * (a / 2 - 32)], [XA, YA, sz * (a / 2 + 21)], 10.05)
    s = s.solids()[0] if len(s.solids()) == 1 else s
    s.label = "motor_diferansiyel"; s.color = "#111827"; return s

def asma_plaka(taraf):
    """Diferansiyel yan yüzüne 4 cıvatayla bağlanan, iki çember enine borusuna (x=2385/2565, y=246) asılan üçgen plaka."""
    s_ = 1 if taraf == "sol" else -1
    z0 = s_ * T["a"] / 2; t = T["plaka_t"]
    pts = [(XA - 40, YA - 40), (XA + 45, YA - 40), (2565 + 12, 231), (2565 - 12, 231), (XA + 20, YA + 45),
           (2385 + 12, 231), (2385 - 12, 231), (XA - 45, YA + 30)]
    poly = bd.Polygon(*pts, align=None)
    pl = bd.Plane(origin=(0, 0, z0 if s_ > 0 else z0 - t), x_dir=(1, 0, 0), z_dir=(0, 0, 1))
    p = bd.extrude(pl * poly, t).solid()
    p = p - cyl([XA, YA, z0 - 20], [XA, YA, z0 + 20], 23)                    # keçe/aks geçişi
    for k in range(4):                                                        # 4 × M8, PCD 62 [VARSAYIM, ölçülecek]
        ang = np.radians(45 + 90 * k); c = (XA + 31 * np.cos(ang), YA + 31 * np.sin(ang))
        p = p - cyl([c[0], c[1], z0 - 20], [c[0], c[1], z0 + 20], 4.25)
    # boru kulakları (şaseye kaynaklı, plaka cıvatalı) temsil: 2 adet
    for xk in (2385, 2565):
        p = p + bd.Box(24, 15, t + 10).moved(bd.Location((xk, 238.5, z0 + s_ * (t / 2) if s_ > 0 else z0 - t / 2))).solid()
    p = p.solids()[0] if len(p.solids()) == 1 else p
    p.label = f"motor_yuvasi_plaka_{taraf}"; p.color = "#a3a3a3"; return p

def motor_uc_destegi():
    mc = motor_merkez(); z = -(T["a"] / 2) - T["b"] - 4
    s = bd.Box(30, 231 - (mc[1] - 30), 6, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((mc[0], mc[1] - 30, z))).solid()
    s = s + bd.Box(30, 15, 20).moved(bd.Location((2385 if abs(mc[0] - 2385) < 60 else mc[0], 238.5, z))).solid()
    s.label = "motor_uc_destegi"; s.color = "#a3a3a3"; return s

def aks_mili(taraf):
    s_ = 1 if taraf == "sol" else -1
    zi, zo = s_ * T["ic_mafsal_z"], s_ * T["dis_mafsal_z"]
    zseal = s_ * T["a"] / 2
    mil = cyl([XA, YA, zseal], [XA, YA, zo + s_ * 40], T["mil_cap"] / 2)       # kamalı saplama + mil + dış saplama (göbeğe)
    m1 = cyl([XA, YA, zi - 18], [XA, YA, zi + 18], T["mafsal_cap"] / 2)
    m2 = cyl([XA, YA, zo - 18], [XA, YA, zo + 18], T["mafsal_cap"] / 2)
    s = mil + m1 + m2
    s.label = f"aks_mili_{taraf}"; s.color = "#78716c"; return s

def montaj_parcalari():
    return [birim(), asma_plaka("sol"), asma_plaka("sag"), motor_uc_destegi(), aks_mili("sol"), aks_mili("sag")]

@model
def arka_tahrik():
    return bd.Compound(children=montaj_parcalari(), label="arka_tahrik")

if __name__ == "__main__":
    h = arka_tahrik()
    for s in h.shape.solids(): pass
    print("tamam", len(h.shape.solids()))
