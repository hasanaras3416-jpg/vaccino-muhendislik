"""Vaccino Sürücü Stüdyosu modeli (Blender, bpy). Ekibin sürücü modeli (driver-mileage.glb, 174 cm, eller simitte) gerçek
koltuk, 5 noktalı kemer ve simitle birleşir; stüdyo malzemeleri verilir; site kamerası için FocusHelmet / FocusSuit /
FocusGlove boşlukları eklenir. Çıktı: export/studyo/vaccino_pilot.glb (+ önizleme PNG).
Çalıştır: cad run araclar/studyo/studyo_blender.py [onizleme]"""
import sys, math
from pathlib import Path
import bpy, bmesh
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
SURUCU = ROOT / "input/surucu/driver-mileage.glb"
KOKPIT = ROOT / "export/studyo/koltuk_kemer.glb"
OUT = ROOT / "export/studyo"

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

def iceri(yol):
    once = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(yol))
    return [o for o in bpy.data.objects if o not in once]

pilot = iceri(SURUCU); kokpit = iceri(KOKPIT)
# koltuk ayakları şase raylarına bağlanır; stüdyoda şase olmadığı için çıkarılır
sil = [o for o in kokpit if o.name.startswith(("koltuk_on_ayak", "koltuk_arka_dikme"))]
kokpit = [o for o in kokpit if o not in sil]
for o in sil: bpy.data.objects.remove(o, do_unlink=True)
# omuz kemeri borusu (D8, x=2150 y=550): glTF (0, 0,71, −0,682) → Blender (0, 0,682, 0,71); kısa parça, kayışların bağlandığı yer
bpy.ops.mesh.primitive_cylinder_add(radius=0.015, depth=0.62, location=(0, 0.682, 0.710), rotation=(0, math.pi / 2, 0), vertices=48)
boru = bpy.context.active_object; boru.name = "koltuk_kemer_borusu"; kokpit.append(boru)

# ------------------------------------------------------------ malzemeler (stüdyo dili: grafit, mat siyah, şampanya)
def mat(ad, renk, metal=0.0, puruz=0.5, kaplama=0.0, ilet=0.0, ior=1.45):
    m = bpy.data.materials.new(ad); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*renk, 1.0)
    b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = puruz
    if kaplama: b.inputs["Coat Weight"].default_value = kaplama; b.inputs["Coat Roughness"].default_value = 0.03
    if ilet: b.inputs["Transmission Weight"].default_value = ilet; b.inputs["IOR"].default_value = ior
    return m
def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
M = {
    "tulum": mat("Tulum_MatSiyah", srgb("#16181b"), 0.0, 0.82),
    "panel": mat("Tulum_AntrasitPanel", srgb("#2c3035"), 0.05, 0.6),
    "kask": mat("Kask_Beyaz_Parlak", srgb("#efede8"), 0.0, 0.18, kaplama=1.0),
    "serit": mat("Kask_SampanyaSerit", srgb("#cbb98b"), 0.6, 0.28, kaplama=0.6),
    "vizor": mat("Vizor_Fume", srgb("#101418"), 0.2, 0.04, kaplama=1.0),
    "conta": mat("Kask_Conta", srgb("#1b1d20"), 0.0, 0.7),
    "eldiven": mat("Eldiven_Siyah", srgb("#1a1c1f"), 0.0, 0.62),
    "ayakkabi": mat("Bot_Siyah", srgb("#121315"), 0.0, 0.5),
    "ten": mat("Ten", srgb("#c99a7a"), 0.0, 0.55),
    "kemer": mat("Kemer_Dokuma", srgb("#1f2228"), 0.0, 0.85),
    "toka": mat("Toka_Metal", srgb("#c0c4c8"), 1.0, 0.22),
    "amblem": mat("Amblem_V", srgb("#cbb98b"), 0.7, 0.25),
    "koltuk": mat("Koltuk_Kabuk", srgb("#0f1012"), 0.0, 0.35, kaplama=0.4),
    "kopuk": mat("Koltuk_Dolgu", srgb("#23262b"), 0.0, 0.9),
    "simit": mat("Simit_Alcantara", srgb("#141518"), 0.0, 0.8),
    "gobek": mat("Simit_Gobek", srgb("#8d9196"), 1.0, 0.3),
    "metal": mat("Ayak_Alu", srgb("#9aa1a7"), 1.0, 0.35),
    "emniyet": mat("Emniyet_Kirmizi", srgb("#8b1e24"), 0.0, 0.45),
}
ESLE = [("Visor", "vizor"), ("HelmetStripe", "serit"), ("HelmetSeal", "conta"), ("Helmet", "kask"), ("SuitPanels", "panel"),
        ("Suit", "tulum"), ("Gloves", "eldiven"), ("Shoes", "ayakkabi"), ("Body", "tulum"), ("Harness", "kemer"), ("Emblem", "amblem"),
        ("SafetyDevices", "emniyet"), ("koltuk_kopuk", "kopuk"), ("koltuk_kabuk", "koltuk"), ("koltuk_", "metal"), ("kemer_toka", "toka"),
        ("kemer_", "kemer"), ("direksiyon_simidi", "simit"), ("direksiyon_", "gobek")]
def malzeme_adi(o):
    ad = o.name
    for p in [o] + list(o.parents if hasattr(o, "parents") else []):
        pass
    k = o; isim = []
    while k: isim.append(k.name); k = k.parent
    for anahtar, m in ESLE:
        if any(n.startswith(anahtar) or anahtar in n for n in isim): return m
    for ms in (o.material_slots if o.type == "MESH" else []):
        if ms.material:
            for anahtar, m in ESLE:
                if anahtar.lower() in ms.material.name.lower(): return m
    return None

mesler = [o for o in pilot + kokpit if o.type == "MESH"]
for o in mesler:
    m = malzeme_adi(o)
    if m is None:
        print("malzeme eşlenmedi:", o.name, [s.material.name for s in o.material_slots if s.material]); continue
    o.data.materials.clear(); o.data.materials.append(M[m])
    # yumuşak gölgeleme + keskin kenar koruma (açıya göre), CAD faset görüntüsünü giderir
    bpy.context.view_layer.objects.active = o
    for p in o.data.polygons: p.use_smooth = True
    mod = o.modifiers.new("YumusakAci", "NODES") if False else None
    try:
        o.data.set_sharp_from_angle(angle=math.radians(35))
    except Exception:
        pass

# ------------------------------------------------------------ zemin hizası: en alt nokta y=0 (glTF), Blender'da z=0
def dunya_kutu(objs):
    lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
    for o in objs:
        if o.type != "MESH": continue
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c); lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi
kok = bpy.data.objects.new("VaccinoPilot", None); scene.collection.objects.link(kok)
for o in pilot + kokpit:
    if o.parent is None: o.parent = kok
bpy.context.view_layer.update()
lo, hi = dunya_kutu(mesler)
kok.location.z -= lo.z
bpy.context.view_layer.update()
lo, hi = dunya_kutu(mesler)
print("kutu", [round(x, 3) for x in lo], [round(x, 3) for x in hi])

# ------------------------------------------------------------ odak boşlukları (Blender Z-yukarı; glTF'de Y-yukarı olur)
def merkez(anahtar):
    objs = [o for o in mesler if anahtar in o.name]
    a, b = dunya_kutu(objs); return (a + b) / 2, a, b
kask, _, _ = merkez("Helmet")
govde, _, _ = merkez("SuitPanels")
eld = [o for o in mesler if "Gloves" in o.name]
# sol eldiven: sürücünün solu glTF +X = Blender +X; eldiven ağının +X yarısının merkezi
bm = bmesh.new(); pts = []
for o in eld:
    for v in o.data.vertices:
        w = o.matrix_world @ v.co
        if w.x > 0: pts.append(w)
sol = sum(pts, Vector()) / max(1, len(pts))
for ad, p in (("FocusHelmet", kask), ("FocusSuit", govde), ("FocusGlove", sol)):
    e = bpy.data.objects.new(ad, None); e.location = p; e.parent = kok; e.matrix_parent_inverse = kok.matrix_world.inverted()
    scene.collection.objects.link(e)
bpy.context.view_layer.update()

# ------------------------------------------------------------ dışa aktar
OUT.mkdir(parents=True, exist_ok=True)
bpy.ops.export_scene.gltf(filepath=str(OUT / "vaccino_pilot.glb"), export_format="GLB", use_selection=False, export_apply=True,
                          export_yup=True, export_animations=False, export_extras=False)
print("glb", (OUT / "vaccino_pilot.glb").stat().st_size // 1024, "KB")

# ------------------------------------------------------------ önizleme (Cycles CPU, sürücüsüz makine)
if "onizleme" in sys.argv[1:]:
    scene.render.engine = "CYCLES"; scene.cycles.samples = 48; scene.cycles.device = "CPU"
    scene.render.compositor_device = "CPU" if hasattr(scene.render, "compositor_device") else None
    scene.render.resolution_x, scene.render.resolution_y = 1200, 1500
    scene.view_settings.view_transform = "AgX"
    w = bpy.data.worlds.new("dunya"); scene.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs["Color"].default_value = (*srgb("#14171a"), 1); w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6
    zemin = bpy.data.meshes.new("zemin"); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=6); bm.to_mesh(zemin)
    z = bpy.data.objects.new("zemin", zemin); scene.collection.objects.link(z); z.data.materials.append(mat("Zemin", srgb("#1b1e22"), 0.3, 0.45))
    def isik(ad, enerji, konum, boyut, renk):
        L = bpy.data.lights.new(ad, "AREA"); L.energy = enerji; L.size = boyut; L.color = renk
        o = bpy.data.objects.new(ad, L); o.location = konum; scene.collection.objects.link(o)
        o.constraints.new("TRACK_TO").target = hedef
    merkez_v = (lo + hi) / 2; merkez_v.z = (lo.z + hi.z) * 0.45
    hedef = bpy.data.objects.new("hedef", None); hedef.location = merkez_v; scene.collection.objects.link(hedef)
    isik("anahtar", 900, merkez_v + Vector((-2.2, 1.8, 2.4)), 2.5, (1.0, 0.95, 0.88))
    isik("kenar", 700, merkez_v + Vector((2.4, -1.2, 1.8)), 1.5, (0.85, 0.9, 1.0))
    isik("dolgu", 180, merkez_v + Vector((0.5, 3.0, 0.6)), 3.0, (1, 1, 1))
    cam = bpy.data.objects.new("kamera", bpy.data.cameras.new("kamera")); cam.data.lens = 70
    yon = Vector((-0.75, 0.85, 0.35)).normalized()                     # sürücünün sol-ön çaprazı
    cam.location = merkez_v + yon * 3.6; scene.collection.objects.link(cam); cam.constraints.new("TRACK_TO").target = hedef
    scene.camera = cam
    scene.render.filepath = str(OUT / "pilot_onizleme.png"); bpy.ops.render.render(write_still=True)
    print("önizleme", scene.render.filepath)
