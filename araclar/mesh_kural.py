"""Vaccino şartname ve üretim kontrolleri (mesh tabanlı, hızlı; GLB'den). Bölüm I 2027 maddeleri.
Kullanım: python3 araclar/mesh_kural.py arac.glb out/mesh_kural_v10.json
Araç koordinatı: X geri, Y yukarı (zemin −164), Z sola; mm. Mesh yaklaşık (yüzey sapması <1 mm); sonuçlar [Ölçüm, mesh]."""
import sys, json, math
import numpy as np, trimesh
from scipy.spatial import cKDTree

GLB, CIKTI = sys.argv[1], sys.argv[2]
ZEMIN = -164.0
sc = trimesh.load(GLB)
P = {}
for node in sc.graph.nodes_geometry:
    T, g = sc.graph[node]
    m = sc.geometry[g].copy(); m.apply_transform(T)
    ad = node.split("#")[0]
    P[ad] = trimesh.util.concatenate([P[ad], m]) if ad in P else m
# GLB (m, Z-yukarı dönüşümlü) → araç koordinatı (mm): X=x, Y=−z, Z=±y (sol ayna Z>0 olacak şekilde)
isaret = 1.0 if P["ayna_kamerasi_sol"].bounds.mean(0)[1] > 0 else -1.0
for a, m in P.items():
    v = m.vertices * 1000.0
    m.vertices = np.c_[v[:, 0], -v[:, 2], isaret * v[:, 1]]
    m.merge_vertices()
def bas(*on): return [a for a in P if a.startswith(on)]
def birles(adlar): return trimesh.util.concatenate([P[a] for a in adlar]) if adlar else None
def kutu(adlar):
    b = np.array([P[a].bounds for a in adlar]); return np.r_[b[:, 0].min(0)], np.r_[b[:, 1].max(0)]
KABUK = bas("kabuk_", "cam_", "bagaj_paneli", "bagaj_mandali", "ic_camurluk", "teker_arkasi", "teker_onu", "arka_", "izgara", "far_", "hava_girisi", "burun", "plaka",
            "isik_bandi", "sinyal_", "maske", "difuzor", "acil_durdurma")
OPAK = [a for a in KABUK if not a.startswith(("cam_", "bagaj_paneli"))]
TEKER = bas("lastik", "jant")
R = {}
def ray_ilk(adlar, o, d):
    M = birles(adlar); loc, idx, tri = M.ray.intersects_location([o], [d], multiple_hits=True)
    if not len(loc): return None
    t = (loc - o) @ np.asarray(d); t = t[t > 1e-3]
    return float(t.min()) if len(t) else None
# ---- 45 boyutlar
hepsi = list(P); lo, hi = kutu(hepsi); lo2, hi2 = kutu([a for a in hepsi if not a.startswith("ayna_kamerasi")])
R["45abc_boyut"] = dict(uzunluk=round(hi[0] - lo[0], 1), genislik_aynalar_haric=round(hi2[2] - lo2[2], 1), yukseklik=round(hi[1] - ZEMIN, 1),
                        gecti=bool(2200 <= hi[0] - lo[0] <= 3500 and 1200 <= hi2[2] - lo2[2] <= 1300 and 1000 <= hi[1] - ZEMIN <= 1300))
lo_t, hi_t = kutu(TEKER)
R["45d_iz_45e_dingil"] = dict(on_iz=round(np.mean(P["lastik_on"].bounds[:, 2]) - np.mean(P["lastik_on_sag"].bounds[:, 2]), 1),
                              dingil=round(np.mean(P["lastik_arka"].bounds[:, 0]) - np.mean(P["lastik_on"].bounds[:, 0]), 1))
R["45d_iz_45e_dingil"]["gecti"] = bool(R["45d_iz_45e_dingil"]["on_iz"] >= 1000 and R["45d_iz_45e_dingil"]["dingil"] >= 1200)
govde = [a for a in hepsi if a not in TEKER and not a.startswith(("porya", "rulman", "gobek", "fren_disk", "disk", "kaliper", "surucu"))]
en = min(govde, key=lambda a: P[a].bounds[0, 1])
R["45g_yerden_yukseklik"] = dict(en_alcak=en, mm=round(P[en].bounds[0, 1] - ZEMIN, 1), gecti=bool(P[en].bounds[0, 1] - ZEMIN >= 100),
                                 not_="Statik tasarım konumu (sürücülü). Tekerlekler ve tekerlek göbeği grubu hariç.")
# ---- 45f sürücü bölmesi yüksekliği ≥880, omuz hizası genişlik ≥700
kask = bas("surucu_HelmetShell")
klo, khi = kutu(kask); kx = (klo[0] + khi[0]) / 2
taban = birles(bas("taban_saci"));
y_taban = None
if taban is not None:
    l, _, _ = taban.ray.intersects_location([[kx - 250, 2000, 0]], [[0, -1, 0]])
    y_taban = float(l[:, 1].max()) if len(l) else None
t_tavan = ray_ilk(KABUK, np.array([kx - 250, 200.0, 0]), [0, 1, 0])
y_omuz = khi[1] - 330.0
sol = ray_ilk(KABUK, np.array([kx - 150, y_omuz, 0]), [0, 0, 1]); sag = ray_ilk(KABUK, np.array([kx - 150, y_omuz, 0]), [0, 0, -1])
R["45f_surucu_bolmesi"] = dict(taban_y=y_taban, tavan_ic_y=round(200 + t_tavan, 1) if t_tavan else None,
                               yukseklik=round(200 + t_tavan - y_taban, 1) if (t_tavan and y_taban is not None) else None,
                               omuz_y=round(y_omuz, 1), omuz_genislik=round(sol + sag, 1) if (sol and sag) else None,
                               not_="Ölçüm kesiti: kask merkezinin 250 mm önü (yükseklik) / 150 mm önü (genişlik); omuz = kask tepesi −330 mm [VARSAYIM]")
R["45f_surucu_bolmesi"]["gecti"] = bool((R["45f_surucu_bolmesi"]["yukseklik"] or 0) >= 880 and (R["45f_surucu_bolmesi"]["omuz_genislik"] or 0) >= 700)
# ---- 26b kask ile her boru/panel arası ≥50 mm
km = birles(kask); kp = trimesh.sample.sample_surface_even(km, 6000)[0]; kt = cKDTree(kp)
aday = [a for a in hepsi if not a.startswith(("surucu", "koltuk", "kemer"))]
en_k = []
for a in aday:
    lo_a, hi_a = P[a].bounds
    if np.any(lo_a > khi + 150) or np.any(hi_a < klo - 150): continue
    pts = trimesh.sample.sample_surface_even(P[a], int(np.clip(P[a].area / 6, 300, 20000)))[0]
    d, _ = kt.query(pts, k=1); en_k.append((float(d.min()), a))
en_k.sort()
R["26b_kask_boslugu"] = dict(en_yakin=[dict(parca=a, mm=round(d, 1)) for d, a in en_k[:6]], gecti=bool(en_k and en_k[0][0] >= 50))
# ---- 46b örtme (üstten teker+süspansiyon; önden/arkadan dingil ortasına kadar)
ust_kapsam = TEKER + bas("ust_salincak", "alt_salincak", "rot_", "coilover", "amortisor")
acik_ust = []
for a in ust_kapsam:
    l, h = P[a].bounds
    for x in np.linspace(l[0] + 5, h[0] - 5, 8):
        for z in np.linspace(l[2] + 3, h[2] - 3, 5):
            t = ray_ilk(KABUK, np.array([x, 3000.0, z]), [0, -1, 0])
            if t is None: acik_ust.append((a, round(x), round(z)))
acik_on = []
for a in bas("lastik_"):
    l, h = P[a].bounds; yon = -1 if a.startswith("lastik_on") else 1
    for y in np.linspace(115, h[1] - 3, 9):
        for z in np.linspace(l[2] + 2, h[2] - 2, 7):
            o = np.array([-3000.0 if yon < 0 else 6000.0, y, z]); t = ray_ilk(KABUK + [a], o, [-yon, 0, 0])
            tl = ray_ilk([a], o, [-yon, 0, 0])
            if tl is not None and (t is None or t >= tl - 0.5): acik_on.append((a, round(y), round(z)))
R["46b_ortme"] = dict(ustten_acik=acik_ust[:10], ustten_acik_sayisi=len(acik_ust), onden_arkadan_acik=acik_on[:12], onden_arkadan_acik_sayisi=len(acik_on),
                      gecti=bool(not acik_ust and not acik_on))
# ---- 46d kapı şablonu 500×800 R50: kabuk açıklığı + şase boruları (yan izdüşüm, |Z|>400)
KAPI = [(1166.25, 101.25), (1166.25, 545), (1235, 658.75), (1888.75, 923.75), (1903.75, 610.75), (2078.75, 598.75), (2093.75, 101.25)]
def pip(pt, poly):
    x, y = pt; c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def sablon(cx, cy, w, h, r=50):
    pts = []
    for qx, qy, a0 in ((cx + w/2 - r, cy + h/2 - r, 0), (cx - w/2 + r, cy + h/2 - r, 90), (cx - w/2 + r, cy - h/2 + r, 180), (cx + w/2 - r, cy - h/2 + r, 270)):
        for a in np.linspace(a0, a0 + 90, 10): pts.append((qx + r * math.cos(math.radians(a)), qy + r * math.sin(math.radians(a))))
    return pts
sv = np.vstack([trimesh.sample.sample_surface(P[a], int(P[a].area / 20) + 50, seed=1)[0] for a in bas("sase")]); sv = sv[(sv[:, 2] > 400) & (sv[:, 0] > 1050) & (sv[:, 0] < 2250)][:, :2]
st = cKDTree(sv)
def sablon_ici(cx, cy, w, h, x):
    dx, dy = abs(x[:, 0] - cx), abs(x[:, 1] - cy); kx_, ky_ = dx - (w / 2 - 50), dy - (h / 2 - 50)      # Madde 46d: köşeler R50
    return (dx < w / 2) & (dy < h / 2) & ~((kx_ > 0) & (ky_ > 0) & (np.hypot(kx_, ky_) > 50))
en_iyi = None
for w, h in ((800, 500), (500, 800)):
    for cx in np.arange(1250, 2050, 5):
        for cy in np.arange(300, 700, 5):
            sp = sablon(cx, cy, w, h)
            if not all(pip(p, KAPI) for p in sp): continue
            ic = sablon_ici(cx, cy, w, h, sv).sum()
            if ic == 0:
                pay = float(st.query(np.array(sp))[0].min())
                if en_iyi is None or pay > en_iyi["sase_payi_mm"]: en_iyi = dict(yon="yatay" if w > h else "dikey", merkez=[float(cx), float(cy)], sase_payi_mm=round(pay, 1))
R["46d_kapi_sablonu"] = dict(sonuc=en_iyi, gecti=en_iyi is not None, not_="Şablon hem kabuk kapı çizgisinin (derz dahil) içinde hem de yan şase borularının (|Z|>400) yan izdüşümüyle kesişmeden; pay = şablon kenarı ile en yakın boru yüzeyi")
# ---- 46h bagaj 500 (uzunluk x) × 400 (yükseklik y) × 200 (genişlik z): v11 A1 yeri x2265–2765, y320–720, z±100
# (src/bagaj_46h.py BAG); boş mu, yukarı çıkış yolu. Sökülebilir boru (sase_46h_sokulebilir_boru) ve M8 cıvataları sökülü sayılır.
bag = trimesh.creation.box(extents=[500, 400, 200]); bag.apply_translation([2515, 520, 0])
yol = trimesh.creation.box(extents=[500, 400, 200]); yol.apply_translation([2515, 520 + 500, 0])
def kesisen(m, haric=()):
    out = []
    for a in hepsi:
        if a.startswith(haric): continue
        l, h = P[a].bounds; ml, mh = m.bounds
        if np.any(l > mh) or np.any(h < ml): continue
        try:
            if P[a].is_watertight:
                v = m.intersection(P[a], engine="manifold").volume
                if v > 50: out.append((a, round(v / 1000, 1)))
            elif np.any(m.contains(P[a].vertices)): out.append((a, "kapalı değil, köşe içeride"))
        except Exception as e: out.append((a, "ölçülemedi"))
    return out
SOKULU = ("sase_46h_sokulebilir_boru", "civata_M8_46h", "sase/ust_46h_sokulur_boru")
R["46h_bagaj"] = dict(hacimde_parca=kesisen(bag, SOKULU), yukari_cikis_yolunda=kesisen(yol, ("bagaj_", "cam_arka") + SOKULU),
                      taban_ve_yan_duvar=bool(bas("bagaj_kabi_46h")),
                      not_="Yol = bagaj kutusunun 500 mm yukarısı; bagaj paneli (arka cam), mandalları ve sökülebilir boru (A1) sökülmüş sayılır")
R["46h_bagaj"]["gecti"] = bool(not R["46h_bagaj"]["hacimde_parca"] and not R["46h_bagaj"]["yukari_cikis_yolunda"] and R["46h_bagaj"]["taban_ve_yan_duvar"])
# ---- 46j çeki kancası gövde altında
k = bas("cekme_kancasi")
if k:
    kl, kh = kutu(k); c = (kl + kh) / 2
    R["46j_ceki_kancasi"] = dict(ust_kabuk=ray_ilk(KABUK, np.array([c[0], 3000.0, c[2]]), [0, -1, 0]) is not None, kabuk_on_ucu_x=round(kutu(KABUK)[0][0], 1),
                                 kanca_on_x=round(kl[0], 1), gecti=bool(kl[0] >= kutu(KABUK)[0][0] - 1))
# ---- 50g lamba dış kenarları
yari = kutu(KABUK)[1][2]
R["50g_lambalar"] = {g: round(yari - max(abs(kutu(bas(g))[0][2]), abs(kutu(bas(g))[1][2])), 1) for g in ("far_sol", "far_sag", "isik_bandi", "sinyal_on_sol", "sinyal_pence_sol") if bas(g)}
R["50g_lambalar"]["gecti"] = all(v <= 300 for v in R["50g_lambalar"].values())
# ---- 28a görüş: göz noktasından ±90° yatay
goz = np.array([kx - 60.0, khi[1] - 115.0, 0.0])
kap = []
for a in range(-90, 91, 1):
    d = np.array([-math.cos(math.radians(a)), 0.0, math.sin(math.radians(a))])
    t = ray_ilk(OPAK, goz, d)
    if t is not None and t < 1500: kap.append(a)
R["28a_gorus"] = dict(goz=[round(v) for v in goz], kapali_derece=kap, toplam=len(kap), not_="1° adım, tek göz noktası, göz hizası [VARSAYIM: kask tepesi −115, merkez −60]. Madde 28a baş hareketine izin verir.")
# ---- 48b teker açıklığı: ön teker ±25° direksiyon × ±25 mm yaylanma; arka ±25 mm yaylanma
def kose(sol, on):
    ek = "" if sol else "_sag"; ad = "on" if on else "arka"
    grup = [a for a in hepsi if a in (f"lastik_{ad}{ek}", f"jant_{ad}{ek}")]
    return grup
KP_ALT, KP_UST = np.array([470.0, 15.0, 512.0]), np.array([487.8, 270.0, 480.0])
def don(v, eks0, eks1, aci):
    k = (eks1 - eks0) / np.linalg.norm(eks1 - eks0); v0 = v - eks0; a = math.radians(aci)
    return eks0 + v0 * math.cos(a) + np.cross(k, v0) * math.sin(a) + np.outer(v0 @ k, k) * (1 - math.cos(a))
SABIT = [a for a in hepsi if a.startswith(("kabuk_", "ic_camurluk", "teker_arkasi", "teker_onu", "sase", "taban_saci", "kremayer", "aku", "motor", "bolme"))]
tk = {a: cKDTree(trimesh.sample.sample_surface_even(P[a], int(np.clip(P[a].area / 6, 300, 30000)))[0]) for a in SABIT}
def aciklik(pts, haric_sz):
    en = (1e9, None)
    lo_p, hi_p = pts.min(0) - 60, pts.max(0) + 60
    for a, t in tk.items():
        l, h = P[a].bounds
        if np.any(l > hi_p) or np.any(h < lo_p): continue
        d, _ = t.query(pts, k=1, distance_upper_bound=60)
        if np.isfinite(d).any() and d.min() < en[0]: en = (float(d.min()), a)
    return en
sonuc48 = []
for sol in (True, False):
    sz = 1 if sol else -1
    for on in (True, False):
        g = kose(sol, on); pts0 = np.vstack([trimesh.sample.sample_surface_even(P[a], 8000)[0] for a in g])
        acilar = (-25, -12, 0, 12, 25) if on else (0,)
        for aci in acilar:
            for dy in (-25, 0, 25):
                p = pts0.copy()
                if on and aci:
                    e0, e1 = KP_ALT * [1, 1, sz], KP_UST * [1, 1, sz]
                    p = don(p, e0, e1, aci)
                p[:, 1] += dy
                d, a = aciklik(p, sz)
                sonuc48.append(dict(kose=("on" if on else "arka") + ("_sol" if sol else "_sag"), direksiyon=aci, yaylanma=dy, en_kucuk_mm=round(d, 1), parca=a))
en48 = min(sonuc48, key=lambda r: r["en_kucuk_mm"])
R["48b_teker_acikligi"] = dict(en_kotu=en48, durumlar=sonuc48, gecti=bool(en48["en_kucuk_mm"] >= 10),
                               not_="Lastik+jant; ön: kingpin ekseni (LBJ→UBJ, v5) etrafında döndürme + düşey öteleme (kamber değişimi ihmal). Kabul ≥10 mm [mühendislik ölçütü]")
json.dump(R, open(CIKTI, "w"), ensure_ascii=False, indent=1)
for k, v in R.items(): print(k, v.get("gecti") if isinstance(v, dict) else v)
