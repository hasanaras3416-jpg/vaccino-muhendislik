"""Tam araç mesh kontrolü (CAD sunucusu gerektirmez; 16 GB'a sığmayan `cad model interference` yerine).
Girdi: `cad model export <id> arac.glb`. Çıktı: json.
1) Çakışma: sınır kutusu kesişen her parça çifti için manifold kesişim hacmi (mm³). Mesh yaklaşık olduğundan <50 mm³ temaslar
   "temas/yuvarlama" sayılır, ayrıca listelenir.
2) Boşta parça: parça yüzeylerinden örnek noktalar; iki parça arası en küçük nokta uzaklığı ≤ TEMAS mm ise bağlı. Bağlı bileşenler
   (graf) raporlanır: tek büyük bileşen dışındaki her parça "boşta" adayıdır.
Kullanım: python3 araclar/mesh_kontrol.py arac.glb out/mesh_kontrol_v9.json"""
import sys, json, itertools, time
import numpy as np, trimesh, manifold3d as m3
from scipy.spatial import cKDTree
import networkx as nx

GLB, CIKTI = sys.argv[1], sys.argv[2]
TEMAS = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5         # mm: bu uzaklıktan yakın yüzeyler bağlı sayılır
t0 = time.time()
sc = trimesh.load(GLB)
parca = {}
for node in sc.graph.nodes_geometry:
    T, gad = sc.graph[node]
    m = sc.geometry[gad].copy(); m.apply_transform(T); m.apply_scale(1000.0)          # m → mm
    ad = node.split("#")[0]
    parca[ad] = trimesh.util.concatenate([parca[ad], m]) if ad in parca else m
for a in parca:
    parca[a].merge_vertices(merge_tex=True, merge_norm=True)          # GLB yüz başına ayrı köşe yazıyor → kapalı mesh için birleştir
adlar = sorted(parca); n = len(adlar)
B = np.array([np.r_[parca[a].bounds[0], parca[a].bounds[1]] for a in adlar])
def kutu_kes(i, j, pay):
    return np.all(B[i, :3] - pay <= B[j, 3:]) and np.all(B[j, :3] - pay <= B[i, 3:])
def man(mesh):
    return m3.Manifold(m3.Mesh(vert_properties=np.asarray(mesh.vertices, np.float32), tri_verts=np.asarray(mesh.faces, np.uint32)))
M = {}
for a in adlar:
    try:
        mm = man(parca[a]); M[a] = mm if mm.status() == m3.Error.NoError and mm.volume() > 0 else None
    except Exception: M[a] = None
kapali_degil = [a for a in adlar if M[a] is None]
# 1) çakışma
cak, temas = [], []
for i, j in itertools.combinations(range(n), 2):
    if not kutu_kes(i, j, 0.0): continue
    a, b = adlar[i], adlar[j]
    if M[a] is None or M[b] is None: continue
    v = (M[a] ^ M[b]).volume()
    if v > 50.0: cak.append(dict(a=a, b=b, hacim_mm3=round(v, 1)))
    elif v > 0.5: temas.append(dict(a=a, b=b, hacim_mm3=round(v, 1)))
cak.sort(key=lambda r: -r["hacim_mm3"])
# 2) temas grafiği
nok = {}
for a in adlar:
    m = parca[a]; k = int(np.clip(m.area / 4.0, 300, 40000))          # ~2 mm aralık
    try: nok[a] = cKDTree(trimesh.sample.sample_surface_even(m, k)[0])
    except Exception: nok[a] = cKDTree(m.vertices)
G = nx.Graph(); G.add_nodes_from(adlar)
for i, j in itertools.combinations(range(n), 2):
    if not kutu_kes(i, j, TEMAS + 3): continue
    a, b = adlar[i], adlar[j]
    d, _ = nok[a].query(nok[b].data, k=1, distance_upper_bound=TEMAS + 3)
    if np.isfinite(d).any() and d.min() <= TEMAS + 2.0: G.add_edge(a, b, d=float(d.min()))
bil = sorted(nx.connected_components(G), key=len, reverse=True)
def en_yakin(grup):
    """Grubun ana bileşene en yakın parçası ve uzaklığı."""
    en = (None, None, 1e9)
    for a in grup:
        for b in bil[0]:
            i, j = adlar.index(a), adlar.index(b)
            if not kutu_kes(i, j, 60): continue
            d, _ = nok[a].query(nok[b].data, k=1, distance_upper_bound=60)
            if np.isfinite(d).any() and d.min() < en[2]: en = (a, b, float(d.min()))
    return dict(grup=sorted(grup), en_yakin_parca=en[0], ana_yapidaki_komsu=en[1], uzaklik_mm=round(en[2], 1) if en[2] < 1e8 else None)
R = dict(not_="Mesh tabanlı (yaklaşık). Çakışma: manifold kesişim hacmi >50 mm³; 0,5–50 mm³ arası 'temas' (yapıştırma/cıvata yüzleri ve mesh yuvarlaması). "
              f"Boşta: yüzey örnekleri arası en küçük uzaklık ≤{TEMAS}+2 mm olan parçalar bağlı; ana bileşen dışında kalanlar listelenir.",
         parca_sayisi=n, kapali_olmayan_mesh=kapali_degil, cakisma_sayisi=len(cak), cakismalar=cak, temas_sayisi=len(temas), temaslar=temas,
         bilesen_sayisi=len(bil), ana_bilesen=len(bil[0]), bosta_adaylari=[en_yakin(c) for c in bil[1:]], sure_s=round(time.time() - t0))
open(CIKTI, "w").write(json.dumps(R, ensure_ascii=False, indent=1))
print("parça", n, "kapalı değil", len(kapali_degil), "çakışma", len(cak), "temas", len(temas), "bileşen", len(bil), "ana", len(bil[0]), "süre", R["sure_s"], "s")
for r in cak[:40]: print(r)
for r in R["bosta_adaylari"]: print("BOŞTA?", r)
