"""Tahrik imalat parçaları, kendi yerel koordinatlarında (teknik resim ve DXF için). Ölçüler src/tahrik_detay.py'den türetilir.
Mil parçaları z ekseni boyunca, z=0 parçanın iç (diferansiyel tarafı) ucu."""
import sys
from pathlib import Path
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import tahrik_detay as TD

MAF_YARI = TD.MAF_L / 2
# zincir konumları (sol taraf, araç z'si)
P4_Z = (TD.A2 - 10, TD.Z_IC - MAF_YARI + 25)
P6_Z0 = TD.Z_IC + MAF_YARI - 25
KOV1 = TD.Z_DIS - MAF_YARI - 2; KOV0 = KOV1 - 90
IZ_EK = 35.0                                     # 19 Ara: araç izi 1080 (arac_v8.IZ_EK): ara mil 35 mm uzun, dış saplama ucu taç somunla aynı hizada (araç z 611)
P6_Z1 = KOV0 + 75 + IZ_EK
P7_Z = (KOV0, KOV1 + 27); P7_DIP = 10.0
P8_Z = (TD.Z_DIS + MAF_YARI - 25, 614.0 - IZ_EK)
PIM_IC = (TD.Z_IC - MAF_YARI + 10, TD.Z_IC + MAF_YARI - 10)     # iç mafsal pim konumları
PIM_DIS = (TD.Z_DIS - MAF_YARI + 10, TD.Z_DIS + MAF_YARI - 10)

def sil(z0, z1, r, ri=0.0):
    s = bd.Cylinder(r, z1 - z0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((0, 0, z0)))
    if ri: s = s - bd.Cylinder(ri, z1 - z0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((0, 0, z0)))
    return s

def pim(z, d=6.0, L=50.0):
    return bd.Cylinder(d / 2, L, rotation=(90, 0, 0)).moved(bd.Location((0, 0, z)))

def p4():
    L = P4_Z[1] - P4_Z[0]; s = sil(0, L, 10) - pim(PIM_IC[0] - P4_Z[0]); s.label = "P4_ic_saplama"; return s

def p6():
    L = P6_Z1 - P6_Z0; s = sil(0, L, 10) - pim(PIM_IC[1] - P6_Z0); s.label = "P6_kayar_ara_mil"; return s

def p7():
    L0 = KOV1 - KOV0                                 # 27 Ara Rev D: delik kör, 80 mm; 10 mm dolu dip. (Önceki model deliği boydan boya açıyordu: kovan ile Ø20 uç yalnız bir çizgide değiyordu.)
    s = sil(0, L0, 16) + sil(L0, P7_Z[1] - P7_Z[0], 10) - sil(0, L0 - P7_DIP, 10) - pim(PIM_DIS[0] - P7_Z[0])
    s = s - bd.Cylinder(1.5, 20, rotation=(90, 0, 0)).moved(bd.Location((0, -13, L0 - P7_DIP - 2)))      # Ø3 hava deliği
    s.label = "P7_kayar_kovan"; return s

def p8():
    z0 = P8_Z[0]
    s = sil(0, 442 - z0, 10) + sil(442 - z0, 450 - z0, 27) + sil(450 - z0, 475 - z0, 14) + sil(475 - z0, 556 - z0, 11) + sil(556 - z0, P8_Z[1] - z0, 10)   # v3b: kama 25 mm, Ø22 gövde
    import numpy as np
    for k in range(4):
        a = np.radians(90 + 90 * k)
        s = s - bd.Cylinder(2.5, 10, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((21.5 * np.cos(a), 21.5 * np.sin(a), 441 - z0)))
    s = s - pim(PIM_DIS[1] - z0) - pim(P8_Z[1] - z0 - 5, d=4.0)      # mafsal pimi Ø6, kopilya Ø4
    s.label = "P8_dis_saplama"; return s

def plaka_yerel(taraf):
    s = bd.extrude(TD.plaka_profili(taraf), TD.T_PLAKA); s.label = f"P1_asma_plaka_{taraf}"; return s

@model
def p1_sol(): return plaka_yerel("sol")
@model
def p1_sag(): return plaka_yerel("sag")
@model
def p4_ic_saplama(): return p4()
@model
def p6_kayar_ara_mil(): return p6()
@model
def p7_kayar_kovan(): return p7()
@model
def p8_dis_saplama(): return p8()

if __name__ == "__main__":
    for f in (p1_sol, p1_sag, p4_ic_saplama, p6_kayar_ara_mil, p7_kayar_kovan, p8_dis_saplama):
        h = f(); bb = h.shape.bounding_box(); print(f.__name__, h.id, [round(v, 1) for v in (bb.size.X, bb.size.Y, bb.size.Z)])
