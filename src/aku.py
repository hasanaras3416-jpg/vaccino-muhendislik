"""Tahrik aküsü (v1, 3 Ara 2026): 15s3p LiFePO₄, HDA Power 32700 6000 mAh — 48 V nominal, 54,75 V maks (≤60 V, 57a), 864 Wh (≤1000 Wh).
Düzen 9 × 5 (hücreler dik): z boyunca 9 sıra, x boyunca 5 sıra, 34 mm aralık → blok 306 × 170 × 70 mm.
Tek paket (57a-i): hücreler + nikel şeritler + hücre tutucular + BMS (metal kasa, dik) aynı saydam PC kutuda; yalnız (+) ve (−) çıkar.
Kesintisiz 1,5 mm çelik tepsi (57d-vi) x 2600 / 2800 borularına yalıtımlı cıvatalı. Koordinat: şase, mm."""
import numpy as np
import build123d as bd
from cad import model

X0, X1, Z0, Y0 = 2578.0, 2792.0, 157.0, 16.5      # kutu dış sınırları (x), z ±Z0, tepsi üstü y
P = 34.0; D = 32.0; H = 70.0
def kutu(c, s): return bd.Box(*s).moved(bd.Location(tuple(c))).solid()

def tepsi():
    s = kutu([(X0 + X1) / 2, Y0 - 0.75, 0], [X1 - X0 + 8, 1.5, 2 * Z0 + 8])
    for zz in (-1, 1):
        s = s + kutu([(X0 + X1) / 2, Y0 + 9, zz * (Z0 + 3.25)], [X1 - X0 + 8, 18, 1.5])     # yan kenarlar (taşma tutucu)
    s.label = "aku_celik_tepsi"; s.color = "#52525b"; return s

def kutu_pc():
    yb = Y0; yt = Y0 + 3 + 4 + H + 4 + 1.5 + 3        # +1,5: nikel şerit ve yalıtım pulu
    dis = kutu([(X0 + X1) / 2, (yb + yt) / 2, 0], [X1 - X0, yt - yb, 2 * Z0])
    ic = kutu([(X0 + X1) / 2, (yb + yt) / 2, 0], [X1 - X0 - 6, yt - yb - 6, 2 * Z0 - 6])
    s = dis - ic
    s = s - bd.Solid.make_cylinder(9, 6, bd.Plane(origin=(X1 - 3.1, yt - 22, 40), z_dir=(1, 0, 0)))    # (+) rakoru
    s = s - bd.Solid.make_cylinder(9, 6, bd.Plane(origin=(X1 - 3.1, yt - 22, -40), z_dir=(1, 0, 0)))   # (−) rakoru
    s.label = "aku_kutu_saydam_PC"; s.color = "#bfdbfe"; return s

def hucreler():
    xs = X0 + 3 + 4 + np.arange(5) * P + P / 2; zs = (np.arange(9) - 4) * P; yb = Y0 + 3 + 4
    out = None
    for x in xs:
        for z in zs:
            c = bd.Solid.make_cylinder(D / 2, H, bd.Plane(origin=(float(x), yb, float(z)), z_dir=(0, 1, 0)))
            out = c if out is None else out + c
    out.label = "aku_hucreler_15s3p_LFP_32700"; out.color = "#2563eb"; return out

def tutucular():
    xa, xb = X0 + 3 + 4, X0 + 3 + 4 + 5 * P; yb = Y0 + 3
    s = kutu([(xa + xb) / 2, yb + 2, 0], [xb - xa, 4, 9 * P]) + kutu([(xa + xb) / 2, yb + 4 + H + 2, 0], [xb - xa, 4, 9 * P])
    for x in X0 + 7 + np.arange(5) * P + P / 2:                                  # hücre delikleri (yuvalar)
        for z in (np.arange(9) - 4) * P:
            s = s - bd.Solid.make_cylinder(D / 2, H + 8, bd.Plane(origin=(float(x), yb, float(z)), z_dir=(0, 1, 0)))
    nk = kutu([(xa + xb) / 2, yb + 4 + H + 4.15, 0], [xb - xa - 4, 0.3, 9 * P - 4])   # nikel şerit tabakası (temsili)
    s = s + nk
    s.label = "aku_hucre_tutucu_nikel"; s.color = "#e5e7eb"; return s

def bms():
    s = kutu([X1 - 3 - 11, Y0 + 3 + 4 + H / 2, 0], [22, H, 140])               # kutu iç duvarına dayalı, cıvatalı
    s.label = "aku_BMS_15s_LFP_metal"; s.color = "#9ca3af"; return s

def parcalar():
    return [tepsi(), kutu_pc(), hucreler(), tutucular(), bms()]

def kutle():
    return dict(hucre=45 * 0.145, tutucu_nikel=0.45, bms=0.55, kutu_pc=0.75, tepsi=1.3)

@model
def aku_paketi():
    return bd.Compound(children=parcalar(), label="aku_paketi")
