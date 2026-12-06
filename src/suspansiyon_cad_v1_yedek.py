"""Vaccino süspansiyon CAD: çift salıncak (E355 Ø25×2.5 alt bacak + Ø20×2 ara bağ, Ø20×2 üst), DNM RCP2S 190×51 temsili
coilover, rot/toe kolları, merkez girişli kremayer, 16" teker (referans). Göbek/porya çizilmedi (sonraki adım).
Hardpointler out/susp_kinematik.json'dan; sağ taraf z aynası."""
import json
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model

ROOT = Path(__file__).parent.parent
D = json.loads((ROOT / "out" / "susp_kinematik.json").read_text())

def cyl(a, b, r, ri=0.0):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    pl = bd.Plane(origin=tuple(a), z_dir=tuple(d / L)); s = bd.Solid.make_cylinder(r, L, pl)
    return s - bd.Solid.make_cylinder(ri, L, pl) if ri > 0 else s

def housing(p, axis, r=15, L=24):
    p = np.asarray(p, float); axis = np.asarray(axis, float) / np.linalg.norm(axis)
    return cyl(p - axis * L / 2, p + axis * L / 2, r)

def mirror(p, side):
    p = np.array(p, float); p[2] *= side; return p

def catal(eye, arm_from, gap=13.0, tab_t=5.0, r=15.0):
    """Salıncak ucu çatalı: porya gözünü (x ekseni) iki taraftan saran plakalar + M10 cıvata.
    eye: göz merkezi; arm_from: kolların geldiği yön için referans nokta (sadece görsel bağ)."""
    eye = np.asarray(eye, float); parts = None
    for sx in (-1, 1):
        x = eye[0] + sx * (gap / 2 + tab_t / 2)
        tab = cyl([x - tab_t / 2, eye[1], eye[2]], [x + tab_t / 2, eye[1], eye[2]], r)
        parts = tab if parts is None else parts + tab
    bolt = cyl(eye - [gap / 2 + tab_t + 4, 0, 0], eye + [gap / 2 + tab_t + 4, 0, 0], 5.0)
    # çatal gövdesi: gözden kollara doğru 28 mm'lik köprü
    v = np.asarray(arm_from, float) - eye; v[0] = 0; v /= np.linalg.norm(v)
    kopru = cyl(eye + v * 17, eye + v * 30, 10)            # göz (r16) dışından başlar
    return parts + bolt + kopru

def corner(ad, side, teker=True):
    h = {k: mirror(v, side) for k, v in D[ad]["hardpoint"].items()}
    parts = []
    def add(s, label, color):
        s.label = label; s.color = color; parts.append(s)
    tag = f"{ad}_{'sol' if side > 0 else 'sag'}"
    # alt salıncak
    zl = h["SH_L"][2]
    tf = (zl - h["LF"][2]) / (h["LBJ"][2] - h["LF"][2]); Pf = h["LF"] + tf * (h["LBJ"] - h["LF"])
    tr = (zl - h["LR"][2]) / (h["LBJ"][2] - h["LR"][2]); Pr = h["LR"] + tr * (h["LBJ"] - h["LR"])
    def geri(p, q, d=30.0):
        v = np.asarray(q, float) - np.asarray(p, float); v[0] = 0; return np.asarray(p, float) + v / np.linalg.norm(v) * d
    LBJc = geri(h["LBJ"], (h["LF"] + h["LR"]) / 2); UBJc = geri(h["UBJ"], (h["UF"] + h["UR"]) / 2)
    alt = cyl(h["LF"], LBJc, 12.5, 10) + cyl(h["LR"], LBJc, 12.5, 10) + cyl(Pf, Pr, 10, 8)
    alt += housing(h["LF"], [1, 0, 0]) + housing(h["LR"], [1, 0, 0]) + catal(h["LBJ"], (h["LF"] + h["LR"]) / 2)
    near = Pr if ad == "on" else Pf
    # amortisör alt bağlantısı: gözün iki yanında (±x, göz ekseni x) bacağa kaynaklı iki kulak (6061 değil: salıncakla aynı E355, 4 mm)
    shl = h["SH_L"]; bacak = (h["LR"], h["LBJ"]) if ad == "on" else (h["LF"], h["LBJ"])
    d_ = bacak[1] - bacak[0]; tb = np.clip((shl - bacak[0]) @ d_ / (d_ @ d_), 0, 1); kok = bacak[0] + tb * d_
    cat = None
    for sx in (-1, 1):
        o = np.array([sx * 13.5, 0, 0]); o2 = np.array([sx * 15.5, 0, 0])
        ayak = np.array([shl[0] + o2[0], kok[1], kok[2]])                    # kulak kolu plaka düzleminde, bacak yüksekliğine iner
        k_ = cyl(shl + o - [2, 0, 0], shl + o + [2, 0, 0], 13) + cyl(ayak, shl + o2, 4.0) + bd.Solid.make_sphere(4.0).moved(bd.Location(tuple(ayak)))
        cat = k_ if cat is None else cat + k_
    xs_ = sorted([shl[0] - 15.5, shl[0] + 15.5, kok[0]])
    cat = cat + cyl([xs_[0], kok[1], kok[2]], [xs_[-1], kok[1], kok[2]], 4.0)  # taban çubuğu: iki kulak kolunu bacağa bağlar (gözün altında)
    cat = cat - cyl(shl - [17, 0, 0], shl + [17, 0, 0], 5.2)
    alt += cat
    add(alt, f"alt_salincak_{tag}", "#d97706")
    ust = cyl(h["UF"], UBJc, 10, 8) + cyl(h["UR"], UBJc, 10, 8)
    ust += housing(h["UF"], [1, 0, 0]) + housing(h["UR"], [1, 0, 0]) + catal(h["UBJ"], (h["UF"] + h["UR"]) / 2)
    add(ust, f"ust_salincak_{tag}", "#f59e0b")
    # coilover (temsili): gövde Ø30 üstten, mil Ø12, yay Ø60/Ø52 ortada, gözler
    a, b = h["SH_U"], h["SH_L"]; L = np.linalg.norm(b - a); u = (b - a) / L
    co = cyl(a + u * 34, a + u * 0.55 * L, 15) + cyl(a, a + u * 34, 6) + cyl(a + u * 0.5 * L, b, 6) + cyl(a + u * 0.18 * L, a + u * 0.80 * L, 30, 26)   # gövde gözden Ø16 boyunla ayrılır
    co += housing(a, [1, 0, 0], 11, 22) + housing(b, [1, 0, 0], 11, 22)                       # göz ekseni x
    co -= cyl(a - [12, 0, 0], a + [12, 0, 0], 5.2) + cyl(b - [12, 0, 0], b + [12, 0, 0], 5.2)   # M10 cıvata delikleri
    add(co, f"coilover_{tag}", "#dc2626")
    x_dikme = 525.0 if ad == "on" else 2385.0                   # üst göz dikmenin 40 mm önünde
    ub = None
    for sx in (-1, 1):
        pl = cyl(a + [sx * 11.5, 0, 0], a + [sx * 15.5, 0, 0], 14)
        ub = pl if ub is None else ub + pl
    ub = ub + bd.Box(x_dikme - (a[0] + 11.5), 16, 36, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((a[0] + 11.5, a[1] + 8, a[2] + side * 4))).solid()   # bağ kolu gözün üstünde
    ub = ub - cyl(a - [17, 0, 0], a + [17, 0, 0], 5.2) - cyl(a - [11.4, 0, 0], a + [11.4, 0, 0], 16)   # cıvata deliği, göz boşluğu
    add(ub, f"amortisor_ust_braketi_{tag}", "#94a3b8")
    # rot / toe kolu
    re = h["TRo"] - np.array([0, 13.0, 0])            # rot başı gözü porya kolunun altında
    dr = (re - h["TRi"]) / np.linalg.norm(re - h["TRi"])
    rot = cyl(h["TRi"] + dr * 4, re, 7) + housing(re, [0, 1, 0], 12, 13) + cyl(re - [0, 9, 0], h["TRo"] + [0, 10, 0], 5.0)
    add(rot, f"{'rot' if ad == 'on' else 'toe_kolu'}_{tag}", "#64748b")
    # teker (referans): R250, genişlik 90, jant içi boş (R185)
    if teker:
        wc = h["WC"]; t = cyl(wc - np.array([0, 0, 45]), wc + np.array([0, 0, 45]), 250, 185)
        add(t, f"teker_{tag}", "#1f2937")
    return parts

def kremayer():
    h = D["on"]["hardpoint"]; x, y, zi = h["TRi"][0], h["TRi"][1], h["TRi"][2]
    s = cyl([x, y, -230], [x, y, 230], 22) + cyl([x, y, -zi], [x, y, zi], 10)
    s += cyl([x, y, 0], [x + 60, y + 120, 0], 12)        # merkez pinyon girişi (mil yönü temsili)
    s.label = "kremayer_merkez_girisli"; s.color = "#475569"
    return s

@model
def suspansiyon():
    parts = []
    for ad in ("on", "arka"):
        for side in (1, -1):
            parts += corner(ad, side)
    parts.append(kremayer())
    return bd.Compound(parts, label="suspansiyon")

if __name__ == "__main__":
    s = suspansiyon()
    print("parça:", len(s.shape.solids()))
