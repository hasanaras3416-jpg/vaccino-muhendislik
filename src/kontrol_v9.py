"""Vaccino v9 kural ve kütle kontrolleri (DEVIR/12 §3–4). Modeli çağırır, geometriden ölçer → out/kural_kontrol_v9.json, out/kabuk_kutle_v9.json.
Bölüm I (2027) maddeleri: 45 (boyut, yerden yükseklik), 46b (örtme), 46d (kapı şablonu), 50g (lamba dış kenarı), 28a (görüş), 46j (çeki kancası).
Çalıştır: cad run src/kontrol_v9.py"""
import sys, json, math
from pathlib import Path
import numpy as np
import build123d as bd
sys.path.insert(0, str(Path(__file__).parent))
import arac_v9 as A9
GK = A9.GK
ROOT = Path(__file__).parent.parent
ZEMIN = -164.0

def parcalar():
    S = A9.vaccino_v9().shape
    out = []
    def gez(s):
        ch = list(getattr(s, "children", []) or [])
        if ch and not s.label.startswith(("kabuk_", "cam_", "bagaj_paneli")):
            for c in ch: gez(c)
        else: out.append(s)
    for c in S.children: gez(c)
    return out

P = parcalar()
def L(p): return p.label or ""
KABUK_ON = ("kabuk_", "cam_", "bagaj_paneli", "arka_", "izgara", "far_", "hava_girisi", "burun", "plaka", "isik_bandi", "sinyal_", "maske", "difuzor", "acil_durdurma", "ic_camurluk")
kabuk = [p for p in P if L(p).startswith(KABUK_ON)]
opak = [p for p in kabuk if not L(p).startswith(("cam_", "bagaj_paneli"))]
def bb(ps):
    b = None
    for p in ps:
        q = p.bounding_box(); b = q if b is None else b.add(q)
    return b
def isabet(ps, o, d):
    """o noktasından d yönünde ilk kesişme uzaklığı ve parça adı."""
    en = (None, None); ax = bd.Axis(o, d); o = bd.Vector(*o); d = bd.Vector(*d).normalized()
    for p in ps:
        try: hs = p.find_intersection_points(ax)
        except Exception: continue
        for h in hs:
            v = h[0] if isinstance(h, tuple) else h; t = (v - o).dot(d)
            if t > 1e-3 and (en[0] is None or t < en[0]): en = (t, L(p))
    return en

R = {}
# ---- 45: boyutlar (genişlik aynalar hariç, 45b)
B_hepsi = bb(P); B_k = bb([p for p in P if not L(p).startswith("ayna_kamerasi")]); B_kab = bb(kabuk)
R["45_boyut"] = dict(uzunluk=round(B_hepsi.size.X, 1), genislik_aynalar_haric=round(B_k.size.Z, 1), genislik_aynalar_dahil=round(B_hepsi.size.Z, 1),
                     yukseklik=round(B_hepsi.max.Y - ZEMIN, 1), kabuk_genislik=round(B_kab.size.Z, 1),
                     sinirlar="uzunluk 2200–3500, genişlik 1200–1300 (aynalar hariç), yükseklik 1000–1300",
                     gecti=bool(2200 <= B_hepsi.size.X <= 3500 and 1200 <= B_k.size.Z <= 1300 and 1000 <= B_hepsi.max.Y - ZEMIN <= 1300))
teker = [p for p in P if L(p).startswith(("lastik_", "jant", "teker_"))]
ust_yapi = [p for p in P if p not in teker and not L(p).startswith(("lastik", "jant"))]
miny = min(p.bounding_box().min.Y for p in ust_yapi)
enalt = min(ust_yapi, key=lambda p: p.bounding_box().min.Y)
R["45_yerden_yukseklik"] = dict(en_alcak_parca=L(enalt), yukseklik_mm=round(miny - ZEMIN, 1), sinir="≥100 (statik)", gecti=bool(miny - ZEMIN >= 100),
                                not_="Statik konumda; yaylanma (−25 mm) ile ayrıca değerlendirilmeli")
# ---- 46b: üstten tekerler + süspansiyon örtülü, önden/arkadan dingil ortasına kadar
ortu = {}
lastikler = [p for p in P if L(p).startswith("lastik_")]
for t in lastikler:
    b = t.bounding_box(); acik = []
    for x in np.linspace(b.min.X + 10, b.max.X - 10, 7):
        for z in np.linspace(b.min.Z + 5, b.max.Z - 5, 4):
            d, ad = isabet(opak + [q for q in kabuk if q not in opak], (x, 2500, z), (0, -1, 0))
            if ad is None or 2500 - d < b.min.Y: acik.append((round(x), round(z)))
    on_acik = []
    yon = -1 if b.center().X < 1500 else 1
    for y in np.linspace(115, b.max.Y - 5, 5):
        for z in np.linspace(b.min.Z + 5, b.max.Z - 5, 4):
            x0 = -2000 if yon < 0 else 5000
            d, ad = isabet(kabuk, (x0, y, z), (-yon, 0, 0))
            hit_x = x0 - yon * d if d is not None else None
            if hit_x is None or (yon < 0 and hit_x > b.min.X) or (yon > 0 and hit_x < b.max.X): on_acik.append((round(y), round(z)))
    ortu[L(t)] = dict(ustten_acik_nokta=len(acik), ornek=acik[:4], onden_arkadan_acik_nokta=len(on_acik), ornek2=on_acik[:4])
R["46b_ortme"] = dict(lastikler=ortu, gecti=all(v["ustten_acik_nokta"] == 0 and v["onden_arkadan_acik_nokta"] == 0 for v in ortu.values()),
                      not_="Süspansiyon kolları üstten lastikle aynı ışın taramasına alınmadı; lastik örtüsü ölçüldü")
# ---- 46d: kapı açıklığı 500×800 (R50) şablonu, KAPI çokgeni (derz dahil) içinde
def pip(pt, poly):
    x, y = pt; c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def sablon(cx, cy, w, h, r=50):
    pts = []
    for qx, qy, a0 in ((cx + w / 2 - r, cy + h / 2 - r, 0), (cx - w / 2 + r, cy + h / 2 - r, 90), (cx - w / 2 + r, cy - h / 2 + r, 180), (cx + w / 2 - r, cy - h / 2 + r, 270)):
        for a in np.linspace(a0, a0 + 90, 6): pts.append((qx + r * math.cos(math.radians(a)), qy + r * math.sin(math.radians(a))))
    return pts
kapi = [(x + (1.25 if x < 1600 else -1.25), y) for x, y in GK.KAPI]
sonuc = None
for w, h in ((800, 500), (500, 800)):
    for cx in np.arange(1300, 2000, 10):
        for cy in np.arange(350, 800, 10):
            if all(pip(p, kapi) for p in sablon(cx, cy, w, h)): sonuc = dict(yon="yatay" if w > h else "dikey", merkez=(float(cx), float(cy))); break
        if sonuc: break
    if sonuc: break
R["46d_kapi_sablonu"] = dict(sonuc=sonuc, gecti=sonuc is not None, not_="Yan görünüşte kabuk kapı çizgisi; şase borularının açıklığa girmesi ayrıca kontrol edilmeli (v3.2'de D6→D16 ile açıldı)")
# ---- 50g: far, fren ve konum lambalarının dış kenarı araç dış kenarından ≤300 mm
yari = B_kab.size.Z / 2
lamba = {}
for on_ek in ("far_sol", "far_sag", "isik_bandi", "sinyal_on_sol", "sinyal_on_sag", "sinyal_pence_sol", "sinyal_pence_sag"):
    ps = [p for p in P if L(p).startswith(on_ek)]
    if ps:
        b = bb(ps); dis = max(abs(b.min.Z), abs(b.max.Z)); lamba[on_ek] = round(yari - dis, 1)
R["50g_lamba_dis_kenar"] = dict(arac_yari_genislik=round(yari, 1), kenara_uzaklik_mm=lamba, gecti=all(v <= 300 for v in lamba.values()))
# ---- 46j: çeki kancası gövde altında
k = [p for p in P if L(p).startswith("cekme_kancasi")]
if k:
    b = bb(k); d, ad = isabet(kabuk, (b.center().X, 3000, b.center().Z), (0, -1, 0))
    R["46j_ceki_kancasi"] = dict(kutu_min=[round(v) for v in (b.min.X, b.min.Y, b.min.Z)], kutu_max=[round(v) for v in (b.max.X, b.max.Y, b.max.Z)],
                                 ustunde_kabuk=ad, gecti=bool(ad is not None and b.min.X >= B_kab.min.X - 1),
                                 not_="Kanca önde kabuğun ön ucunun gerisinde ve üstünde kabuk varsa 'gövde altında' sayıldı")
# ---- 28a: göz noktasından ±90° doğrudan görüş (opak parçalar; cam şeffaf)
sur = [p for p in P if L(p).startswith("surucu")]
if sur:
    kafa = max(sur, key=lambda p: p.bounding_box().max.Y).bounding_box()
    goz = (kafa.center().X - 60.0, kafa.max.Y - 115.0, 0.0)
    kapali = []
    for a in range(-90, 91, 2):
        d = (-math.cos(math.radians(a)), 0.0, math.sin(math.radians(a)))
        t, ad = isabet(opak, goz, d)
        if ad is not None and t < 1500: kapali.append((a, ad, round(t)))
    R["28a_gorus"] = dict(goz=[round(v) for v in goz], kapali_acilar=kapali, toplam_kapali_derece=2 * len(kapali),
                          not_="Tek göz noktası, göz hizasında yatay tarama (2° adım). Madde 28a baş hareketine izin verir; A direği gölgesi beklenen. Göz noktası [VARSAYIM]: kafa kutusu tepesinden 115 mm aşağı, merkezden 60 mm önde")
(ROOT / "out/kural_kontrol_v9.json").write_text(json.dumps(R, ensure_ascii=False, indent=1))
# ---- kabuk kütlesi: [Ölçüm] hacim/alan; laminat seçenekleri [VARSAYIM]
YOG = dict(karbon=1.55e-6, pc=1.20e-6)          # kg/mm³
satir = []; top = dict(mono3=0.0, sandvic=0.0)
for p in kabuk:
    ad = L(p); v = p.volume
    if ad.startswith(("kabuk_", "ic_camurluk", "arka_valans")):
        kal = 2.5 if ad.startswith("ic_camurluk") else GK.KAL; alan = v / kal
        m3 = v * YOG["karbon"]
        ms = alan * 1e-6 * (2.5 if ad.startswith(("kabuk_on_clamshell", "kabuk_kabin_ust", "kabuk_arka_clamshell", "kabuk_kapi", "kabuk_arka_panel")) else 4.65)
        satir.append(dict(parca=ad, alan_m2=round(alan * 1e-6, 3), mono3mm_kg=round(m3, 2), sandvic_kg=round(ms, 2))); top["mono3"] += m3; top["sandvic"] += ms
    elif ad.startswith(("cam_", "bagaj_paneli")):
        kal = 5.0 if ad in ("cam_on", "bagaj_paneli_cam_arka", "cam_arka") else 4.0; alan = v / kal
        m = v * YOG["pc"]; m3 = alan * 3.0 * YOG["pc"]
        satir.append(dict(parca=ad, alan_m2=round(alan * 1e-6, 3), mono3mm_kg=round(m, 2), sandvic_kg=round(m3, 2))); top["mono3"] += m; top["sandvic"] += m3
    else:
        m = v * YOG["karbon"]; satir.append(dict(parca=ad, hacim_cm3=round(v / 1000, 1), mono3mm_kg=round(m, 2), sandvic_kg=round(m, 2))); top["mono3"] += m; top["sandvic"] += m
K = dict(not_="[Ölçüm] hacim CAD'den. mono3mm: model olduğu gibi (3 mm karbon 1,55 g/cm³, camlar PC 4–5 mm). sandvic [VARSAYIM]: büyük paneller 2,5 kg/m² (2×0,6 mm karbon + 4 mm köpük + reçine), "
         "diğer kabuk 4,65 kg/m² (3 mm monolitik), camlar 3 mm PC. Trim/lamba parçaları dolu karbon yoğunluğuyla (üst sınır).",
         toplam_mono3mm_kg=round(top["mono3"], 1), toplam_sandvic_kg=round(top["sandvic"], 1), hedef_kg=18.0, parcalar=sorted(satir, key=lambda r: -r["mono3mm_kg"]))
(ROOT / "out/kabuk_kutle_v9.json").write_text(json.dumps(K, ensure_ascii=False, indent=1))
print(json.dumps({k: v.get("gecti") for k, v in R.items()}, ensure_ascii=False))
print("kabuk kütlesi mono3/sandvic:", K["toplam_mono3mm_kg"], K["toplam_sandvic_kg"])
