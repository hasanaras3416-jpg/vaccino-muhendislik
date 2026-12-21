"""V12 kabuksuz mekanik görüntüler (Blender/Cycles) — 20 Ara 2026, proje dosyası için.
Girdi: V12 zincirinin GLB'si (metre; Blender'a aktarınca araç x,y,z / 1000). Çıktı: rapor/v12_mekanik/*.png
Çalıştır (bpy olan python): python3 araclar/v12_mekanik_render.py GLB [CIKIS]"""
import sys, math
from pathlib import Path
import bpy
from mathutils import Vector, Matrix

GLB = sys.argv[1]
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "rapor/v12_mekanik"); OUT.mkdir(parents=True, exist_ok=True)
GIZLE = ("kabuk", "cam_", "ic_camurluk", "kapi", "izgara", "sinyal", "far", "silecek", "difuzor", "mentese", "dzus", "kilit", "bagaj_paneli", "hava", "arka_maske", "arka_yazi", "plaka", "arka_valans", "teker_arkasi_kanatcik", "teker_onu_kanatcik", "otonom_lamba_bandi", "ayna_kamerasi", "isik_bandi", "maske_altin_cizgi")
M = Matrix(((-1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))   # araç (x,y,z) → Blender (−x, z, y)
def B(p): return M @ (Vector(p) * 0.001)

bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=GLB)
kok = bpy.data.objects.new("kok", None); sc.collection.objects.link(kok)
import os as _os
GIZLE = GIZLE + tuple(x for x in _os.environ.get("EKGIZLE", "").split(",") if x)          # 22 Ara: görünüşe özel ek gizleme
GOSTER = tuple(x for x in _os.environ.get("GOSTER", "").split(",") if x)                  # doluysa yalnız bu önekli parçalar
for o in list(sc.objects):
    if o is kok: continue
    if GOSTER and o.type == "MESH" and not any(o.name.startswith(g) or ("/" + g) in o.name for g in GOSTER):
        o.hide_render = True; continue
    if any(o.name.startswith(g) or ("/" + g) in o.name for g in GIZLE):
        o.hide_render = True; continue
    if o.parent is None: o.parent = kok
# glTF içe aktarımı Y-yukarıyı Z-yukarıya çevirir: Blender (gx, −gz, gy) = araç (x, y, z)/1000 → M ile (−x, z, y)
kok.matrix_world = M

sc.render.engine = "CYCLES"; sc.cycles.samples = 48; sc.cycles.use_denoising = True
sc.view_settings.view_transform = "Standard"; sc.render.film_transparent = True; sc.render.resolution_x, sc.render.resolution_y = 2000, 1250
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.96, 0.955, 0.94, 1); bg.inputs[1].default_value = 0.85
for rot, en in (((0.9, 0.2, 0.6), 3.2), ((0.4, -0.9, -1.0), 1.4)):
    l = bpy.data.lights.new("g", "SUN"); l.energy = en; lo = bpy.data.objects.new("g", l); lo.rotation_euler = rot; sc.collection.objects.link(lo)
zemin = bpy.data.meshes.new("zemin"); zemin.from_pydata([(-20, -20, 0), (20, -20, 0), (20, 20, 0), (-20, 20, 0)], [], [(0, 1, 2, 3)])
zo = bpy.data.objects.new("zemin", zemin); sc.collection.objects.link(zo); zo.location.z = B((0, -164, 0)).z
zo.is_shadow_catcher = True
zm = bpy.data.materials.new("zm"); zm.use_nodes = True; zm.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.93, 0.925, 0.91, 1); zemin.materials.append(zm)
kam = bpy.data.cameras.new("k"); ko = bpy.data.objects.new("k", kam); sc.collection.objects.link(ko); sc.camera = ko

GORUNUS = {  # ad: (kamera, hedef, odak mm)
    "kabuksuz_on34": ((-2400, 1500, 2900), (1500, 250, 0), 40),
    "kabuksuz_yan": ((1550, 500, 6800), (1550, 300, 0), 50),
    "kabuksuz_arka34": ((5600, 1600, 2700), (1500, 250, 0), 40),
    "burun_mc2_kremayer": ((-700, 1100, 1300), (180, 60, 0), 35),
    "on_kose": ((-500, 650, 1750), (480, 120, 430), 35),
    "arka_kose": ((3700, 900, 1650), (2400, 120, 420), 35),
    "kabin_ust": ((1650, 4200, 900), (1450, 250, 0), 45),        # KTR: kabin üstten
    "kokpit": ((900, 1500, 1500), (1700, 350, 0), 32),           # KTR: koltuk, kemer, direksiyon
    "direksiyon_hatti": ((350, 1000, 1100), (750, 250, 0), 32),  # KTR: simit, kolon, kremayer
    "sase_iso": ((-2000, 1700, 2700), (1500, 300, 0), 40),        # sezon raporu: GOSTER=sase,... ile yalnız şase
    "sase_ust": ((1650, 4600, 700), (1500, 250, 0), 42),
    "gobek": ((250, 250, 1450), (475, 120, 560), 50),              # EKGIZLE=jant,lastik,kollu ile göbek grubu
    "elektronik": ((3700, 1500, 1000), (2450, 150, 0), 35),        # arka bölme: akü, SEM-G4, bilgisayar
    "arka_tahrik": ((3500, 1300, -1100), (2450, 100, 0), 35),      # arka sağdan üstten tahrik
}
import os
if os.environ.get("SADECE"): GORUNUS = {k: v for k, v in GORUNUS.items() if k in os.environ["SADECE"].split(",")}
for ad, (p, t, f) in GORUNUS.items():
    kam.lens = f; ko.location = B(p)
    yon = B(t) - B(p); ko.rotation_euler = yon.to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = str(OUT / f"{ad}.png"); bpy.ops.render.render(write_still=True); print("yazıldı", ad)
