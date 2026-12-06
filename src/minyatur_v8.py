"""Vaccino v8 masa üstü minyatür seti, 1:10 (boy ≈ 323 mm). Ayrı basılan parçalar:
  01_sase_alt_takim.stl  v4 şase kafesi + taban plakası + v5 çift salıncaklar, dikmeler, rotlar, coilover, fren diskleri,
                         porya pimleri, motor-diferansiyel + akslar, akü kutusu, koltuk, direksiyon, sürücü,
                         kabuğun oturduğu destek pabuçları
  02_teker_x4.stl        4 teker (lastik + 5 kollu jant, göbekte pim deliği; iç taraf açık: dikme jantın içine girer)
  03_kabuk_kapali.stl    v8 kabuk, içi boş (1,6 mm duvar), alt ve davlumbazlar açık, ayrı arka tampon, sensör tacı + LiDAR
  04_kabuk_yan_camsiz.stl  aynı kabuk, yan camlar açık (içerisi görünür)
Koordinat: model X geri, Y yukarı, Z sola (mm) → STL: Z yukarı, tabla z = 0 (yer).
Çalıştır: önce src/minyatur_v8_kabuk.py (cad python), sonra python3 src/minyatur_v8.py"""
import json, struct, sys
from pathlib import Path
import numpy as np
import manifold3d as mf

ROOT = Path(__file__).parent.parent
OUT = ROOT / "export/minyatur_v8"
OLCEK = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
HAM = OUT
ODIR = OUT / f"olcek_1-{int(OLCEK)}"; ODIR.mkdir(parents=True, exist_ok=True)
TABLA = 250.0                 # mm: bundan uzun parçalar ikiye bölünür (yapıştırma)
R_MIN = 1.0 * OLCEK            # baskıda en ince çubuk Ø2,0 mm
SEG = 24
YER = -164.0
R_TEKER, W_TEKER, R_JANT = 279.0, 95.0, 205.0
PIM_R, PIM_BOSLUK = 2.0 * OLCEK, 0.2 * OLCEK  # pim Ø4,0 mm, delik Ø4,4 mm (baskıda)

G = json.loads((ROOT / "out/v4_graph.json").read_text()); N = np.array(G["nodes"], float)
HP = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text())
HIP = np.array([1508.0, 130.0]); OMUZ = np.array([1858.0, 510.0]); KASK = np.array([1888.0, 702.0])
DIZ = np.array([1168.0, 240.0]); BILEK = np.array([728.0, 110.0]); SIMIT = np.array([1268.0, 530.0]); KOLON_ALT = np.array([420.0, 124.0])

def cubuk(a, b, r, seg=SEG):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d)); r = max(r, R_MIN)
    u = d / L; th = np.degrees(np.arccos(np.clip(u[2], -1, 1))); ph = np.degrees(np.arctan2(u[1], u[0]))
    return mf.Manifold.cylinder(L, r, r, seg).rotate([0, th, 0]).rotate([0, 0, ph]).translate(a.tolist())
def kure(p, r): return mf.Manifold.sphere(max(r, R_MIN), SEG).translate(list(map(float, p)))
def kutu(p0, p1):
    p0, p1 = np.minimum(p0, p1), np.maximum(p0, p1)
    return mf.Manifold.cube((p1 - p0).tolist()).translate(p0.tolist())
def zdisk(c, r, z0, z1, seg=64): return mf.Manifold.cylinder(z1 - z0, r, r, seg).translate([c[0], c[1], z0])

def stl_oku(yol):
    b = Path(yol).read_bytes(); n = struct.unpack("<I", b[80:84])[0]
    a = np.frombuffer(b[84:84 + n * 50], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("x", "<u2")]))
    V = a["v"].reshape(-1, 3).astype(np.float64)
    Vu, inv = np.unique(np.round(V, 4), axis=0, return_inverse=True)
    return mf.Manifold(mf.Mesh(vert_properties=Vu.astype(np.float32), tri_verts=inv.reshape(-1, 3).astype(np.uint32)))
def stl_yaz(m, yol):
    me = m.to_mesh(); V = np.asarray(me.vert_properties)[:, :3]; F = np.asarray(me.tri_verts)
    T = V[F]; nn = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); l = np.linalg.norm(nn, axis=1, keepdims=True); nn = nn / np.where(l == 0, 1, l)
    rec = np.zeros(len(F), dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("x", "<u2")])); rec["n"] = nn; rec["v"] = T.reshape(-1, 9)
    with open(yol, "wb") as f: f.write(b"Vaccino v8 minyatur 1:10".ljust(80, b" ")); f.write(struct.pack("<I", len(F))); f.write(rec.tobytes())
def baski(m, tabla_y=YER):
    """model (X geri, Y yukarı, Z sola) → baskı (X, −Z, Y); yer düzlemi z = 0; 1:10."""
    m = m.rotate([90, 0, 0]).translate([0, 0, -tabla_y]).scale([1 / OLCEK] * 3)
    return m

ayna = lambda p, s: np.array([p[0], p[1], p[2] * s])
def en_yakin(p, k=1):
    d = np.linalg.norm(N - np.asarray(p), axis=1); i = np.argsort(d)[:k]
    return N[i[0]] if k == 1 else N[i]
P = []
# 1) şase v4 (Ø30 boru → 1:10'da Ø3 mm) + düğüm küreleri + taban plakası (1 mm sac → 1,5 mm plaka)
for a, b in G["members"]: P.append(cubuk(N[a], N[b], 15.0))
for i in set(i for m in G["members"] for i in m): P.append(kure(N[i], 18.0))
taban = N[np.abs(N[:, 1]) < 5]
P.append(mf.Manifold.hull_points([[x, y, z] for x, _, z in taban for y in (-15.0, 0.0)]))
# 2) süspansiyon v5 + dikme + rot + coilover + fren diski + porya pimi
pimler = []
for eks in ("on", "arka"):
    h = HP[eks]["hardpoint"]
    for s in (1, -1):
        g = {k: ayna(v, s) for k, v in h.items()}
        for a, b in (("LF", "LBJ"), ("LR", "LBJ"), ("UF", "UBJ"), ("UR", "UBJ")): P.append(cubuk(g[a], g[b], 12))
        for k in ("LF", "LR", "UF", "UR"): P += [kure(g[k], 20), cubuk(g[k], g[k] - [0, 0, 30 * s], 18)]   # pivot burcu → şase
        P += [kure(g["LBJ"], 22), kure(g["UBJ"], 22)]
        P += [cubuk(g["TRi"], g["TRo"], 10), kure(g["TRo"], 18), kure(g["TRi"], 16)]
        P += [kure(g["SH_L"], 20), kure(g["SH_U"], 20), cubuk(g["SH_L"], g["LBJ"] + (g["LR"] - g["LBJ"]) * 0.15, 14),
              cubuk(g["SH_U"], en_yakin(g["SH_U"]), 16), cubuk(g["SH_L"], g["SH_U"], 16), cubuk(g["SH_L"] + (g["SH_U"] - g["SH_L"]) * 0.25, g["SH_L"] + (g["SH_U"] - g["SH_L"]) * 0.8, 30)]
        wc = g["WC"]; ic = np.array([wc[0], wc[1], wc[2] - 60 * s])
        P.append(mf.Manifold.hull_points([g["LBJ"].tolist(), g["UBJ"].tolist(), (ic + [22, 0, 0]).tolist(), (ic - [22, 0, 0]).tolist(),
                                          (g["LBJ"] - [0, 0, 10 * s]).tolist(), (g["UBJ"] - [0, 0, 10 * s]).tolist(), g["TRo"].tolist()]))
        z0 = wc[2] - 60 * s; z1 = wc[2] + 28 * s                     # porya mili + pim (jant göbeğine girer)
        P.append(cubuk([wc[0], wc[1], z0], [wc[0], wc[1], wc[2] - 20 * s], 32))
        P.append(cubuk([wc[0], wc[1], wc[2] - 22 * s], [wc[0], wc[1], z1], PIM_R))
        zd = wc[2] - 28 * s; P.append(zdisk(wc, 80, min(zd - 4, zd + 4), max(zd - 4, zd + 4)))   # fren diski Ø160
        pimler.append(wc)
# 3) tahrik: motor-diferansiyel birimi, akslar; akü kutusu (çelik tepsi)
P.append(kutu([2390, 45, -125], [2560, 195, 125]))
P.append(mf.Manifold.cylinder(190, 55, 55, 40).rotate([0, 90, 0]).translate([2200, 120, -65]))
for s in (1, -1): P.append(cubuk([2475, 115, 110 * s], [2475, 115, 470 * s], 14))
for kose in ([2390, 45, -125], [2390, 45, 125], [2560, 45, -125], [2560, 45, 125], [2390, 195, 0], [2560, 195, 0]):   # birim bağlantı braketleri
    P.append(cubuk(kose, en_yakin(kose), 16))
P.append(kutu([2575, 0, -158], [2795, 105, 158]))
# 4) koltuk, direksiyon, sürücü (174 cm)
k3 = lambda xy, z=0.0: np.array([xy[0], xy[1], z])
u = (OMUZ - HIP) / np.linalg.norm(OMUZ - HIP); n = np.array([u[1], -u[0]])
s0, s1 = HIP + n * 95 - u * 40, OMUZ + n * 95 + u * 60
P.append(mf.Manifold.hull_points([k3(p, z).tolist() for p in (s0, s1, s0 + n * 25, s1 + n * 25) for z in (-210, 210)]))
P.append(mf.Manifold.hull_points([[x, y, z] for x in (HIP[0] - 330, HIP[0] + 60) for y in (HIP[1] - 105, HIP[1] - 80) for z in (-210, 210)]))
P.append(kutu([HIP[0] - 300, 0, -150], [HIP[0] + 40, HIP[1] - 100, 150]))
P.append(cubuk(k3(KOLON_ALT), k3(SIMIT), 12))
uk = (SIMIT - KOLON_ALT) / np.linalg.norm(SIMIT - KOLON_ALT)
hal = [k3(SIMIT) + np.array([-uk[1] * 160 * np.cos(t), uk[0] * 160 * np.cos(t), 160 * np.sin(t)]) for t in np.linspace(0, 2 * np.pi, 25)]
for a, b in zip(hal[:-1], hal[1:]): P.append(cubuk(a, b, 13, 12))
for t in (0, np.pi): P.append(cubuk(k3(SIMIT), k3(SIMIT) + np.array([-uk[1] * 160 * np.cos(t), uk[0] * 160 * np.cos(t), 0]), 12))
P += [cubuk(k3(HIP), k3(OMUZ), 125), cubuk(k3(HIP, -100), k3(HIP, 100), 95), cubuk(k3(OMUZ, -170), k3(OMUZ, 170), 75),
      cubuk(k3(OMUZ), k3(KASK), 50), kure(k3(KASK), 140), cubuk(k3(KASK) + [-40, 0, 0], k3(KASK) + [-150, 10, 0], 95)]
for s in (1, -1):
    el = k3(SIMIT) + np.array([-uk[1] * 30, uk[0] * 30, 150 * s]); dirsek = (k3(OMUZ, 190 * s) + el) / 2 + np.array([60, -150, 25 * s])
    P += [cubuk(k3(HIP, 100 * s), k3(DIZ, 110 * s), 70), kure(k3(DIZ, 110 * s), 62), cubuk(k3(DIZ, 110 * s), k3(BILEK, 120 * s), 52),
          cubuk(k3(BILEK, 120 * s), k3(BILEK, 120 * s) + [-40, 150, 0], 45), cubuk(k3(OMUZ, 190 * s), dirsek, 48), kure(dirsek, 46),
          cubuk(dirsek, el, 40), kure(el, 45)]

# 5) kabuk (mesh boolean) + kabuğun oturacağı pabuçlar
Gd, Gi = stl_oku(OUT / "_ham_govde.stl"), stl_oku(OUT / "_ham_govde_ic.stl")
# iç gövde burun/kaput hattında dış gövdeden taşıyordu (delik): dış gövdenin eksen yönlerinde 10 mm aşındırılmış hâliyle kesiştir
_e = 10.0
for _v in np.vstack([np.eye(3), -np.eye(3)]) * _e: Gi = Gi ^ Gd.translate(list(_v))
TABAN_ACIK, YUVA_R = 470.0, 312.0
kes = kutu([-400, -500, -TABAN_ACIK], [3400, 6, TABAN_ACIK])
for x in (475.0, 2475.0):
    for s in (1, -1): kes = kes + mf.Manifold.cylinder(400, YUVA_R, YUVA_R, 96).translate([x, 115, 430 if s > 0 else -830])
T = stl_oku(OUT / "_ham_tampon.stl") - Gd - kutu([3108, 175, -270], [3200, 300, 270])
tavan_y = float(json.loads((OUT / "_tavan.json").read_text())["TAVAN_Y"]) if (OUT / "_tavan.json").exists() else 880.0
xl = 1770.0
tac = kutu([xl - 110, tavan_y - 30, -120], [xl + 110, tavan_y + 30, 120]) - Gi
lid = mf.Manifold.cylinder(130, 52, 52, 64).rotate([-90, 0, 0]).translate([xl, tavan_y + 18, 0])
K = (Gd - Gi - kes) + T + tac + lid
Kc = K - stl_oku(OUT / "_ham_cam1.stl") - stl_oku(OUT / "_ham_cam2.stl")

# pabuçlar: kabuğun iç yüzüne 0,3 mm (baskı) kala yükselen kısa sütunlar; aday düğümler: üst kafes düğümleri
me = Gi.to_mesh(); V = np.asarray(me.vert_properties)[:, :3]; F = np.asarray(me.tri_verts); TV = V[F]
def yukari_kesisim(x, z, y0):
    a, b, c = TV[:, 0], TV[:, 1], TV[:, 2]
    d = (b[:, 2] - c[:, 2]) * (a[:, 0] - c[:, 0]) + (c[:, 0] - b[:, 0]) * (a[:, 2] - c[:, 2])
    with np.errstate(divide="ignore", invalid="ignore"):
        l1 = ((b[:, 2] - c[:, 2]) * (x - c[:, 0]) + (c[:, 0] - b[:, 0]) * (z - c[:, 2])) / d
        l2 = ((c[:, 2] - a[:, 2]) * (x - c[:, 0]) + (a[:, 0] - c[:, 0]) * (z - c[:, 2])) / d
    l3 = 1 - l1 - l2; ok = (l1 >= 0) & (l2 >= 0) & (l3 >= 0) & np.isfinite(l1)
    ys = l1[ok] * a[ok, 1] + l2[ok] * b[ok, 1] + l3[ok] * c[ok, 1]; ys = ys[ys > y0]
    return float(ys.min()) if len(ys) else None
adaylar = []
for i, p in enumerate(N):
    yt = yukari_kesisim(p[0], p[2], p[1])
    if yt is not None and yt - p[1] < 90: adaylar.append((yt - p[1], i, yt))
secim = []
for bolge in ((0, 1200), (1200, 2200), (2200, 3200)):
    cand = sorted([a for a in adaylar if bolge[0] <= N[a[1]][0] < bolge[1]])
    for s in (1, -1):
        c2 = [a for a in cand if np.sign(N[a[1]][2]) == s or abs(N[a[1]][2]) < 1]
        if c2: secim.append(c2[0])
pabuc = []
for gap, i, yt in secim:
    p = N[i]; pabuc.append(cubuk(p, [p[0], yt + 1.0, p[2]], 22))
P += pabuc

S = mf.Manifold.batch_boolean(P, mf.OpType.Add)
# kabuk iç yüzünü şasenin çevresinden 0,3 mm (baskı) boşlukla oy: kalın minyatür duvarı içeri taşmasın (dış yüz değişmez)
# (v2) kabuğu delmemek için tersi: şasenin kalın minyatür duvarına giren uçları 0,3 mm boşlukla kırpılır (kabuk altında kalır)
pab_m = mf.Manifold.batch_boolean(pabuc, mf.OpType.Add)
b0 = 0.3 * OLCEK
Kg = mf.Manifold.batch_boolean([K] + [K.translate(list(v)) for v in (b0 * np.vstack([np.eye(3), -np.eye(3)]))], mf.OpType.Add)
S = S - Kg
govdeler = sorted(S.decompose(), key=lambda k: -k.volume())
print("şase parçası gövde sayısı:", len(govdeler)); [print("  ", round(k.volume() / 1e3, 1), [round(v) for v in k.bounding_box()]) for k in govdeler]
S = govdeler[0]
# tekerler
TK = []
for wc in pimler:
    s = 1 if wc[2] > 0 else -1; z_dis = wc[2] + s * W_TEKER / 2; z_ic = wc[2] - s * W_TEKER / 2
    lo, hi = min(z_dis, z_ic), max(z_dis, z_ic)
    lastik = zdisk(wc, R_TEKER, lo, hi, 96) - zdisk(wc, R_JANT, lo - 1, hi + 1, 96)
    lastik = lastik + (zdisk(wc, R_TEKER, lo + 8, hi - 8, 96) - zdisk(wc, R_JANT, lo - 1, hi + 1, 96))
    jant = zdisk(wc, R_JANT + 2, lo + 2, hi - 2, 96) - zdisk(wc, R_JANT - 18, lo, hi, 96)           # jant çemberi
    zs0, zs1 = (wc[2] + s * 18, wc[2] + s * 34); zs0, zs1 = min(zs0, zs1), max(zs0, zs1)          # kol düzlemi dış tarafta
    gobek = zdisk(wc, 60, zs0 - 6, zs1, 64)
    kollar = []
    for k in range(5):
        t = 2 * np.pi * k / 5 + np.pi / 2
        a = [wc[0] + 50 * np.cos(t), wc[1] + 50 * np.sin(t), (zs0 + zs1) / 2]; b = [wc[0] + (R_JANT - 10) * np.cos(t), wc[1] + (R_JANT - 10) * np.sin(t), (zs0 + zs1) / 2]
        kollar.append(cubuk(a, b, 16))
    tk = lastik + jant + gobek + mf.Manifold.batch_boolean(kollar, mf.OpType.Add)
    tk = tk - zdisk(wc, PIM_R + PIM_BOSLUK, lo - 5, hi + 5, 48)
    TK.append(tk)
TK = mf.Manifold.batch_boolean(TK, mf.OpType.Add)

def kaydet(m, ad, tabla_y=YER, duz=False):
    parcalar = [k for k in m.decompose() if k.volume() > 20.0 * OLCEK ** 3]      # baskıda <0,2 cm³ artıkları at
    m = mf.Manifold.batch_boolean(parcalar, mf.OpType.Add)
    if duz:                                                                               # teker: aks düşey (tablada yatık), 2×2 dizilim
        ks = sorted(m.decompose(), key=lambda k: (k.bounding_box()[0], k.bounding_box()[2]))
        ks = [k.translate([-(k.bounding_box()[0] + k.bounding_box()[3]) / 2, -(k.bounding_box()[1] + k.bounding_box()[4]) / 2, -k.bounding_box()[2]]) for k in ks]
        ks = [k.translate([(i % 2) * 2 * (R_TEKER + 40), (i // 2) * 2 * (R_TEKER + 40), 0]) for i, k in enumerate(ks)]
        b = mf.Manifold.batch_boolean(ks, mf.OpType.Add).scale([1 / OLCEK] * 3)
    else:
        b = baski(m, tabla_y)
    bb = b.bounding_box(); b = b.translate([-bb[0], -bb[1], -bb[2]])
    stl_yaz(b, ODIR / ad); bb = b.bounding_box()
    ek = []
    if bb[3] - bb[0] > TABLA and not duz:                       # tablaya sığmıyor → X ortasından ikiye böl
        xm = (bb[0] + bb[3]) / 2; a, c = b.split_by_plane([1, 0, 0], xm)
        for parca, kisa in ((c, "on"), (a, "arka")):
            pb = parca.bounding_box(); parca = parca.translate([-pb[0], -pb[1], -pb[2]])
            stl_yaz(parca, ODIR / ad.replace(".stl", f"_{kisa}_yarisi.stl")); ek.append(ad.replace(".stl", f"_{kisa}_yarisi.stl"))
    return dict(bolunmus=ek,dosya=ad, boyut_mm=[round(bb[3] - bb[0], 1), round(bb[4] - bb[1], 1), round(bb[5] - bb[2], 1)],
                hacim_cm3=round(b.volume() / 1e3, 1), PLA_g=round(b.volume() / 1e3 * 1.24, 1), govde=len(b.decompose()), ucgen=b.num_tri())
rap = [kaydet(S, "01_sase_alt_takim.stl"), kaydet(TK, "02_teker_x4.stl", duz=True),
       kaydet(K, "03_kabuk_kapali.stl"), kaydet(Kc, "04_kabuk_yan_camsiz.stl")]
# tam montaj önizleme (tek dosya, baskı için değil)
kaydet(S + TK + K, "00_montaj_onizleme.stl")
rap.append(dict(pabuc_sayisi=len(secim), olcek=f"1:{int(OLCEK)}"))
print(json.dumps(rap, ensure_ascii=False, indent=1)); (ODIR / "bilgi.json").write_text(json.dumps(rap, ensure_ascii=False, indent=1))
# render için montaj konumunda ayrı meshler (baskı dosyası değil)
for _ad, _m in (("sase", S), ("teker", TK), ("kabuk", Kc)): stl_yaz(baski(_m), ODIR / f"_onizleme_{_ad}.stl")
