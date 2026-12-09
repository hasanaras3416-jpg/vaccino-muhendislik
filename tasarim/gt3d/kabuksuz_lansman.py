"""Vaccino v10 kabuksuz lansman görseli (iş dosyası, sayfa 5): tam araç GLB'si, kabuk/cam/dış trim gizli, koyu stüdyo.
GLB: cad ile v10 tam araçtan dışa aktarılan model (src/arac_v10.py). Çalıştır:
  cad run tasarim/gt3d/kabuksuz_lansman.py <v10.glb> [hizli]
Çıktı: tasarim/gt3d/render/v10/koyu/kabuksuz_34.png"""
import sys, math
from pathlib import Path
import bpy
from mathutils import Vector

HIZLI = "hizli" in sys.argv
GLB = next(a for a in sys.argv if a.endswith(".glb"))
OUT = Path(__file__).resolve().parent / "render" / "v10" / "koyu"; OUT.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=GLB)
from mathutils import Matrix
R = Matrix.Rotation(math.radians(90), 4, "X")          # GLB içeriği Y-yukarı geliyor → Blender Z-yukarı
for o in sc.objects:
    if o.parent is None: o.matrix_world = R @ o.matrix_world
bpy.context.view_layer.update()

GIZLE = ("kabuk", "cam_", "bagaj_paneli", "ic_camurluk", "kapi", "izgara", "maske", "far", "isik", "sinyal", "plaka", "ayna",
         "silecek", "difuzor", "arka_maske", "arka_yazi", "arka_valans", "otonom_lamba", "sensor_taci", "document", "surucu", "baglanti_ayagi", "baglanti_pedi", "bagaj_mandal", "teker_arkasi", "teker_onu", "marspiyel", "mentese", "dzus", "kollu", "kilit", "cekme", "hava")
def mat(ad, renk, metal=0.0, puruz=0.4, kaplama=0.0):
    m = bpy.data.materials.new(ad); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*renk, 1); p.inputs["Metallic"].default_value = metal; p.inputs["Roughness"].default_value = puruz
    for k in ("Coat Weight", "Clearcoat"):
        if k in p.inputs: p.inputs[k].default_value = kaplama; break
    return m
M = dict(alu=mat("alu", (0.78, 0.79, 0.81), 0.55, 0.3), lastik=mat("lastik", (0.025, 0.025, 0.027), 0.0, 0.75),
         jant=mat("jant", (0.06, 0.06, 0.065), 0.9, 0.3), altin=mat("altin", (0.80, 0.60, 0.30), 1.0, 0.25),
         amber=mat("amber", (0.85, 0.35, 0.04), 0.3, 0.35), celik=mat("celik", (0.55, 0.56, 0.58), 1.0, 0.18),
         koyu=mat("koyu", (0.03, 0.03, 0.035), 0.2, 0.45, 0.5), karbon=mat("karbon", (0.035, 0.035, 0.04), 0.3, 0.35, 0.8),
         pcb=mat("pcb", (0.04, 0.12, 0.07), 0.1, 0.4))
def sec_mat(n):
    if n.startswith("B") and n[1:4].isdigit(): return M["alu"]
    for anahtar, m in (("lastik", "lastik"), ("teker", "lastik"), ("jant", "jant"), ("porya", "jant"), ("coilover", "amber"), ("amortisor", "amber"),
                       ("kaliper", "altin"), ("disk", "celik"), ("salincak", "alu"), ("rot", "celik"), ("kremayer", "celik"), ("gobek", "alu"),
                       ("semg4", "pcb"), ("taban", "karbon"), ("bolme", "karbon"), ("direksiyon", "koyu"), ("lidar", "koyu"), ("kamera", "koyu")):
        if n.startswith(anahtar): return M[m]
    return M["koyu"]
gorunen = []
for o in list(sc.objects):
    if o.type != "MESH": continue
    n = o.name.lower()
    if n.startswith(GIZLE): o.hide_render = True; o.hide_set(True); continue
    o.data.materials.clear(); o.data.materials.append(sec_mat(n)); gorunen.append(o)
bb = [o.matrix_world @ Vector(c) for o in gorunen for c in o.bound_box]
mn = Vector((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb))); mx = Vector((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb)))
print("sınır", mn, mx, "görünen", len(gorunen), flush=True)
# zemini lastik altına oturt
zem_z = mn.z
merkez = (mn + mx) / 2; boy = max(mx - mn)
w = bpy.data.worlds.new("d"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.012, 0.012, 0.014, 1)
bpy.ops.mesh.primitive_plane_add(size=60, location=(merkez.x, merkez.y, zem_z)); z = bpy.context.active_object
z.data.materials.append(mat("zemin", (0.02, 0.02, 0.022), 0.0, 0.12, 0.4))
def isik(ad, loc, guc, boy_, renk=(1, 1, 1)):
    l = bpy.data.lights.new(ad, "AREA"); l.energy = guc; l.size = boy_; l.color = renk
    o = bpy.data.objects.new(ad, l); o.location = merkez + Vector(loc); sc.collection.objects.link(o); o.visible_camera = False; o.visible_glossy = ad == "altin_kenar"
    o.rotation_euler = (merkez - o.location).to_track_quat("-Z", "Y").to_euler()
# uzun eksen yönü: araç boyu hangi eksende?
ext = mx - mn; L = 0 if ext.x >= ext.y else 1
isik("ust", (0, 0, 4.5), 900, 4.0)
isik("sol", (0, 4.0, 1.5) if L == 0 else (4.0, 0, 1.5), 280, 4.0)
isik("sag", (0, -4.0, 1.5) if L == 0 else (-4.0, 0, 1.5), 280, 4.0)
isik("altin_kenar", (-4, 3, 1.0) if L == 0 else (3, -4, 1.0), 500, 3.0, (1.0, 0.72, 0.38))
isik("on", (4, -1, 1.2) if L == 0 else (-1, 4, 1.2), 160, 2.5)
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 24 if HIZLI else 96
try: sc.cycles.use_denoising = True
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = (960, 480) if HIZLI else (2000, 1000)
sc.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
cd = bpy.data.cameras.new("k"); cd.lens = 50; cam = bpy.data.objects.new("k", cd); sc.collection.objects.link(cam); sc.camera = cam
def bak(ad, az, el, mesafe):
    a, e = math.radians(az), math.radians(el); hedef = merkez + Vector((0, 0, -0.32))
    yon = Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)))
    if L == 1: yon = Vector((yon.y, yon.x, yon.z))
    cam.location = hedef + yon * mesafe; cam.rotation_euler = (hedef - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = str(OUT / f"{ad}.png"); bpy.ops.render.render(write_still=True); print("render", sc.render.filepath, flush=True)
AZ = [float(a.split("=")[1]) for a in sys.argv if a.startswith("az=")]
AD = next((a.split("=")[1] for a in sys.argv if a.startswith("ad=")), "kabuksuz_34")
EL = [float(a.split("=")[1]) for a in sys.argv if a.startswith("el=")]
bak(AD, AZ[0] if AZ else 215, EL[0] if EL else 13, boy * 2.2)
