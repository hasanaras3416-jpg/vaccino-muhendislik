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

def birim():
    a, f, h = T["a"], T["f"], T["h"]
    kutu = bd.Box(f, h, a).moved(bd.Location((XA, YA, 0))).solid()
    mc = motor_merkez()
    # dişli kutusu gövdesi: diferansiyelden motora uzanan blok (aks yönünde kutu genişliğinde)
    gx0, gx1 = sorted([XA, mc[0]]); gov = bd.Box(gx1 - gx0 + 40, 100, a, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.CENTER)).moved(bd.Location((gx0 - 20, (YA + mc[1]) / 2, 0))).solid()
    z_sag = -(a / 2) - T["b"]; z_sol = z_sag + T["e"]                # motor z aralığı (sağ taraf)
    motor = cyl([mc[0], mc[1], z_sag], [mc[0], mc[1], z_sol], T["c"] / 2)
    keçe = cyl([XA, YA, -a / 2 - 20], [XA, YA, a / 2 + 20], 21)       # aks ağzı 20 mm [Beyan]
    s = kutu + gov + motor + keçe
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
