"""GT kabuk (Blender) ile mevcut şase v3.1 borularının ve sürücünün uyumu: her boru noktasının kabuğun iç yüzüne
mesafesi (kabuk 4 mm + 10 mm montaj boşluğu = 14 mm gerekli). Çalıştır: cad run tasarim/gt3d/sase_uyum.py"""
import json, math, sys
from pathlib import Path
import numpy as np
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
R = Path(__file__).resolve().parents[2]
bpy.ops.wm.open_mainfile(filepath=str(R / "tasarim/gt3d/render/vaccino_gt_v3.blend"))
gov = bpy.data.objects["govde"]; dg = bpy.context.evaluated_depsgraph_get(); T = BVHTree.FromObject(gov, dg)
B = lambda X, Y, Z: Vector((-X / 1000, Z / 1000, (Y + 164) / 1000))
def icerde(p):
    n = 0; o = p.copy(); d = Vector((0.0, 0.013, 1.0)).normalized()
    while True:
        h = T.ray_cast(o, d)
        if h[0] is None: break
        n += 1; o = h[0] + d * 1e-5
    return n % 2 == 1
GEREK = 14.0 + 15.0          # boru yarıçapı 15 + kabuk/boşluk 14 (mm)
sonuc = []
KAYNAK = next((a for a in sys.argv if a.endswith(".json")), "out/sase_v4_uyeler.json")
print("şase:", KAYNAK)
for b in json.load(open(R / KAYNAK)):
    a, c = np.array(b["a"], float), np.array(b["b"], float); en_kotu = 1e9; disari = False
    for t in np.linspace(0, 1, 25):
        q = a + (c - a) * t; p = B(*q)
        loc, nrm, i, d = T.find_nearest(p)
        mm = d * 1000 * (1 if icerde(p) else -1)
        en_kotu = min(en_kotu, mm)
    sonuc.append((b["i"], b["g"], round(en_kotu), b["a"], b["b"]))
kotu = [s for s in sonuc if s[2] < GEREK]
print(f"üye sayısı {len(sonuc)}; kabuğa {GEREK:.0f} mm'den yakın/dışarıda: {len(kotu)}")
for s in sorted(kotu, key=lambda s: s[2]): print(" ", s[0], s[1], "en yakın", s[2], "mm", np.round(s[3]).tolist(), np.round(s[4]).tolist())
# Madde 26b: kask (Ø260, merkez 1888/702) ile her boru yüzeyi arasında ≥ 50 mm
K = np.array([1888.0, 702.0, 0.0]); en = 1e9; ne = None
for b in json.load(open(R / KAYNAK)):
    a, c = np.array(b["a"], float), np.array(b["b"], float); d = c - a; t = np.clip((K - a) @ d / (d @ d), 0, 1)
    m = np.linalg.norm(a + t * d - K) - 130 - 15
    if m < en: en, ne = m, b
print(f" kask–boru en yakın boşluk {en:.0f} mm (≥50 gerekli) üye {ne['i']} {ne['g']}")
# sürücü: kask üstü / omuz / dizler
for ad, q in (("kask üstü", (1888, 832, 0)), ("kask arka", (2018, 702, 0)), ("omuz sol", (1858, 510, 210)), ("diz", (1168, 300, 100)), ("ayak ucu", (640, 200, 100))):
    p = B(*q); loc, nrm, i, d = T.find_nearest(p); print(" sürücü", ad, "kabuğa", round(d * 1000 * (1 if icerde(p) else -1)), "mm")
