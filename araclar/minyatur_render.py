"""Minyatür stüdyo render'ı (Blender, cad'in bpy ortamı). python araclar/minyatur_render.py <klasör>"""
import sys, math
from pathlib import Path
import bpy
from mathutils import Vector
D = Path(sys.argv[-1]); OUT = D.parent / "gorseller"; OUT.mkdir(exist_ok=True)
def sahne():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.samples = 64; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1000; sc.render.film_transparent = False; sc.view_settings.exposure = -1.6
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.93, 0.93, 0.92, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    return sc
def mat(ad, renk, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(ad); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*renk, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal; return m
def yukle(ad, malz):
    bpy.ops.wm.stl_import(filepath=str(D / f"_onizleme_{ad}.stl")); o = bpy.context.selected_objects[0]
    o.scale = (0.001, 0.001, 0.001); o.data.materials.clear(); o.data.materials.append(malz); o.active_material = malz
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
    except Exception: bpy.ops.object.shade_smooth()
    print("malzeme", o.name, o.active_material.name); return o
def isik(ad, loc, enerji, boyut=1.0):
    l = bpy.data.lights.new(ad, "AREA"); l.energy = enerji; l.size = boyut; o = bpy.data.objects.new(ad, l); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector((0.16, 0.0, 0.05)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
def kamera(loc, hedef, lens=55):
    c = bpy.data.cameras.new("c"); c.lens = lens; o = bpy.data.objects.new("c", c); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(hedef) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); bpy.context.scene.camera = o
def zemin():
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0.16, 0.0, 0)); bpy.context.active_object.data.materials.append(mat("zemin", (0.85, 0.85, 0.84), 0.8))
for gorunum in ("montaj", "montaj_arka", "kabuksuz"):
    sc = sahne(); zemin()
    S = yukle("sase", mat("sase", (0.62, 0.64, 0.67), 0.45, 0.3)); T = yukle("teker", mat("teker", (0.06, 0.06, 0.07), 0.7))
    if gorunum.startswith("montaj"): yukle("kabuk", mat("kabuk", (0.09, 0.1, 0.11), 0.35))
    isik("k1", (0.6, -0.9, 0.8), 120, 0.8); isik("k2", (-0.5, 0.6, 0.6), 60, 1.2); isik("k3", (0.16, -0.06, 1.2), 50, 1.5)
    if gorunum == "montaj_arka":
        kamera((0.58, 0.40, 0.22), (0.165, 0.0, 0.05), 55)
    else:
        kamera((-0.24, -0.44, 0.24) if gorunum == "montaj" else (0.52, -0.46, 0.33), (0.155, 0.0, 0.045), 55)
    sc.render.filepath = str(OUT / f"minyatur_{gorunum}.png"); bpy.ops.render.render(write_still=True)
print("bitti", OUT)
