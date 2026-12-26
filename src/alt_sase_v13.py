"""V13 alt şase (27 Ara 2026, kaptan onayı: V5 kulak + eksikleri ekle + tekerlere oturmuş çizim).
Girdi: out/v13/alt_sase_v13.step (kaptan + arkadaşın 26.12.26 f3d'si, araclar/f3d_okuyucu/alt_sase_v13.py).
Değişiklikler (DEVIR/21 §6–7):
  - taban enine boruları x 175/475/2300/2600 kalkar; pivot istasyonlarında 30x50x2 enine: x 395, 525, 2385, 2565
  - x 290'a 30x30x2 enine (kremayer braketi tabanı), kremayer braketleri bunun üstünde
  - 8 alt pivot: 6 mm U kelepçe (ray üst/yan/alt; dikme ayağında üst kanat dikmenin iki yanında) + 6 mm kulak, çatal 24, M10
  - 8 üst pivot: ön üst kirişte / arka dikmede aynı kelepçe
  - 4 amortisör üst askısı (ön: üst kirişten; arka: yeni 30x30 kiriş y 213, x 2165–2370)
Çıktı: out/v13/alt_sase_v13_V5.step + .json; VACCINO_V13_MONTAJ=<01b.step>,<01c.step> verilirse süspansiyon/tahrikle
çakışma denetimi + GLB (out/v13/alt_sase_v13_tekerli.glb)."""
import build123d as bd, json, os, sys
import numpy as np

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HP = json.load(open(f"{KOK}/out/susp_kinematik.json"))
G, T, R, DEL = 44.0, 6.0, 16.0, 5.1            # çatal aralığı (V12 salıncak iç yuvası 36 mm + 2×4 ara burç; eski kulak aralığı 44 [Ölçüm, 01b STEP]), kulak/kelepçe kalınlığı, kulak ucu, M10 delik
XA = G / 2 + T + 15                             # kelepçe yarı boyu (x)

def kutu(x0, x1, y0, y1, z0, z1):
    return bd.Box(x1 - x0, y1 - y0, z1 - z0).moved(bd.Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)))

def boru_z(xc, yc, w_y, z0, z1, w_x=30.0, t=2.0):      # z boyunca dikdörtgen profil
    return kutu(xc - w_x / 2, xc + w_x / 2, yc - w_y / 2, yc + w_y / 2, z0, z1) - kutu(xc - w_x / 2 + t, xc + w_x / 2 - t, yc - w_y / 2 + t, yc + w_y / 2 - t, z0 - 1, z1 + 1)

def boru_x(x0, x1, yc, zc, w=30.0, t=2.0):              # x boyunca kare profil
    return kutu(x0, x1, yc - w / 2, yc + w / 2, zc - w / 2, zc + w / 2) - kutu(x0 - 1, x1 + 1, yc - w / 2 + t, yc + w / 2 - t, zc - w / 2 + t, zc + w / 2 - t)

def kulak_cifti(xc, py, pz, sg, z_kok, y_alt, y_ust, gap=G, t=T, r=R):
    """İki kulak (normal x), kök z_kok'ta (dış yüz), pivot (py, pz); sg = +1 sol / −1 sağ."""
    out = []
    for s in (-1, 1):
        xm = xc + s * (gap / 2 + t / 2)
        ya, yu = min(y_alt, py - r), max(y_ust, py + r)
        z_a, z_u = sorted((z_kok, pz))
        k = kutu(xm - t / 2, xm + t / 2, ya, yu, z_a, z_u) if abs(pz - z_kok) > 0.1 else None
        c = bd.Cylinder(r, t).rotate(bd.Axis.Y, 90).moved(bd.Location((xm, py, pz)))
        k = c if k is None else k + c
        k -= bd.Cylinder(DEL, t + 2).rotate(bd.Axis.Y, 90).moved(bd.Location((xm, py, pz)))
        out.append(k)
    return out

def u_kelepce_ray(x, piv, sg, yc, h, dikme_x=None, iki_kanat=False, xa=None):
    XA_ = XA if xa is None else xa
    """Ray (x boyunca, merkez y=yc, yükseklik h, dış yüz z=sg*265) üstüne U kelepçe + kulaklar."""
    zf = sg * 265.0; zo = zf + sg * T; zi = sg * 235.0
    yb, yt = yc - h / 2, yc + h / 2
    p = kutu(x - XA_, x + XA_, yb - T, yt + T, *sorted((zf, zo)))                 # yan plaka
    ust = kutu(x - XA_, x + XA_, yt, yt + T, *sorted((zi, zo)))
    alt = kutu(x - XA_, x + XA_, yb - T, yb, *sorted((zi, zo)))
    if dikme_x is not None:                                                     # dikme ayağı/başı: kanat dikmenin iki yanında
        d = kutu(dikme_x - 15, dikme_x + 15, -1000, 1000, *sorted((zi, zf)))
        if iki_kanat or yc < 100: ust = ust - d
        if iki_kanat or yc >= 100: alt = alt - d
    p = p + ust + alt
    p = p - kutu(x - G / 2, x + G / 2, yb, yt, *sorted((zf - sg, zo + sg)))   # salıncak yuvası buraya girer (ray yüzüne 2 mm); kanatlar tam kalır (yuva kanada ≤0,2 mm, pah) — FEA V7
    for k in kulak_cifti(x, piv[1], sg * piv[2], sg, zo, yb - T, yt + T): p = p + k
    return p

def u_kelepce_dikme(x, piv, sg):
    """Arka üst pivot: dikey dikme (x merkez, z merkez sg*250) üstüne U kelepçe (dış + ön + arka yüz) + kulaklar."""
    zf = sg * 265.0; zo = zf + sg * T; zi = sg * 235.0; y0, y1 = piv[1] - 31, piv[1] + 31
    p = kutu(x - XA, x + XA, y0, y1, *sorted((zf, zo)))
    p = p - kutu(x - G / 2, x + G / 2, y0 - 1, y1 + 1, *sorted((zf - sg, zo + sg)))
    p = p + kutu(x - 15 - T, x - 15, y0, y1, *sorted((zi, zf))) + kutu(x + 15, x + 15 + T, y0, y1, *sorted((zi, zf)))
    for k in kulak_cifti(x, piv[1], sg * piv[2], sg, zo, y0, y1): p = p + k
    return p

def amortisor_askisi(sh, sg, y_kiris_alt, kiris_h=30.0):
    """Amortisör üst gözü: kirişin (x boyunca, z merkez sg*250, alt yüz y_kiris_alt) altına sarılı askı + iki kulak (normal x)."""
    x = sh[0]; zc = sg * 250.0; GA = 42.0; xa = GA / 2 + T + 8
    yb, yt = y_kiris_alt, y_kiris_alt + kiris_h
    p = kutu(x - xa, x + xa, yb - T, yb, zc - 15 - T, zc + 15 + T)                       # alt plaka
    p = p + kutu(x - xa, x + xa, yb - T, yt, *sorted((zc - sg * 15, zc - sg * (15 + T))))   # iç yan plaka (dış yan: üst salıncak yuvası)
    r = 14.0
    for s in (-1, 1):
        xm = x + s * (GA / 2 + T / 2)
        k = kutu(xm - T / 2, xm + T / 2, sh[1], yb - T, sg * sh[2] - r, sg * sh[2] + r) + bd.Cylinder(r, T).rotate(bd.Axis.Y, 90).moved(bd.Location((xm, sh[1], sg * sh[2])))
        k -= bd.Cylinder(DEL, T + 2).rotate(bd.Axis.Y, 90).moved(bd.Location((xm, sh[1], sg * sh[2])))
        p = p + k
    return p

def sase():
    kaynak = bd.import_step(f"{KOK}/out/v13/alt_sase_v13.step")
    bil = json.load(open(f"{KOK}/out/v13/alt_sase_v13.json"))["parcalar"]
    sol = kaynak.solids()
    assert len(sol) == len(bil)
    CIKAR = {"cubuk_90", "cubuk_92", "cubuk_94", "cubuk_95"}         # x 2300, 475, 175, 2600
    KAYDIR = {"cubuk_11": 25.0, "cubuk_13": 25.0, "cubuk_25": 25.0, "cubuk_27": 25.0, "cubuk_20": 25.0}   # amortisörden açıklık (ön 20,7 / arka 16,6 mm) [Ölçüm]
    parcalar = [(b["ad"], s.moved(bd.Location((KAYDIR.get(b["ad"], 0.0), 0, 0))), "profil") for b, s in zip(bil, sol) if b["ad"] not in CIKAR]
    for x in (395.0, 525.0, 2385.0, 2565.0):
        parcalar.append((f"enine_30x50_x{x:.0f}", boru_z(x, 0.0, 50.0, -235.0, 235.0), "profil"))
    parcalar.append(("enine_30x30_x290_kremayer", boru_z(290.0, 0.0, 30.0, -235.0, 235.0), "profil"))
    for sg, ys in ((1, "sol"), (-1, "sag")):
        k = kutu(2165.0, 2785.0, 206.0, 256.0, sg * 250 - 15, sg * 250 + 15) - kutu(2164.0, 2786.0, 208.0, 254.0, sg * 250 - 13, sg * 250 + 13)
        parcalar.append((f"yan_kiris_30x50_arka_{ys}", k, "profil"))          # arka üst pivotlar + amortisör askısı taşıyıcısı (dikmelerde bölünür)
    on, ar = HP["on"]["hardpoint"], HP["arka"]["hardpoint"]
    for sg, ys in ((1, "sol"), (-1, "sag")):
        for k in ("LF", "LR"):
            dx_on = {"LF": 395.0, "LR": 550.0}[k]; dx_ar = {"LF": 2410.0, "LR": 2565.0}[k]
            parcalar.append((f"kelepce_on_{k}_{ys}", u_kelepce_ray(on[k][0], on[k], sg, 0.0, 50.0, dikme_x=dx_on), "kelepce"))
            parcalar.append((f"kelepce_arka_{k}_{ys}", u_kelepce_ray(ar[k][0], ar[k], sg, 0.0, 50.0, dikme_x=dx_ar), "kelepce"))
        for k in ("UF", "UR"):
            parcalar.append((f"kelepce_on_{k}_{ys}", u_kelepce_ray(on[k][0], on[k], sg, 250.0, 30.0, dikme_x={"UF": 395.0, "UR": 550.0}[k]), "kelepce"))
        parcalar.append((f"kelepce_arka_UF_{ys}", u_kelepce_ray(ar["UF"][0], ar["UF"], sg, 231.0, 50.0, dikme_x=2410.0, iki_kanat=True, xa=G / 2 + T), "kelepce"))
        parcalar.append((f"kelepce_arka_UR_{ys}", u_kelepce_ray(ar["UR"][0], ar["UR"], sg, 231.0, 50.0, dikme_x=2565.0, iki_kanat=True, xa=G / 2 + T), "kelepce"))
        parcalar.append((f"amortisor_askisi_on_{ys}", amortisor_askisi(on["SH_U"], sg, 235.0), "kelepce"))
        parcalar.append((f"amortisor_askisi_arka_{ys}", amortisor_askisi(ar["SH_U"], sg, 206.0, 50.0), "kelepce"))
        # kremayer braketi: x 290 enine üstünde, eski braketin yeri (z 103–133), y 15 → 112
        kb = kutu(265, 315, 15, 112, *sorted((sg * 103, sg * 133))) - bd.Cylinder(19.5, 40).moved(bd.Location((290, 87, sg * 118)))   # Ø38 kremayer gövdesini sarar
        parcalar.append((f"kremayer_braketi_{ys}", kb, "kelepce"))
    return parcalar

def renk(ad):
    if ad.startswith(("kelepce", "amortisor_askisi", "kremayer_braketi")): return bd.Color(0.95, 0.45, 0.1)
    if ad.startswith(("lastik",)): return bd.Color(0.08, 0.08, 0.08)
    if ad.startswith(("jant", "fren_diski")): return bd.Color(0.55, 0.56, 0.58)
    if ad.startswith(("coilover_yay",)): return bd.Color(0.85, 0.15, 0.12)
    if ad.startswith(("coilover", "kaliper")): return bd.Color(0.9, 0.75, 0.1)
    if "salincak" in ad or ad.startswith("rot"): return bd.Color(0.15, 0.17, 0.2)
    if ad.startswith(("porya", "gobek", "disk_tas", "rulman")): return bd.Color(0.7, 0.72, 0.75)
    if ad.startswith(("enine", "amortisor_kirisi", "yan_kiris", "halka", "cubuk")): return bd.Color(0.82, 0.84, 0.87)
    return bd.Color(0.35, 0.45, 0.6)

if __name__ == "__main__":
    P = sase()
    for ad, s, _ in P:
        s.label = ad; s.color = renk(ad)
    bd.export_step(bd.Compound(children=[s for _, s, _ in P], label="alt_sase_v13_V5"), f"{KOK}/out/v13/alt_sase_v13_V5.step")
    kut = sum(s.volume for _, s, _ in P) * 2.7e-6
    print(len(P), "parça", round(kut, 2), "kg")
    ozet = dict(parca_sayisi=len(P), kutle_kg=round(kut, 2), parcalar=[dict(ad=a, tur=t, hacim_cm3=round(s.volume / 1e3, 1)) for a, s, t in P])
    montaj = os.environ.get("VACCINO_V13_MONTAJ")
    if montaj:
        ESKI = ("salincak_kulagi_", "amortisor_ust_braketi_", "kremayer_braketi_")
        dis = []
        for f in montaj.split(","):
            c = bd.import_step(f)
            for ch in c.children:
                if ch.label and not ch.label.startswith(ESKI) and ch.solids():
                    dis.append((ch.label, ch))
        cak = []
        for a, s, _ in P:
            bs = s.bounding_box()
            for b, o in dis:
                bo = o.bounding_box()
                if bs.min.X > bo.max.X or bo.min.X > bs.max.X or bs.min.Y > bo.max.Y or bo.min.Y > bs.max.Y or bs.min.Z > bo.max.Z or bo.min.Z > bs.max.Z: continue
                try: v = (s & o).volume
                except Exception: v = -1
                if abs(v) > 1.0: cak.append(dict(sase=a, parca=b, hacim_mm3=round(v, 1)))
        ozet["cakisma"] = cak; ozet["dis_parca_sayisi"] = len(dis)
        print("çakışma", len(cak)); [print(" ", c) for c in cak]
        for b, o in dis: o.color = renk(b)
        tum = bd.Compound(children=[s for _, s, _ in P] + [o for _, o in dis])
        bd.export_gltf(tum, f"{KOK}/out/v13/alt_sase_v13_tekerli.glb", binary=True, linear_deflection=0.5, angular_deflection=0.3)
    json.dump(ozet, open(f"{KOK}/out/v13/alt_sase_v13_V5.json", "w"), indent=1, ensure_ascii=False)
