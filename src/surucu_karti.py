"""SEM-G4 motor sürücü kartı + kutu + bölme sacına bağlantı (MECHANICAL.md, 2 Ara 2026).
Kart 140×100×1,6; en yüksek parça 25 mm (4× 220 µF Ø12,5); alt 6 mm dikme. Kutu iç 146×106×36, duvar 2 → dış 150×110×40.
Kart koordinatı (md): sol üst köşeden X sağa, Y aşağı; üst kenar = güç kenarı.

YERLEŞİM (öneri): bölme sacının (x=2150 çerçevesi, Madde 27) ARKA yüzüne, aracın sağ yarısında, dikey.
- Kart X (140) → araç +y (yukarı); kart Y (100, güç kenarından aşağı) → araç +z (güç kenarı sağda, motor tarafında).
- Kutu x 2170–2210 (sac 2165–2167), y 110–260, z −125…−15.
- Faz kabloları güç kenarından sağa (−z), 30 mm büküm payı; motor (x≈2365, z −129…−31) ≈250 mm, akü (x≥2575) ≈450 mm.
- Sinyal kabloları (JST, kart yüzünden dik çıkar = +x) bölme sacındaki ayrı rakorla kabine; faz hattından ayrı.
"""
import numpy as np
import build123d as bd
from cad import model

KX0 = 2170.0                     # kutu yüzü: bölme sacı 2165–2167 + 2 mm takviye levhası 2168–2170
DIS = (40.0, 150.0, 110.0)       # (x kalınlık, y, z)
Y0, Z_GUC = 110.0, -125.0        # kutu alt kenarı y, güç kenarı tarafı z (dış)
DUVAR = 2.0

def kart2arac(X, Y, h=0.0):
    """md kart koordinatı (sol üst, mm) → araç: PCB alt yüzü kutu tabanından 2+6 mm."""
    x = KX0 + DUVAR + 6.0 + h
    y = Y0 + DUVAR + 3.0 + X
    z = Z_GUC + DUVAR + 3.0 + Y
    return (x, y, z)

def kutu():
    dx, dy, dz = DIS
    c = (KX0 + dx / 2, Y0 + dy / 2, Z_GUC + dz / 2)
    s = bd.Box(dx, dy, dz).moved(bd.Location(c)).solid() - bd.Box(dx - 2 * DUVAR, dy - 2 * DUVAR, dz - 2 * DUVAR).moved(bd.Location(c)).solid()
    # güç kenarı (−z yüzü) kablo çıkışları: 5 pabuç konumunda Ø12 rakor delikleri
    for X in (4.0, 16.0, 27.5, 63.5, 99.5):      # BAT+ / BAT− (pabuçlar X=8'de üst üste: rakorlar 12 mm ayrık), faz A/B/C
        p = kart2arac(X, 0, 8)
        s -= bd.Solid.make_cylinder(6, 10, bd.Plane(origin=(p[0], p[1], Z_GUC - 4), z_dir=(0, 0, 1)))
    # USB-C: alt kenar (kart Y=100 → +z yüzü), merkez X=85.5, 13×7
    p = kart2arac(85.5, 100, 3)
    s -= bd.Box(7, 13, 10).moved(bd.Location((p[0], p[1], Z_GUC + dz))).solid()
    # kapak (+x yüzü) havalandırma yarıkları: MOSFET sırası Y 0–30 bölgesi
    for i in range(6):
        p = kart2arac(20 + i * 18, 15, 0)
        s -= bd.Box(10, 3, 24).moved(bd.Location((KX0 + dx, p[1], p[2]))).solid()
    # JST bölgesi kablo geçişi (X110–135, Y46–92): kapakta 30×50 pencere (lastik conta)
    p = kart2arac(122.5, 69, 0)
    s -= bd.Box(10, 28, 48).moved(bd.Location((KX0 + dx, p[1], p[2]))).solid()
    s.label = "semg4_kutu"; s.color = "#334155"; return s

def kart():
    p0 = kart2arac(70, 50, 0.8)
    pcb = bd.Box(1.6, 140, 100).moved(bd.Location(p0)).solid()
    parts = [pcb]
    for i in range(4):                      # 4× 220 µF Ø12,5×25 (konum temsili, güç kenarına yakın)
        q = kart2arac(30 + i * 22, 30, 1.6)
        parts.append(bd.Solid.make_cylinder(6.25, 25, bd.Plane(origin=q, z_dir=(1, 0, 0))))
    q = kart2arac(122.5, 69, 1.6); parts.append(bd.Box(6, 25, 46).moved(bd.Location((q[0] + 3, q[1], q[2]))).solid())
    for X, Y in ((8, 13), (8, 25), (27.5, 9), (63.5, 9), (99.5, 9)):   # M4 pabuçlar
        q = kart2arac(X, Y, 1.6); parts.append(bd.Solid.make_cylinder(4, 6, bd.Plane(origin=q, z_dir=(1, 0, 0))))
    s = parts[0]
    for p in parts[1:]: s = s + p
    s.label = "semg4_kart"; s.color = "#15803d"; return s

def dikmeler():
    s = None
    for X, Y in ((4, 36), (136, 34), (4, 96), (136, 96)):    # H2 bilerek 2 mm yukarıda
        q = kart2arac(X, Y, -6)
        d = bd.Solid.make_cylinder(3, 6, bd.Plane(origin=q, z_dir=(1, 0, 0))) - bd.Solid.make_cylinder(1.6, 6, bd.Plane(origin=q, z_dir=(1, 0, 0)))
        s = d if s is None else s + d
    s.label = "semg4_dikmeler_M3"; s.color = "#a16207"; return s

def bolme_baglantisi():
    """Kutu 4 köşeden M4 perçin somunla (rivnut) bölme sacına. Sac bölgesine 2 mm Al takviye levhası 170×130."""
    dx, dy, dz = DIS
    lev = bd.Box(2, dy + 20, dz + 20).moved(bd.Location((KX0 - 1, Y0 + dy / 2, Z_GUC + dz / 2))).solid()
    lev.label = "semg4_takviye_levhasi"; lev.color = "#94a3b8"; return lev

def parcalar():
    return [kutu(), kart(), dikmeler(), bolme_baglantisi()]

KUTLE = dict(kart=0.095, vida_dikme=0.025, kutu_PETG=0.13, takviye=0.12)

@model
def semg4_modul():
    return bd.Compound(children=parcalar(), label="semg4")

if __name__ == "__main__":
    h = semg4_modul(); print("semg4", h.id)
