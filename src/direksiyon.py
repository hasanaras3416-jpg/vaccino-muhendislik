"""Direksiyon hattı bağlantıları (Rev C, 2 Ara 2026).
Kolon ekseni kremayer merkezinden geçer (simit (1268,530) → (420,124) doğrusu, y=91'de x≈351): pinyon girişi kolon ekseninde.
  - pinyon gövdesi: kremayer gövdesinden kolon ekseni boyunca 45 mm (Ø34), pinyon mili Ø16
  - tek kardan mafsal (DIN 808 tipi, Ø24, delik 16) kolon alt ucunda (420,124)
  - kolon yatağı: Ø20 kolon, flanşlı yatak gövdesi (Ø32×30) + 6 mm askı plakası ön panel enine borusuna (B014, x960 y453) kaynaklı
  - kremayer ayakları: 2× kelepçe halkası (Ø44/Ø56 × 30) + gövde, burun taban X borularına (D10a, z=±148) kaynaklı
Koordinat: şase (X geri, Y yukarı, Z sola), mm."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import ic_donanim as ID

def cyl(a, b, r, ri=0.0):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    pl = bd.Plane(origin=tuple(a), z_dir=tuple(d / L)); s = bd.Solid.make_cylinder(r, L, pl)
    return s - bd.Solid.make_cylinder(ri, L, pl) if ri > 0 else s

import suspansiyon_cad as _SC
KR = np.array([_SC.D["on"]["hardpoint"]["TRi"][0], _SC.D["on"]["hardpoint"]["TRi"][1], 0.0])   # kremayer merkezi (pinyon); 15 Ara: Kaz TRi y 86,81
U = np.r_[ID.U_KOL, 0.0]                                             # kolon yönü (aşağıdan yukarı)
J = np.r_[ID.KOLON_ALT, 0.0]                                         # kardan merkezi
L_PIN = 45.0; KARDAN_YARI = 22.0
B014 = np.array([960.0, 453.0, 0.0])

def kolon_baslangic():                                               # kolon borusu kardanın üst yoke'undan başlar
    return J + U * KARDAN_YARI

def pinyon_govdesi():
    import suspansiyon_cad as SC
    P = (J - KR) / np.linalg.norm(J - KR)                            # 16 Ara V12: kremayer x 290 → pinyon ekseni kardana bakar (kolonla ~18°, tek kardan)
    s = cyl(KR, KR + P * L_PIN, 17.0) + cyl(KR + P * L_PIN, J - P * (KARDAN_YARI + 1), 8.0) - SC.kremayer()   # gövde + pinyon mili
    s.label = "kremayer_pinyon_govdesi"; s.color = "#475569"; return s

def kardan():
    P = (J - KR) / np.linalg.norm(J - KR)                            # alt çatal pinyon ekseninde (V12)
    s = cyl(J - P * KARDAN_YARI, J - P * 5, 12.0) + cyl(J + U * 5, J + U * KARDAN_YARI, 12.0)
    n1 = np.array([0, 0, 1.0]); n2 = np.cross(U, n1)
    s = s + cyl(J - n1 * 11, J + n1 * 11, 4.5) + cyl(J - n2 * 11, J + n2 * 11, 4.5) + bd.Solid.make_sphere(7.0).moved(bd.Location(tuple(J)))
    s.label = "direksiyon_kardan_mafsal"; s.color = "#334155"; return s

def kolon_yatagi():
    t = (B014 - J) @ U; p = J + U * (t - 6)                         # B014'ün kolon üzerindeki izdüşümü
    gov = cyl(p - U * 15, p + U * 15, 16.0, 10.05)
    up = B014 - p; up = up - (up @ U) * U; Lh = float(np.linalg.norm(up)); up /= Lh
    pl = bd.Plane(origin=tuple(p), x_dir=tuple(up), z_dir=(0, 0, 1))
    aski = bd.extrude(pl * bd.Rectangle(Lh + 12, 26, align=(bd.Align.MIN, bd.Align.CENTER)), 3.0, both=True).solid()
    s = gov + aski - cyl(p - U * 40, p + U * 40, 10.05)
    s.label = "direksiyon_kolon_yatagi"; s.color = "#94a3b8"; return s

def kremayer_ayaklari():
    out = []
    for sz, ad in ((1, "sol"), (-1, "sag")):
        import suspansiyon_cad as SC
        z = sz * (SC.KAZ["trunyon_z"] - 15.0); R = SC.KAZ["gov_R"]            # 15 Ara: Kaz trunyon bloğu (en çok 10,5" aralık) hizası
        s = cyl([KR[0], KR[1], z - 15], [KR[0], KR[1], z + 15], R + 6.0, R)
        s = s + bd.Box(20, KR[1] - R - 0.0, 30, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((KR[0], 0.0, z))).solid()
        s = s - cyl([KR[0], KR[1], z - 16], [KR[0], KR[1], z + 16], R) - SC.kremayer()
        s.label = f"kremayer_braketi_{ad}"; s.color = "#94a3b8"; out.append(s)
    return out

def cabuk_sokme_gobegi():
    """Simit çabuk sökme göbeği (kolon ucuna, 6 delikli simit flanşı): kolon simitten 13 mm önce biter, göbek arayı kapatır."""
    S = np.r_[ID.SIMIT, 0.0]
    s = cyl(S - U * 55, S - U * 12, 26.0, 10.0) + cyl(S - U * 18, S - U * 12, 34.0, 10.0)
    s.label = "direksiyon_cabuk_sokme_gobegi"; s.color = "#334155"; return s

def parcalar():
    return [pinyon_govdesi(), kardan(), kolon_yatagi(), cabuk_sokme_gobegi()] + kremayer_ayaklari()

@model
def direksiyon_hatti():
    return bd.Compound(children=parcalar(), label="direksiyon_hatti")
