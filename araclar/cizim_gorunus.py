"""En son STEP parçalarından ortografik çizgi görünüşleri (Blender Freestyle): yan, üst, ön. 1 piksel = 1 mm.
Çalıştır (bpy olan python): python araclar/cizim_gorunus.py PARCA_KLASORU CIKIS_KLASORU"""
import sys, json, math, fnmatch
from pathlib import Path
import bpy
from mathutils import Vector

ARG = [a for a in sys.argv[1:] if not a.startswith("-")]
D, OUT = Path(ARG[0]), Path(ARG[1]); OUT.mkdir(parents=True, exist_ok=True)
P = json.loads((D / "parcalar.json").read_text())
B = lambda X, Y, Z: Vector((-X / 1000.0, Z / 1000.0, (Y + 164.0) / 1000.0))
SETLER = {
    "genel": (["B[0-9]*", "*salincak_*", "coilover*", "jant*", "lastik*", "porya*", "kollu_merkez*", "motor_diferansiyel*", "kremayer*", "toe_kolu*",
               "rot_*", "rotil_*", "direksiyon*", "koltuk*", "*saci*", "fren_diski*", "kaliper*", "aku_*", "semg4_kutu*", "P1_*", "P5_*", "P6_*", "P7_*", "P8_*"], []),
    "sase": (["B[0-9]*", "salincak_kulagi*", "amortisor_ust_braketi*", "P2_*", "sase_46h_*", "civata_M8_46h*"], []),   # 15 Ara: 46h sökülebilir boru (Rev B)
}
import os
if os.environ.get("CIZIM_SET"): SETLER = {k: v for k, v in SETLER.items() if k in os.environ["CIZIM_SET"].split(",")}
GORUNUS = {  # ad: (kamera konumu, dönüş (derece), çözünürlük)
    "yan": ((-1.485, -10.0, 0.65), (90, 0, 0), (3700, 1400)),
    "ust": ((-1.485, 0.0, 10.0), (0, 0, 0), (3700, 1400)),
    "on": ((5.0, 0.0, 0.65), (90, 0, 90), (1500, 1400)),
}
for set_ad, (dahil, haric) in SETLER.items():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.samples = 1; sc.cycles.use_denoising = False   # EEVEE bu sunucuda EGL istiyor
    sc.render.use_freestyle = True; sc.render.line_thickness_mode = "ABSOLUTE"; sc.render.line_thickness = 1.6
    sc.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
    m = bpy.data.materials.new("beyaz"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (1, 1, 1, 1); o_ = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o_.inputs[0])
    vl = sc.view_layers[0]; fs = vl.freestyle_settings; ls = fs.linesets[0] if fs.linesets else fs.linesets.new("ls")
    ls.select_by_visibility = True; ls.visibility = "VISIBLE"; ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True
    fs.crease_angle = math.radians(140)
    if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new("cizgi")
    ls.linestyle.color = (0, 0, 0); ls.linestyle.thickness = 1.6
    n = 0
    for p in P:
        if not any(fnmatch.fnmatch(p["ad"], d) for d in dahil) or any(fnmatch.fnmatch(p["ad"], d) for d in haric): continue
        bpy.ops.wm.stl_import(filepath=str(D / p["dosya"])); ob = bpy.context.selected_objects[0]
        for v in ob.data.vertices:
            x, y, z = v.co; v.co = B(x, y, z)
        ob.data.materials.clear(); ob.data.materials.append(m); n += 1
    for g_ad, (loc, rot, (rx, ry)) in GORUNUS.items():
        cam = bpy.data.cameras.new("c"); cam.type = "ORTHO"; cam.ortho_scale = max(rx, ry) / 1000.0; cam.clip_end = 50
        co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); co.location = loc; co.rotation_euler = [math.radians(a) for a in rot]
        sc.camera = co; sc.render.resolution_x, sc.render.resolution_y = rx, ry; sc.render.resolution_percentage = 100
        sc.render.filepath = str(OUT / f"{set_ad}_{g_ad}.png"); bpy.ops.render.render(write_still=True)
        print("GORUNUS", set_ad, g_ad, n, flush=True)
