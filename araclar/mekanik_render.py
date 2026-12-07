"""En son STEP'ten ayrılmış parçaları (araclar/step_parcala.py çıktısı) Blender'da stüdyo ışığında render eder.
Sahne listesi aşağıda: her sahne parça adı desenleriyle (fnmatch) seçer, kamera ve malzeme parça grubuna göre atanır.
Çalıştır (bpy olan cad python'u): python araclar/mekanik_render.py PARCA_KLASORU CIKIS_KLASORU [sahne ...]"""
import sys, json, math, fnmatch
from pathlib import Path
import bpy
from mathutils import Vector

ARG = [a for a in sys.argv[1:] if not a.startswith("-")]
D, OUT = Path(ARG[0]), Path(ARG[1]); OUT.mkdir(parents=True, exist_ok=True)
SEC = ARG[2:]
HIZLI = "--hizli" in sys.argv
P = json.loads((D / "parcalar.json").read_text())
B = lambda X, Y, Z: Vector((-X / 1000.0, Z / 1000.0, (Y + 164.0) / 1000.0))   # şase (X geri, Y yukarı, Z sola) → Blender

# ------------------------------------------------------------------ malzemeler (desen → malzeme adı); ilk eşleşen kazanır
MALZ = {
    "alu_boru": dict(c=(0.66, 0.68, 0.71), m=1.0, r=0.30), "alu_sac": dict(c=(0.70, 0.71, 0.73), m=1.0, r=0.45),
    "alu_cnc": dict(c=(0.88, 0.89, 0.90), m=1.0, r=0.18), "celik": dict(c=(0.42, 0.43, 0.45), m=1.0, r=0.30),
    "celik_koyu": dict(c=(0.16, 0.17, 0.18), m=0.9, r=0.35), "grafit": dict(c=(0.12, 0.13, 0.14), m=0.2, r=0.45),
    "kauçuk": dict(c=(0.025, 0.025, 0.027), m=0.0, r=0.75), "jant": dict(c=(0.78, 0.79, 0.80), m=1.0, r=0.22),
    "kirmizi": dict(c=(0.60, 0.05, 0.06), m=0.2, r=0.35), "altin": dict(c=(0.80, 0.66, 0.36), m=1.0, r=0.28),
    "bakir": dict(c=(0.75, 0.42, 0.22), m=1.0, r=0.3), "kumas": dict(c=(0.04, 0.04, 0.045), m=0.0, r=0.85),
    "kemer": dict(c=(0.55, 0.06, 0.07), m=0.0, r=0.7), "pcb": dict(c=(0.05, 0.25, 0.12), m=0.1, r=0.4),
    "elektronik": dict(c=(0.07, 0.09, 0.14), m=0.3, r=0.4), "surucu": dict(c=(0.85, 0.86, 0.88), m=0.0, r=0.7),
    "turuncu": dict(c=(0.95, 0.42, 0.05), m=0.0, r=0.4),
}
KURAL = [("B[0-9]*", "alu_boru"), ("koltuk_pfd_*", "kumas"), ("amortisor_ust_braketi*", "alu_sac"), ("ADC_*", "elektronik"), ("BMS_*", "elektronik"), ("aku_celik_tepsi*", "celik"), ("aku_hucreler*", "pcb"), ("lastik*", "kauçuk"), ("jant*", "jant"), ("civata_M6_jant*", "celik"), ("sase", "alu_boru"), ("sase*", "alu_boru"),
         ("*saci*", "alu_sac"), ("porya*", "alu_cnc"), ("kollu_merkez*", "alu_cnc"), ("disk_tasiyici*", "alu_cnc"), ("gobek_flansi*", "celik"),
         ("rulman*", "celik"), ("fren_diski*", "celik"), ("kaliper*", "kirmizi"), ("coilover_yay*", "altin"), ("coilover*", "grafit"),
         ("*salincak_*", "celik_koyu"), ("toe_kolu*", "celik_koyu"), ("rot_*", "celik_koyu"), ("salincak_kulagi*", "alu_sac"),
         ("fren_hatlari*", "bakir"), ("fren_*", "grafit"), ("koltuk*", "kumas"), ("kemer_kulagi*", "alu_sac"), ("kemer*", "kemer"),
         ("direksiyon_simidi*", "kumas"), ("direksiyon*", "grafit"), ("kremayer*", "grafit"), ("motor_diferansiyel*", "grafit"),
         ("P1_*", "alu_sac"), ("P2_*", "alu_sac"), ("P3_*", "alu_sac"), ("P11_*", "alu_sac"), ("P*", "celik"),
         ("semg4_kart*", "pcb"), ("semg4*", "elektronik"), ("joulemetre*", "elektronik"), ("aku*", "elektronik"), ("bms*", "elektronik"),
         ("kablolar*", "kirmizi"), ("nextion*", "elektronik"), ("gosterge*", "grafit"), ("otonom_lamba*", "turuncu"), ("lidar*", "elektronik"),
         ("kamera*", "elektronik"), ("sensor_taci*", "grafit"), ("surucu*", "surucu"), ("*pedal*", "grafit"), ("civata*", "celik"),
         ("baglanti*", "alu_sac"), ("dzus*", "celik"), ("mentese*", "celik"), ("kilit*", "celik"), ("cekme_kancasi*", "celik"), ("*", "celik")]
def malz_adi(ad):
    for d, m in KURAL:
        if fnmatch.fnmatch(ad, d): return m
    return "celik"

def sahne_kur():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.samples = 16 if HIZLI else 96; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = (900, 560) if HIZLI else (2000, 1250)
    sc.view_settings.view_transform = "AgX" if "AgX" in [v.identifier for v in bpy.types.ColorManagedViewSettings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
    sc.view_settings.exposure = -1.25
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.78, 0.80, 0.83, 1); bg.inputs[1].default_value = 0.4
    M = {}
    for ad, v in MALZ.items():
        m = bpy.data.materials.new(ad); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*v["c"], 1); b.inputs["Metallic"].default_value = v["m"]; b.inputs["Roughness"].default_value = v["r"]
        M[ad] = m
    zm = bpy.data.materials.new("zemin"); zm.use_nodes = True; zb = zm.node_tree.nodes["Principled BSDF"]
    zb.inputs["Base Color"].default_value = (0.86, 0.87, 0.88, 1); zb.inputs["Roughness"].default_value = 0.55
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0)); bpy.context.active_object.data.materials.append(zm)
    return sc, M

def isik(ad, loc, hedef, enerji, boy):
    l = bpy.data.lights.new(ad, "AREA"); l.energy = enerji; l.size = boy; o = bpy.data.objects.new(ad, l)
    bpy.context.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(hedef) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()

def yukle(secim, M):
    obs = []
    for p in secim:
        bpy.ops.wm.stl_import(filepath=str(D / p["dosya"]))
        o = bpy.context.selected_objects[0]; me = o.data
        for v in me.vertices:
            x, y, z = v.co; v.co = B(x, y, z)
        me.materials.clear(); me.materials.append(M[malz_adi(p["ad"])])
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
        try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(28))
        except Exception:
            for f in me.polygons: f.use_smooth = False
        obs.append(o)
    return obs

def kamera(loc, hedef, lens=50, orto=None):
    c = bpy.data.cameras.new("cam"); c.lens = lens; c.clip_end = 100
    if orto: c.type = "ORTHO"; c.ortho_scale = orto
    o = bpy.data.objects.new("cam", c); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(hedef) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); bpy.context.scene.camera = o

def sec(dahil, haric=(), kutu=None):
    out = []
    for p in P:
        a = p["ad"]
        if not any(fnmatch.fnmatch(a, d) for d in dahil): continue
        if any(fnmatch.fnmatch(a, d) for d in haric): continue
        if kutu:
            c = [(p["min"][i] + p["max"][i]) / 2 for i in range(3)]
            if not all(kutu[2 * i] <= c[i] <= kutu[2 * i + 1] for i in range(3)): continue
        out.append(p)
    return out

HEP = ["*"]
KABUKSUZ_HARIC = ["surucu*", "sensor_taci*", "lidar*", "kamera*", "otonom_lamba*", "isik_korna*", "dzus*", "baglanti_*", "mentese*", "kilit*"]
GOBEK = ["porya*", "rulman*", "gobek_flansi*", "kollu_merkez*", "disk_tasiyici*", "fren_diski*", "kaliper*", "civata_M6_jant*"]
SAHNELER = {
    # ad: (dahil, haric, kutu[xmin,xmax,ymin,ymax,zmin,zmax] (şase koordinatı), kamera konum, hedef (Blender, m), lens)
    "arac_on34": (HEP, KABUKSUZ_HARIC, None, (1.55, -2.55, 1.55), (-1.45, 0.0, 0.30), 42),
    "arac_arka34": (HEP, KABUKSUZ_HARIC, None, (-4.55, 2.35, 1.45), (-1.45, 0.0, 0.30), 42),
    "arac_surucu_yan": (HEP, ["sensor_taci*", "lidar*", "kamera*", "otonom_lamba*", "isik_korna*", "dzus*", "baglanti_*", "mentese*", "kilit*"], None,
                        (-1.45, -5.2, 0.75), (-1.45, 0.0, 0.48), 50),
    "sase": (["B[0-9]*", "*saci*", "salincak_kulagi*", "kemer_kulagi*", "P2_*", "cekme_kancasi*", "kremayer_braketi*", "gosterge_kirisi*"], [], None,
             (1.35, -2.35, 1.65), (-1.40, 0.0, 0.35), 40),
    "sase_ust": (["B[0-9]*", "*saci*", "salincak_kulagi*"], [], None, (-1.45, 0.0, 6.0), (-1.45, 0.0, 0.0), 50),
    "on_kose": (HEP, KABUKSUZ_HARIC + ["lastik*", "koltuk*", "kemer*"], None, (0.55, 1.50, 0.70), (-0.50, 0.42, 0.24), 34),
    "on_kose_tekerli": (HEP, KABUKSUZ_HARIC, None, (0.85, 1.75, 0.80), (-0.55, 0.40, 0.28), 34),
    "gobek": (GOBEK, [], [300, 650, -200, 450, 300, 700], (0.12, 1.30, 0.62), (-0.475, 0.53, 0.28), 55),
    "arka_kose": (HEP, KABUKSUZ_HARIC + ["lastik*", "jant*", "koltuk*"], None, (-1.85, 1.45, 0.95), (-2.45, 0.36, 0.22), 34),
    "arka_tahrik": (HEP, KABUKSUZ_HARIC + ["lastik*", "jant*", "*saci*", "koltuk*", "kemer*"], None,
                    (-3.55, 1.25, 1.35), (-2.45, 0.0, 0.25), 42),
    "kokpit": (HEP, ["sensor_taci*", "lidar*", "kamera*", "otonom_lamba*", "isik_korna*", "dzus*", "baglanti_*", "mentese*", "kilit*"], None,
               (-0.35, -2.25, 1.75), (-1.45, 0.0, 0.40), 38),
    "koltuk_kemer": (["koltuk*", "kemer*", "direksiyon*", "*pedal*", "gosterge*", "nextion*", "panel_butonu*"], [], None,
                     (-0.55, -1.75, 1.25), (-1.35, 0.0, 0.40), 45),
    "fren": (["fren_*", "*pedal*", "pedal_kutusu*", "park_freni*"], ["fren_diski*", "fren_hatlari_arka*"], [-200, 1200, -200, 600, -700, 700],
             (0.35, -1.05, 0.95), (-0.55, 0.0, 0.25), 45),
    "direksiyon": (["direksiyon*", "kremayer*", "rot_*"], [], None, (0.45, -1.35, 1.15), (-0.70, 0.0, 0.35), 45),
    "elektronik": (["semg4*", "joulemetre*", "aku*", "BMS*", "ADC*", "kablolar*", "motor_diferansiyel*", "P12_*", "B[0-9]*", "bolme_saci*"], [], None,
                   (-3.45, -1.25, 1.35), (-2.45, 0.0, 0.25), 45),
}

for ad, (dahil, haric, kutu, kloc, khed, lens) in SAHNELER.items():
    if SEC and ad not in SEC: continue
    sc, M = sahne_kur()
    s = sec(dahil, haric, kutu); yukle(s, M)
    kh = Vector(khed)
    isik("anahtar", kh + Vector((2.5, -3.0, 3.5)), kh, 1600, 3.0); isik("dolgu", kh + Vector((-3.5, 2.5, 2.0)), kh, 500, 4.0)
    isik("tepe", kh + Vector((0, 0, 5.0)), kh, 600, 5.0); isik("kenar", kh + Vector((-2.0, -3.5, 1.2)), kh, 350, 2.0)
    kamera(kloc, khed, lens)
    sc.render.filepath = str(OUT / f"{ad}.png"); bpy.ops.render.render(write_still=True); print("RENDER", ad, len(s), flush=True)
