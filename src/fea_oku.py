# /// script
# dependencies = ["meshio", "numpy"]
# ///
"""FEA sonucu (result.vtu): von Mises dağılımı, mesnet tekilliklerini dışlayarak.
Kullanım: cad run src/fea_oku.py <result.vtu> <akma MPa> "x,y,z,r" [...]   (dışlanacak küreler: mesnet delikleri)"""
import sys, json, numpy as np, meshio
m = meshio.read(sys.argv[1]); ak = float(sys.argv[2])
P = m.points
alan = None
for k in m.point_data:
    if "mises" in k.lower() or "von" in k.lower(): alan = np.asarray(m.point_data[k]).ravel(); ad = k
if alan is None: print(list(m.point_data)); sys.exit(1)
dis = np.zeros(len(P), bool)
for s in sys.argv[3:]:
    x, y, z, r = map(float, s.split(",")); dis |= np.linalg.norm(P - [x, y, z], axis=1) < r
i = np.argmax(np.where(dis, -1, alan)); j = np.argmax(alan)
u = None
for k in m.point_data:
    if k.lower().startswith(("disp", "u")): u = np.linalg.norm(np.asarray(m.point_data[k]), axis=1)
out = dict(alan=ad, tepe_tum_MPa=round(float(alan[j]), 1), tepe_tum_yer=P[j].round(1).tolist(),
           tepe_mesnet_disi_MPa=round(float(alan[i]), 1), yer=P[i].round(1).tolist(), SF_mesnet_disi=round(ak / float(alan[i]), 2),
           yuzde99_MPa=round(float(np.percentile(alan[~dis], 99)), 1), maks_sehim_mm=round(float(u.max()), 3) if u is not None else None)
print(json.dumps(out, ensure_ascii=False))
