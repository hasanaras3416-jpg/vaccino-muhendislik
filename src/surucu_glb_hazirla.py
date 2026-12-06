# /// script
# dependencies = ["trimesh", "numpy", "fast-simplification"]
# ///
"""Ekibin Blender sürücü modeli (input/surucu/driver-{adc,mileage}.glb, 174 cm) → şase koordinatında, seyreltilmiş üçgen kümeleri
(input/surucu/surucu_{adc,mileage}.npz). CAD modeli (src/surucu_model.py) bunlardan yüzey kabuğu kurar.
GLB: metre, Y yukarı, +Z ileri (ayaklar), +X sol. Şase: mm, X geri, Y yukarı, Z sol.
Yerleşim: X = X0 − 1000·z, Y = 1000·y + DY, Z = 1000·x.
  DY: kalçanın en alt noktası (glb y=0,200) koltuk yüzeyine (Y=40: taban çaprazı üstü 15 + 6 boşluk + kabuk 3 + köpük 12 + 4) → DY = −160.
  X0: kask arkası (glb z=−0,582) X=2050'de (bölme borusu ön yüzü 2135 → 85 mm) → X0 = 1468; ayak ucu X=632 (ön çember 540 → 92 mm)."""
import sys, json, numpy as np, trimesh
X0, DY = 1468.0, -160.0
HEDEF = {"base": 9000, "base.001": 3000, "base.002": 1500, "shoes06": 800, "HelmetShell": 2500, "HelmetShell.001": 600,
         "HelmetSeal": 300, "SuitPanels": 1000, "ShoulderStrap1": 600, "SafetyDevices": 400}
def donustur(v): return np.c_[X0 - 1000 * v[:, 2], 1000 * v[:, 1] + DY, 1000 * v[:, 0]]
HAFIF = 0.12                     # paylaşım STEP'i için ayrıca ~%12 seyreltilmiş kopya (surucu_{ad}_hafif.npz)
out_info = {}
for ad in ("adc", "mileage"):
    s = trimesh.load(f"input/surucu/driver-{ad}.glb", force="scene")
    parcalar = {}
    for name, g in s.geometry.items():
        node = [n for n in s.graph.nodes_geometry if s.graph[n][1] == name][0]
        m = g.copy(); m.apply_transform(s.graph.get(node)[0])
        try:
            col = m.visual.material.baseColorFactor
            col = (np.asarray(col[:3], float) / (255.0 if np.max(col[:3]) > 1 else 1.0)).tolist()
        except Exception:
            col = [0.5, 0.5, 0.5]
        n0 = len(m.faces); hedef = HEDEF.get(name, 300)
        if n0 > hedef:
            m = m.simplify_quadric_decimation(face_count=hedef)
        v = donustur(m.vertices); f = np.asarray(m.faces)
        if True:  # X → −z ve Z → x dönüşümü yönlendirmeyi korur (det=+1); yüzey normalleri aynı kalır
            pass
        parcalar[name] = (v, f, col, n0)
    hafif = {}
    for name, (v, f, col, n0) in parcalar.items():
        m2 = trimesh.Trimesh(v, f, process=False)
        hedef2 = max(24, int(len(f) * HAFIF))
        if len(f) > hedef2: m2 = m2.simplify_quadric_decimation(face_count=hedef2)
        hafif[name] = (np.asarray(m2.vertices), np.asarray(m2.faces), col)
    np.savez_compressed(f"input/surucu/surucu_{ad}_hafif.npz", **{f"{k}__v": p[0] for k, p in hafif.items()},
                        **{f"{k}__f": p[1] for k, p in hafif.items()}, **{f"{k}__c": np.array(p[2]) for k, p in hafif.items()})
    np.savez_compressed(f"input/surucu/surucu_{ad}.npz", **{f"{k}__v": p[0] for k, p in parcalar.items()},
                        **{f"{k}__f": p[1] for k, p in parcalar.items()}, **{f"{k}__c": np.array(p[2]) for k, p in parcalar.items()})
    allv = np.vstack([p[0] for p in parcalar.values()])
    out_info[ad] = dict(parca={k: [int(p[3]), int(len(p[1]))] for k, p in parcalar.items()},
                        sinir_min=allv.min(0).round(1).tolist(), sinir_max=allv.max(0).round(1).tolist())
    print(ad, out_info[ad])
json.dump(out_info, open("input/surucu/surucu_bilgi.json", "w"), indent=1)
