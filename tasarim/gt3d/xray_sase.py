"""GT kabuk + şase v4 röntgen görünüşü: kabuk yarı saydam, şase v4 boruları altın, kask referansı.
cad run tasarim/gt3d/xray_sase.py"""
import json, math
from pathlib import Path
import bpy
from mathutils import Vector
R = Path(__file__).resolve().parents[2]
bpy.ops.wm.open_mainfile(filepath=str(R / "tasarim/gt3d/render/vaccino_gt_v4.blend"))
sc = bpy.context.scene
B = lambda X, Y, Z: Vector((-X / 1000, Z / 1000, (Y + 164) / 1000))
cam = bpy.data.materials.new("xray"); cam.use_nodes = True; b = cam.node_tree.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.25, 0.3, 0.36, 1); b.inputs["Alpha"].default_value = 0.16; b.inputs["Roughness"].default_value = 0.2
for o in bpy.data.objects:
    if o.type in ("MESH", "CURVE", "FONT") and not o.name.startswith(("Plane", "lastik", "jant", "kanat")) and o.name not in ("altin_yay",):
        o.data.materials.clear() if hasattr(o.data, "materials") else None
        try: o.data.materials.append(cam)
        except Exception: pass
bm = bpy.data.materials.new("boru"); bm.use_nodes = True; bb = bm.node_tree.nodes["Principled BSDF"]
bb.inputs["Base Color"].default_value = (0.85, 0.66, 0.32, 1); bb.inputs["Metallic"].default_value = 1; bb.inputs["Roughness"].default_value = 0.3
for u in json.load(open(R / "out/sase_v4_uyeler.json")):
    a, c = B(*u["a"]), B(*u["b"]); d = c - a
    bpy.ops.mesh.primitive_cylinder_add(radius=0.015, depth=d.length, vertices=16, location=(a + c) / 2)
    o = bpy.context.active_object; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    o.data.materials.append(bm)
km = bpy.data.materials.new("kask"); km.use_nodes = True; km.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.9, 0.9, 0.95, 1)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=B(1888, 702, 0)); bpy.context.active_object.data.materials.append(km)
sc.cycles.samples = 48; sc.render.resolution_x, sc.render.resolution_y = 1600, 900
c = sc.camera; hedef = B(1450, 300, 0)
for ad, az, el, d in (("xray_yan", 90, 3, 8.5), ("xray_34", 35, 22, 7.5)):
    a, e = math.radians(az), math.radians(el)
    c.location = hedef + Vector((d * math.cos(e) * math.cos(a), d * math.cos(e) * math.sin(a), d * math.sin(e)))
    c.rotation_euler = (hedef - c.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = str(R / f"tasarim/gt3d/render/{ad}.png"); bpy.ops.render.render(write_still=True); print("render", ad, flush=True)
