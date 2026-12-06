"""Şase B planı — "yumuşak hatlar" (idare önerisi, 3 Ara 2026). Mühendislik değişmez: bütün düğümler (süspansiyon hardpointleri,
taban, koltuk rayları, bölme çerçevesi, kemer borusu, motor/akü bağlantıları) AYNI; yalnız görünen üç zincir tek parça BÜKÜLMÜŞ
boruya çevrilir ve mevcut düğümlerden geçer (diğer borular aynı noktalara kaynaklanır):
  1. Yan üst ray: burun → ön direk → çatı → kuyruk (her iki yan)   2. Ön kabin halkası (x 1150–1255)   3. Ana halka (x 2150)
Eğri: SABİT YARIÇAPLI büküm (CNC boru bükme): her köşe iki doğruya teğet yay, dış zarf mevcut köşeli çizginin içinde kalır.\n(Catmull-Rom denendi: çatıyı ~60 mm şişirdiği ve değişken yarıçap bükülemediği için bırakıldı.)
Çıktılar: out/v31_graph_B.json, out/sase_planB_karsilastirma.json; CAD: @model sase_planB / gorsel_planB_karsilastirma."""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
G = json.loads(Path("out/v31_graph.json").read_text())
X = np.array(G["nodes"], float)

ZINCIR = {
    "yan_ust_ray": [(0, 250, 250), (960, 453, 422), (1255, 945, 315), (2150, 950, 320), (2680, 800, 250), (2800, 300, 250)],
    "on_halka": [(1150, 0, 600), (1150, 557, 600), (1255, 945, 315), (1255, 945, -315), (1150, 557, -600), (1150, 0, -600)],
    "ana_halka": [(2150, 0, 600), (2150, 550, 600), (2150, 950, 320), (2150, 950, -320), (2150, 550, -600), (2150, 0, -600)],
}
def ayna(z): return [(x, y, -zz) for x, y, zz in z]
ZINCIRLER = [("yan_ust_ray_sol", ZINCIR["yan_ust_ray"]), ("yan_ust_ray_sag", ayna(ZINCIR["yan_ust_ray"])),
             ("on_halka", ZINCIR["on_halka"]), ("ana_halka", ZINCIR["ana_halka"])]

def catmull(P, n=10, alfa=0.5):
    """Merkezcil Catmull-Rom: P noktalarından geçen eğri, açıklık başına n parça. Uçlarda yansıtılmış hayalet nokta."""
    P = [np.asarray(p, float) for p in P]
    Q = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
    out = [P[0]]
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        t0 = 0.0; t1 = t0 + np.linalg.norm(p1 - p0) ** alfa; t2 = t1 + np.linalg.norm(p2 - p1) ** alfa; t3 = t2 + np.linalg.norm(p3 - p2) ** alfa
        for t in np.linspace(t1, t2, n + 1)[1:]:
            A1 = (t1 - t) / (t1 - t0) * p0 + (t - t0) / (t1 - t0) * p1
            A2 = (t2 - t) / (t2 - t1) * p1 + (t - t1) / (t2 - t1) * p2
            A3 = (t3 - t) / (t3 - t2) * p2 + (t - t2) / (t3 - t2) * p3
            B1 = (t2 - t) / (t2 - t0) * A1 + (t - t0) / (t2 - t0) * A2
            B2 = (t3 - t) / (t3 - t1) * A2 + (t - t1) / (t3 - t1) * A3
            out.append((t2 - t) / (t2 - t1) * B1 + (t - t1) / (t2 - t1) * B2)
    return np.array(out)

def min_yaricap(Y):
    r = []
    for a, b, c in zip(Y, Y[1:], Y[2:]):
        ab, bc, ca = np.linalg.norm(b - a), np.linalg.norm(c - b), np.linalg.norm(a - c)
        s2 = np.linalg.norm(np.cross(b - a, c - a))
        r.append(np.inf if s2 < 1e-9 else ab * bc * ca / (2 * s2))
    return float(min(r))

def nid(p, Xs):
    d = np.linalg.norm(Xs - np.asarray(p, float), axis=1); i = int(np.argmin(d)); return i if d[i] < 3 else None

R_HEDEF = {"yan_ust_ray": 250.0, "halka": 200.0}; R_MIN = 150.0      # Ø30 boru: 5D = 150 mm (CNC büküm kalıbı)
def kose(Pp, V, Pn, R, n=8):
    """Sabit yarıçaplı büküm: iki doğru parçasına teğet yay. Dönüş: (yay noktaları T1..T2, tepe, R_gercek)."""
    u1 = (Pp - V) / np.linalg.norm(Pp - V); u2 = (Pn - V) / np.linalg.norm(Pn - V)
    th = np.arccos(np.clip(u1 @ u2, -1, 1))
    if th > np.radians(178): return [V], V, np.inf
    R = min(R, 0.45 * min(np.linalg.norm(Pp - V), np.linalg.norm(Pn - V)) * np.tan(th / 2))
    tt = R / np.tan(th / 2); T1, T2 = V + u1 * tt, V + u2 * tt
    bis = (u1 + u2) / np.linalg.norm(u1 + u2); C = V + bis * R / np.sin(th / 2)
    a, b = T1 - C, T2 - C; om = np.arccos(np.clip(a @ b / R**2, -1, 1))
    yay = [C + (np.sin((1 - s) * om) * a + np.sin(s * om) * b) / np.sin(om) for s in np.linspace(0, 1, n + 1)]
    return yay, yay[n // 2], R

def bukumlu(V, R):
    """V köşeli çizgi; iç köşeler R ile bükülür. Dönüş: nokta dizisi, her iç köşenin tepe noktası, kullanılan yarıçaplar."""
    pts = [V[0]]; tepe = []; Rs = []
    for i in range(1, len(V) - 1):
        yay, ap, r = kose(V[i - 1], V[i], V[i + 1], R); pts += yay; tepe.append(ap); Rs.append(r)
    pts.append(V[-1]); return np.array(pts), tepe, Rs

def graf_B():
    """Önce iki halka bükülür (köşe düğümü yayın tepesine taşınır, ona bağlı diğer borular onu izler), sonra yan raylar
    güncel düğümlerden geçer ve bükülür; halka-ray kesişiminde ray yayının tepesi halka düğümüne kısa bir bağla (kaynak
    kümesi/köşebent) bağlanır."""
    nodes = np.array(G["nodes"], float); mem = [list(m) for m in G["members"]]; grp = list(G["groups"])
    kaldir = set(); yeni = []; egriler = {}; bilgi = {}
    sira = [z for z in ZINCIRLER if "halka" in z[0]] + [z for z in ZINCIRLER if "ray" in z[0]]
    tasindi = set()
    for ad, Z in sira:
        ids = [nid(p, np.array(G["nodes"], float)) for p in Z]; assert None not in ids, (ad, Z)
        for a, b in zip(ids, ids[1:]):
            for k, (i, j) in enumerate(mem):
                if {i, j} == {a, b}: kaldir.add(k)
        V = [nodes[i].copy() for i in ids]
        Y, tepe, Rs = bukumlu(V, R_HEDEF["halka" if "halka" in ad else "yan_ust_ray"])
        egriler[ad] = Y; bilgi[ad] = dict(bukum_yaricaplari_mm=[round(r) for r in Rs])
        # iç köşe düğümleri
        kose_id = ids[1:-1]; bag = []
        for i, ap in zip(kose_id, tepe):
            if i in tasindi: bag.append((i, ap))          # halkaya ait düğüm: ray yayı tepesinden kısa bağ
            else: nodes[i] = ap; tasindi.add(i)
        # nokta dizisini düğümlere çevir
        Xl = list(nodes); idx = []
        for q in Y:
            d = np.linalg.norm(np.array(Xl) - q, axis=1); j = int(np.argmin(d))
            if d[j] < 0.5: idx.append(j)
            else: Xl.append(q); idx.append(len(Xl) - 1)
        nodes = np.array(Xl)
        for a, b in zip(idx, idx[1:]):
            if a != b: yeni.append(([a, b], f"PlanB büküm {ad}"))
        for i, ap in bag:
            j = int(np.argmin(np.linalg.norm(nodes - ap, axis=1)))
            L = float(np.linalg.norm(nodes[j] - nodes[i])); bilgi[ad].setdefault("halka_bag_mm", []).append(round(L))
            if L > 0.5: yeni.append(([i, j], f"PlanB küme bağı {ad}"))
    keep = [k for k in range(len(G["members"])) if k not in kaldir]
    members = [mem[k] for k in keep] + [m for m, _ in yeni]; groups = [grp[k] for k in keep] + [g for _, g in yeni]
    GB = dict(G); GB.update(nodes=nodes.tolist(), members=members, groups=groups)
    kayma = {str(list(map(int, G["nodes"][i]))): round(float(np.linalg.norm(nodes[i] - np.array(G["nodes"][i]))), 1) for i in sorted(tasindi)}
    return GB, egriler, len(kaldir), bilgi, kayma

if __name__ == "__main__":
    GB, E, nk, bilgi, kayma = graf_B()
    Path("out/v31_graph_B.json").write_text(json.dumps(GB))
    rap = {"kaldirilan_duz_boru": nk, "kose_dugumu_kaymasi_mm": kayma}
    for ad, Y in E.items():
        rap[ad] = dict(bilgi[ad], boy_mm=round(float(np.sum(np.linalg.norm(np.diff(Y, axis=0), axis=1)))),
                       y_maks=round(float(Y[:, 1].max())), z_maks=round(float(abs(Y[:, 2]).max())))
    # kask: tepe noktası çevresinde boru merkez çizgilerine en küçük mesafe (eski / yeni)
    KASK = np.array([1888.0, 702.0, 0.0])
    def kask_mesafe(nodes, members):
        Xn = np.array(nodes, float); best = 1e9
        for a, b in members:
            A, B = Xn[a], Xn[b]; d = B - A; t = np.clip((KASK - A) @ d / (d @ d), 0, 1); best = min(best, np.linalg.norm(A + t * d - KASK))
        return round(float(best))
    rap["kask_merkezi_boru_ekseni_mm"] = dict(mevcut=kask_mesafe(G["nodes"], G["members"]), planB=kask_mesafe(GB["nodes"], GB["members"]))
    Yr = E["yan_ust_ray_sol"]; tav = Yr[(Yr[:, 0] > 1300) & (Yr[:, 0] < 2100)]
    rap["cati_rayi_en_alcak_y_mm"] = round(float(tav[:, 1].min()))
    print(json.dumps(rap, ensure_ascii=False, indent=1))
    Path("out/sase_planB_geometri.json").write_text(json.dumps(rap, ensure_ascii=False, indent=1))

# ---------------- CAD (görsel karşılaştırma) ----------------
def _cad():
    import build123d as bd
    from cad import model
    def duz(a, b, r=15.0):
        a, b = bd.Vector(*map(float, a)), bd.Vector(*map(float, b)); d = b - a
        return bd.Solid.make_cylinder(r, d.length, bd.Plane(origin=a, z_dir=d.normalized()))
    def bukulu(V, R, r=15.0):
        """Doğru + teğet yay (ThreePointArc) teli boyunca Ø30 süpürme: gerçek CNC büküm geometrisi."""
        V = [np.asarray(v, float) for v in V]; kenar = []; bas = V[0]
        for i in range(1, len(V) - 1):
            yay, ap, _ = kose(V[i - 1], V[i], V[i + 1], R)
            kenar.append(bd.Line(tuple(bas), tuple(yay[0])))
            kenar.append(bd.ThreePointArc(tuple(yay[0]), tuple(ap), tuple(yay[-1]))); bas = yay[-1]
        kenar.append(bd.Line(tuple(bas), tuple(V[-1])))
        w = bd.Wire(kenar); t0 = kenar[0] @ 0; d0 = kenar[0] % 0
        prof = bd.Circle(r).locate(bd.Location(bd.Plane(origin=t0, z_dir=d0)))
        return bd.sweep(prof, path=w, transition=bd.Transition.ROUND)
    def kafes(graf, bukumlu_mu):
        Xg = np.array(graf["nodes"], float); parts = []
        for (a, b), g in zip(graf["members"], graf["groups"]):
            if g.startswith("PlanB büküm"): continue
            parts.append(duz(Xg[a], Xg[b]))
        dug = set(i for m, g in zip(graf["members"], graf["groups"]) if not g.startswith("PlanB büküm") for i in m)
        parts += [bd.Solid.make_sphere(15.0).moved(bd.Location(tuple(Xg[i]))) for i in dug]
        if bukumlu_mu:
            GB, *_ = graf_B(); Xb = np.array(GB["nodes"], float)
            for ad, Z in ZINCIRLER:
                ids = [nid(p, X) for p in Z]
                V = [Xb[i] for i in ids]
                # ray: halka düğümleri tutulmuş; ray köşeleri halkanın güncel düğümlerinden geçer (graf_B ile aynı sıra)
                parts.append(bukulu(V, R_HEDEF["halka" if "halka" in ad else "yan_ust_ray"]))
        return parts
    return bd, model, kafes

try:
    bd, model, _kafes = _cad()
    @model
    def sase_mevcut_gorsel():
        return bd.Compound(_kafes(G, False), label="sase_mevcut").rotate(bd.Axis.X, 90)
    @model
    def sase_planB():
        GB, *_ = graf_B(); return bd.Compound(_kafes(GB, True), label="sase_planB_kavisli").rotate(bd.Axis.X, 90)
except ImportError: pass

if __name__ == "__main__" and "sase_planB" in globals():
    for fn in (sase_mevcut_gorsel, sase_planB): print(fn.__name__, fn().id)
