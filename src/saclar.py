"""Vaccino saclar Rev B (4 Ara 2026): taban sacı tam kaplama + bölme sacı (yangın bariyeri, Madde 27) hücre panelleri.
Taban: 1 mm EN AW-5754-H22, alt boruların altında (Y −16,5…−15,5), burundan arka uca tek dış hat; dış borular üzerine 15 mm taşar,
       alt borulara perçinli (boru ekseni boyunca 100 mm aralık). Eski iki parçalı (kabin + burun) sacın yerini alır.
Bölme: ana halka düzleminde (X = 2150, boru ekseni) halkanın dış hattı; her boru (kesişen ve düzlem içi) r = 15,5 mm ile
       çıkarılır → sac yalnız boruların arasındaki hücreleri doldurur, hiçbir borunun içinden geçmez. Borulara kaynaklı
       15×1,5 köşebent / perçinle tutturulur (çizilmedi). Kemer kayışlarının geçtiği yarıklar kemer.oyuklar() ile açılır.
Koordinat: şase (X geri, Y yukarı, Z sola), mm."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import sase_v3 as S

RHO_AL = 2.66e-6          # kg/mm³ (5754)
T = 1.0

def _boru(a, b, r):
    d = b - a; L = float(np.linalg.norm(d))
    return bd.Solid.make_cylinder(r, L, bd.Plane(origin=tuple(a), z_dir=tuple(d / L)))

def borular(x0, x1, r):
    out = []
    for p in S.BORULAR:
        a, b = S.X[p["a"]].astype(float), S.X[p["b"]].astype(float)
        if max(a[0], b[0]) < x0 or min(a[0], b[0]) > x1: continue
        out.append(_boru(a, b, r))
    return out

# taban dış hattı (X, Z sol yarı), dış borulardan 15 mm taşar
TABAN_HAT = [(-15, 265), (770, 265), (838, 328), (1150, 615), (2150, 615), (2165, 265), (2815, 265)]

def taban():
    yar = TABAN_HAT
    pts = [(x, z) for x, z in yar] + [(x, -z) for x, z in reversed(yar)]
    w = bd.Wire.make_polygon([bd.Vector(x, -16.5, z) for x, z in pts], close=True)
    s = bd.extrude(bd.Face(w), T, dir=(0, 1, 0))
    s = s.solid() if hasattr(s, "solid") else s
    s.label = "taban_saci_1mm_Al"; s.color = "#d4d8de"
    return s

HALKA_HAT = [(-600, 0), (600, 0), (600, 550), (320, 950), (-320, 950), (-600, 550)]   # (Z, Y) ana halka X=2150

def bolme():
    w = bd.Wire.make_polygon([bd.Vector(2150 - T / 2, y, z) for z, y in HALKA_HAT], close=True)
    s = bd.extrude(bd.Face(w), T, dir=(1, 0, 0))
    for b in borular(2100, 2200, 15.5):
        if b.bounding_box().max.X < 2149 or b.bounding_box().min.X > 2151: continue
        s = s - b
    parcalar = sorted(s.solids(), key=lambda q: -q.volume)
    parcalar = [q for q in parcalar if q.volume > 2000]                  # kırıntılar (düğüm köşeleri) atılır
    alt = [q for q in parcalar if q.center().Y < 560]; ust = [q for q in parcalar if q.center().Y >= 560]
    out = []
    for ad, grup in (("bolme_saci_alt", alt), ("bolme_saci_ust", ust)):
        c = bd.Compound(children=grup) if len(grup) > 1 else grup[0]
        g = c.solids()
        s2 = g[0]
        for q in g[1:]: s2 = s2 + q
        s2.label = ad; s2.color = "#c3c8cf"; out.append(s2)
    return out

def kutleler():
    return {p.label: round(p.volume * RHO_AL, 2) for p in [taban()] + bolme()}

def parcalar():
    return [taban()] + bolme()

@model
def saclar():
    return bd.Compound(children=parcalar(), label="saclar")

if __name__ == "__main__":
    h = saclar(); print("saclar", h.id)
