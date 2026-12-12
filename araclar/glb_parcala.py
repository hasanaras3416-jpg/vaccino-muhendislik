"""Tam araç GLB'sini (cad model export, Z-yukarı) araç koordinatında parça parça STL'e ayırır; parcalar.json (ad, dosya, min, max) yazar.
cizim_gorunus.py / cizim_pafta.py bu klasörü okur. STEP gerektirmez (STEP zinciri saatler sürüyor).
Çalıştır: python3 araclar/glb_parcala.py ARAC.glb CIKIS_KLASORU"""
import sys, json, re
from pathlib import Path
import numpy as np, trimesh

glb, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
GLB_CAD = np.diag([1000, 1000, 1000, 1.0]) @ np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])   # GLB (m, Z yukarı) → araç (mm, Y yukarı)
sc = trimesh.load(str(glb)); kayit, say = [], {}
for node in sc.graph.nodes_geometry:
    T, g = sc.graph[node]; m = sc.geometry[g].copy(); m.apply_transform(GLB_CAD @ T)
    ad = re.sub(r"[^\w\-]", "_", node.split("/")[-1] if node.startswith("sase/") else node);   # koltuk_pfd/Document… → koltuk_pfd_Document…
    n = say.get(ad, 0); say[ad] = n + 1
    dosya = f"{ad}__{n}.stl" if n else f"{ad}.stl"; m.export(out / dosya)
    kayit.append(dict(ad=ad, dosya=dosya, min=m.bounds[0].round(2).tolist(), max=m.bounds[1].round(2).tolist()))
(out / "parcalar.json").write_text(json.dumps(kayit, ensure_ascii=False, indent=0))
B = np.array([k["min"] for k in kayit]).min(0), np.array([k["max"] for k in kayit]).max(0)
print(len(kayit), "parça; araç kutusu", B[0].round(1), B[1].round(1))
