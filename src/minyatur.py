"""Vaccino avuç içi minyatür (3B baskı, tek gövde STL).
İlk baskıda 1:25 ölçekte borular ~1,2 mm kaldı ve koptu. Bu sürüm:
  - Ölçek 1:20 (boy ≈ 140 mm). Bütün borular baskıda en az Ø2,2 mm (gerçekte Ø44–48'e eşdeğer kalınlaştırma, görsel olarak tok).
  - Düğümlerde küre (kaynak kümesi) → kopmaya en açık yer olan boru uçları dolu bağlanır.
  - Taban sacı dolu plaka (şaseyi rijitleştirir, baskıda ana gövde).
  - Ön/arka çift salıncak, dikmeler, rot, coilover gövdesi, tekerlekler, motor-diferansiyel + akslar, akü kutusu,
    koltuk, direksiyon simidi ve sürücü (gerçek göz/kalça/omuz/diz/bilek noktalarından basit hacimler).
  - Tekerlek altları 0,4 mm düzlenir: baskı tablasına 4 temas yüzeyi.
Koordinat: model X geri, Y yukarı, Z sola (mm) → STL Z yukarı, tabla z=0.
Çalıştır: python3 src/minyatur.py [olcek=20] → export/minyatur/vaccino_minyatur_1-20.stl (+ _sasesiz_tekerlek varyantı yok)"""
import json, struct, sys
from pathlib import Path
import numpy as np
import manifold3d as mf

ROOT = Path(__file__).parent.parent
OLCEK = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
MIN_D_BASKI = 2.2                                  # mm, baskıda en ince çubuk
R_MIN = MIN_D_BASKI / 2 * OLCEK                    # gerçek ölçekte yarıçap karşılığı
SEG = 20

G = json.loads((ROOT / "out/v31_graph.json").read_text()); N = np.array(G["nodes"], float)
HP = json.loads((ROOT / "out/susp_kinematik.json").read_text())
HIP = np.array([1508.0, 130.0]); OMUZ = np.array([1858.0, 510.0]); KASK = np.array([1888.0, 702.0])
DIZ = np.array([1168.0, 240.0]); BILEK = np.array([728.0, 110.0]); SIMIT = np.array([1268.0, 530.0])

def cubuk(a, b, r):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    r = max(r, R_MIN)
    c = mf.Manifold.cylinder(L, r, r, SEG)
    u = d / L; th = np.degrees(np.arccos(np.clip(u[2], -1, 1))); ph = np.degrees(np.arctan2(u[1], u[0]))
    return c.rotate([0, th, 0]).rotate([0, 0, ph]).translate(a.tolist())

def kure(p, r): return mf.Manifold.sphere(max(r, R_MIN), SEG).translate(list(map(float, p)))
def kutu(p0, p1):
    p0, p1 = np.minimum(p0, p1), np.maximum(p0, p1)
    return mf.Manifold.cube((p1 - p0).tolist()).translate(p0.tolist())
def disk(merkez, r, w, eksen_z=True):
    return mf.Manifold.cylinder(w, r, r, 48).translate([merkez[0], merkez[1], merkez[2] - w / 2])

P = []
# 1) şase boruları + düğüm küreleri
R_BORU = 24.0
for a, b in G["members"]: P.append(cubuk(N[a], N[b], R_BORU))
for i in set(i for m in G["members"] for i in m): P.append(kure(N[i], R_BORU * 1.15))
# 2) taban sacı: y≈0 düğümlerinin dış zarfı (x-z), boru ekseninde 20 mm (baskıda 1 mm) plaka
taban = N[np.abs(N[:, 1]) < 5]
xs = np.unique(np.round(taban[:, 0]))
pts = []
for x in xs:
    zz = taban[np.abs(taban[:, 0] - x) < 1, 2]; pts += [(x, zz.min()), (x, zz.max())]
pts = np.array(pts)
hull = mf.Manifold.hull_points([[x, -10.0, z] for x, z in pts] + [[x, 10.0, z] for x, z in pts])
P.append(hull)
# 3) süspansiyon, dikme, rot, coilover, tekerlek (4 köşe)
def ayna(p, s): return [p[0], p[1], p[2] * s]
for eks in ("on", "arka"):
    h = HP[eks]["hardpoint"]
    for s in (1, -1):
        g = {k: np.array(ayna(v, s)) for k, v in h.items()}
        for a, b in (("LF", "LBJ"), ("LR", "LBJ"), ("UF", "UBJ"), ("UR", "UBJ")): P.append(cubuk(g[a], g[b], 13))
        for k in ("LF", "LR", "UF", "UR"): P.append(kure(g[k], 22))
        P += [cubuk(g["LBJ"], g["UBJ"], 26), kure(g["LBJ"], 28), kure(g["UBJ"], 28)]
        P.append(cubuk(g["TRi"], g["TRo"], 11)); P.append(kure(g["TRo"], 22))
        P.append(cubuk(g["SH_L"], g["SH_U"], 30)); P.append(cubuk(g["SH_L"], (g["SH_L"] + g["SH_U"]) / 2, 40))   # coilover gövde + yay hacmi
        # dikme gövdesi: LBJ-UBJ-WC üçgeninin dolgu bloğu + porya mili
        wc = g["WC"]; ic = np.array([wc[0], wc[1], wc[2] - 60 * s])
        P.append(mf.Manifold.hull_points([g["LBJ"].tolist(), g["UBJ"].tolist(), ic.tolist(), (g["LBJ"] + [0, 0, 8 * s]).tolist(),
                                          (g["UBJ"] + [0, 0, 8 * s]).tolist(), (ic + [25, 0, 0]).tolist(), (ic - [25, 0, 0]).tolist()]))
        P.append(cubuk(ic, wc, 30))
        # tekerlek: R250 × 90, jant çanağı her iki yanda 6 mm, göbek kapağı
        lastik = disk(wc, 250, 90)
        canak = disk(wc + [0, 0, 45 - 3], 205, 6.5) + disk(wc - [0, 0, 45 - 3], 205, 6.5)
        P.append(lastik - canak + disk(wc, 70, 96))
# 4) tahrik: motor-diferansiyel birimi + akslar, akü kutusu
P.append(kutu([2380, 40, -130], [2570, 200, 130]))
P.append(mf.Manifold.cylinder(260, 55, 55, 40).rotate([0, 90, 0]).translate([2120, 120, 0]))     # motor gövdesi (öne doğru)
for s in (1, -1): P.append(cubuk([2475, 115, 120 * s], [2475, 115, 440 * s], 15))
P.append(kutu([2575, 15, -158], [2795, 105, 158]))
# 5) koltuk + direksiyon + sürücü
kalca3 = lambda xy, z=0.0: np.array([xy[0], xy[1], z])
u = (OMUZ - HIP) / np.linalg.norm(OMUZ - HIP); n = np.array([u[1], -u[0]])          # sırt normali (arkaya)
sirt0, sirt1 = HIP + n * 95 - u * 40, OMUZ + n * 95 + u * 60
# (sırt çıtaları kaldırıldı: kabuk yeterli)
P.append(mf.Manifold.hull_points([kalca3(sirt0 + n * 0, z).tolist() for z in (-200, 200)] + [kalca3(sirt1, z).tolist() for z in (-200, 200)]
                                 + [kalca3(sirt0 + n * 25, z).tolist() for z in (-200, 200)] + [kalca3(sirt1 + n * 25, z).tolist() for z in (-200, 200)]))
oturak = mf.Manifold.hull_points([[x, y, z] for x in (HIP[0] - 330, HIP[0] + 60) for y in (HIP[1] - 105, HIP[1] - 80) for z in (-200, 200)])
P.append(oturak)
P.append(kutu([HIP[0] - 300, 0, -150], [HIP[0] + 40, HIP[1] - 100, 150]))                    # oturak ayağı → taban
# direksiyon: kolon + simit (simit düzlemi kolona dik)
from ic_donanim import KOLON_ALT  # noqa: E402  (yalnız sabit)
P.append(cubuk(kalca3(KOLON_ALT), kalca3(SIMIT), 12))
uk = (SIMIT - KOLON_ALT) / np.linalg.norm(SIMIT - KOLON_ALT)
for t in np.linspace(0, 2 * np.pi, 24, endpoint=False):
    a = kalca3(SIMIT) + np.array([-uk[1] * 150 * np.cos(t), uk[0] * 150 * np.cos(t), 150 * np.sin(t)])
    b = kalca3(SIMIT) + np.array([-uk[1] * 150 * np.cos(t + 2 * np.pi / 24), uk[0] * 150 * np.cos(t + 2 * np.pi / 24), 150 * np.sin(t + 2 * np.pi / 24)])
    P.append(cubuk(a, b, 16))
for t in (0, np.pi): P.append(cubuk(kalca3(SIMIT), kalca3(SIMIT) + np.array([-uk[1] * 150 * np.cos(t), uk[0] * 150 * np.cos(t), 0]), 14))
# sürücü
P.append(cubuk(kalca3(HIP), kalca3(OMUZ), 125))                                                 # gövde
P.append(cubuk(kalca3(HIP, -100), kalca3(HIP, 100), 95))
P.append(cubuk(kalca3(OMUZ, -170), kalca3(OMUZ, 170), 75))                                      # omuz hattı
P.append(cubuk(kalca3(OMUZ), kalca3(KASK), 50)); P.append(kure(kalca3(KASK), 140))              # boyun + kask
P.append(cubuk(kalca3(KASK) + [-40, 0, 0], kalca3(KASK) + [-150, 10, 0], 95))                   # vizör/çene hacmi
for s in (1, -1):
    P += [cubuk(kalca3(HIP, 100 * s), kalca3(DIZ, 110 * s), 70), kure(kalca3(DIZ, 110 * s), 62),
          cubuk(kalca3(DIZ, 110 * s), kalca3(BILEK, 120 * s), 52), cubuk(kalca3(BILEK, 120 * s), kalca3(BILEK, 120 * s) + [-40, 150, 0], 45)]
    el = kalca3(SIMIT) + np.array([-uk[1] * 30, uk[0] * 30, 150 * s])
    dirsek = (kalca3(OMUZ, 190 * s) + el) / 2 + np.array([60, -150, 25 * s])
    P += [cubuk(kalca3(OMUZ, 190 * s), dirsek, 48), kure(dirsek, 46), cubuk(dirsek, el, 40), kure(el, 45)]

M = mf.Manifold.batch_boolean(P, mf.OpType.Add)
if "--tani" in sys.argv:
    for k in M.decompose(): print(round(k.volume()), [round(v) for v in k.bounding_box()])
    sys.exit()
M = max(M.decompose(), key=lambda k: k.volume())     # iç boşluk kabukları (kapalı hava cepleri) doldurulur
# baskı yönü: (x, y, z) → (x, -z, y), tabla = lastik altı; 0,4 mm (baskı) düzlem
M = M.rotate([90, 0, 0])
bb = M.bounding_box(); zmin = bb[2]
M = M.translate([-bb[0], -bb[1], -zmin]).trim_by_plane([0, 0, 1], 0.4 * OLCEK).translate([0, 0, -0.4 * OLCEK])
M = M.scale([1 / OLCEK] * 3)

def stl_yaz(m, yol):
    me = m.to_mesh(); V = np.asarray(me.vert_properties)[:, :3]; F = np.asarray(me.tri_verts)
    with open(yol, "wb") as f:
        f.write(b"Vaccino minyatur".ljust(80, b" ")); f.write(struct.pack("<I", len(F)))
        for t in F:
            a, b, c = V[t]; nn = np.cross(b - a, c - a); l = np.linalg.norm(nn); nn = nn / l if l else nn
            f.write(struct.pack("<12fH", *nn, *a, *b, *c, 0))
out = ROOT / "export/minyatur"; out.mkdir(parents=True, exist_ok=True)
ad = out / f"vaccino_minyatur_1-{int(OLCEK)}.stl"; stl_yaz(M, ad)
bb = M.bounding_box()
rap = dict(olcek=f"1:{int(OLCEK)}", boyut_mm=[round(bb[3] - bb[0], 1), round(bb[4] - bb[1], 1), round(bb[5] - bb[2], 1)],
           hacim_cm3=round(M.volume() / 1000, 1), PLA_g=round(M.volume() / 1000 * 1.24, 1), ucgen=M.num_tri(), genus=M.genus(),
           govde_sayisi=len(M.decompose()), en_ince_cubuk_mm=MIN_D_BASKI)
print(json.dumps(rap, ensure_ascii=False)); (out / f"bilgi_1-{int(OLCEK)}.json").write_text(json.dumps(rap, ensure_ascii=False, indent=1))
