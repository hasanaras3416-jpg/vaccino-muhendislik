"""V13 alt şase + V12 süspansiyon/teker/tahrik görüntüleri (Blender/Cycles). 27 Ara 2026.
python3 araclar/v13_alt_sase_render.py out/v13/alt_sase_v13_tekerli.glb rapor/v13_alt_sase
GLB build123d çıkışı: Blender koordinatı = araç (x, y, z)/1000 → M ile (−x, z, y)."""
import sys, os
from pathlib import Path
import bpy
from mathutils import Vector, Matrix
GLB = sys.argv[1]; OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
GIZLE = ("P12_", "yok_", "fren_hat", "fren_ana", "fren_itme", "fren_mc2", "fren_mekik", "fren_motorlu", "fren_oransal", "fren_pedal", "montaj_braketi", "kablolar", "semg4", "joulemetre", "ADC_", "BMS_", "isik_korna")
M = Matrix(((-1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
YUK = M @ Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))   # içe aktarım glTF (x, y, z) → Blender (x, −z, y); araç eksenine geri çevir
def B(p): return M @ (Vector(p) * 0.001)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=GLB)
kok = bpy.data.objects.new("kok", None); sc.collection.objects.link(kok)
for o in list(sc.objects):
    if o is kok: continue
    if any(o.name.startswith(g) for g in GIZLE): o.hide_render = True; continue
    if o.parent is None: o.parent = kok
kok.matrix_world = YUK if '--gltf' in sys.argv else M
sc.render.engine = "CYCLES"; sc.cycles.samples = int(os.environ.get('ORNEK', 40)); sc.cycles.use_denoising = True
sc.view_settings.view_transform = "Standard"; sc.render.resolution_x, sc.render.resolution_y = (1600, 920) if os.environ.get('KUCUK') else (2000, 1150)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.17, 0.19, 0.23, 1); bg.inputs[1].default_value = 1.0
for rot, en in (((0.9, 0.2, 0.6), 3.0), ((0.4, -0.9, -1.0), 1.3)):
    l = bpy.data.lights.new("g", "SUN"); l.energy = en; lo = bpy.data.objects.new("g", l); lo.rotation_euler = rot; sc.collection.objects.link(lo)
zm = bpy.data.meshes.new("zemin"); zm.from_pydata([(-20, -20, 0), (20, -20, 0), (20, 20, 0), (-20, 20, 0)], [], [(0, 1, 2, 3)])
zo = bpy.data.objects.new("zemin", zm); sc.collection.objects.link(zo); zo.location.z = B((0, -164, 0)).z
mat = bpy.data.materials.new("zm"); mat.use_nodes = True; mat.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.24, 0.26, 0.3, 1); zm.materials.append(mat)
kam = bpy.data.cameras.new("k"); ko = bpy.data.objects.new("k", kam); sc.collection.objects.link(ko); sc.camera = ko
GORUNUS = {
    "1_on_sol_34": ((-1500, 1700, 2600), (1400, 120, 0), 35),
    "2_yan": ((1400, 300, 6200), (1400, 150, 0), 45),
    "3_ust": ((1400, 5200, 1), (1400, 0, 0), 40),
    "4_arka_sag_34": ((4300, 1500, -2400), (1400, 120, 0), 35),
    "7_sase_taban": ((300, 2600, 2600), (1400, 60, 0), 38),
    "t1_on_34": ((-2000, 1900, 3000), (1430, 330, 0), 36),
    "t2_yan": ((1430, 420, 5200), (1430, 330, 0), 48),
    "t3_arka_34": ((4700, 1700, -2700), (1430, 330, 0), 36),
    "t4_ust": ((1430, 5600, 1), (1430, 0, 0), 48),
    "5_on_kose": ((-300, 800, 1500), (470, 140, 300), 32),
    "6_arka_kose": ((3500, 900, 1500), (2450, 140, 300), 32),
}
if os.environ.get("SADECE"): GORUNUS = {k: v for k, v in GORUNUS.items() if k in os.environ["SADECE"].split(",")}
for ad, (p, t, f) in GORUNUS.items():
    kam.lens = f; ko.location = B(p)
    ko.rotation_euler = (B(t) - B(p)).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = str(OUT / f"{ad}.png"); bpy.ops.render.render(write_still=True); print("yazıldı", ad)
