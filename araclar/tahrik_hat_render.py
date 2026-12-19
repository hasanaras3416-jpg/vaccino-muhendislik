"""Arka tahrik hattı CAD görüntüleri (Blender/Cycles + PIL etiketleri) — 19 Ara 2026.
Girdi: araclar/tahrik_hat_model.py'nin klasörü (STL + parcalar.json). Çıktı: KLASOR_CIKIS/tahrik_hat_*.png
Çalıştır (bpy olan python): python3 araclar/tahrik_hat_render.py GIRDI CIKIS"""
import sys, json, math
from pathlib import Path
import bpy
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
from PIL import Image, ImageDraw, ImageFont

D, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
L = json.loads((D / "parcalar.json").read_text())
M = Matrix(((-1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1))) @ Matrix.Scale(0.001, 4)   # araç (x,y,z) mm → Blender (−x, z, y) m
def B(p): return M @ Vector(p)
RENK = {"motor": (0.55, 0.58, 0.62), "asma": (0.75, 0.78, 0.82), "P4": (0.35, 0.33, 0.3), "P5": (0.2, 0.3, 0.45), "P6": (0.5, 0.47, 0.45),
        "P7": (0.68, 0.64, 0.6), "P8": (0.35, 0.33, 0.3), "P9": (0.1, 0.1, 0.12), "P13": (0.9, 0.75, 0.2), "porya": (0.55, 0.6, 0.68),
        "rulman": (0.4, 0.42, 0.45), "gobek": (0.28, 0.33, 0.4), "disk_t": (0.45, 0.5, 0.58), "disk_a": (0.8, 0.8, 0.82), "kaliper": (0.85, 0.2, 0.2),
        "kollu": (0.6, 0.62, 0.66)}
def renk(ad):
    for k, v in RENK.items():
        if ad.startswith(k): return v
    return (0.6, 0.6, 0.6)

def sahne(kesit):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = False; sc.view_settings.view_transform = "Standard"
    sc.render.resolution_x, sc.render.resolution_y = 2000, 1250
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.9
    for rot, en in (((0.9, 0.2, 0.6), 3.0), ((0.4, -0.9, -1.0), 1.5)):
        l = bpy.data.lights.new("s", "SUN"); l.energy = en; o = bpy.data.objects.new("s", l); o.rotation_euler = rot; sc.collection.objects.link(o)
    obs = {}
    for p in L:
        ad = p["ad"]; f = D / (f"{ad}__kesit.stl" if kesit else f"{ad}.stl")
        if not f.exists(): continue
        bpy.ops.wm.stl_import(filepath=str(f)); o = bpy.context.selected_objects[0]
        o.data.transform(M); o.data.update()
        m = bpy.data.materials.new(ad); m.use_nodes = True; bs = m.node_tree.nodes["Principled BSDF"]
        bs.inputs["Base Color"].default_value = (*renk(ad), 1); bs.inputs["Roughness"].default_value = 0.45; bs.inputs["Metallic"].default_value = 0.3
        o.data.materials.append(m); obs[ad] = o
    return sc, obs

def kamera(sc, konum, hedef, ortho=None, lens=60):
    c = bpy.data.cameras.new("k"); o = bpy.data.objects.new("k", c); sc.collection.objects.link(o); sc.camera = o
    o.location = konum; d = Vector(hedef) - Vector(konum); o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    if ortho: c.type = "ORTHO"; c.ortho_scale = ortho
    else: c.lens = lens
    c.clip_end = 50; return o

def etiketle(png, sc, cam, noktalar, baslik):
    im = Image.open(png).convert("RGB"); W, H = im.size; dr = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26); fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    pts = []
    for et, p in noktalar:
        v = world_to_camera_view(sc, cam, B(p)); pts.append((et, v.x * W, (1 - v.y) * H))
    pts.sort(key=lambda t: t[1])
    satir = {}                                            # (taraf, sıra) → dolu x aralıkları
    for et, x, y in pts:
        w = dr.textlength(et, font=f) + 8; tx = min(max(x - 10, 10), W - 10 - w)
        tercih = [("u", k) for k in range(5)] + [("a", k) for k in range(5)]
        if y > H / 2: tercih = tercih[5:] + tercih[:5]
        for key in tercih:
            if all(tx + w < a or tx > b for a, b in satir.get(key, [])): break
        satir.setdefault(key, []).append((tx - 6, tx + w + 6))
        ust = key[0] == "u"; ty = 80 + 44 * key[1] if ust else H - 100 - 44 * key[1]
        dr.line([(x, y), (x, ty + (30 if ust else 0))], fill=(40, 40, 40), width=2); dr.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(200, 30, 30))
        dr.rectangle([tx - 4, ty - 2, tx + w - 4, ty + 30], fill=(255, 255, 255), outline=(120, 120, 120))
        dr.text((tx, ty), et, fill=(10, 10, 10), font=f)
    dr.text((24, 18), baslik, fill=(20, 40, 80), font=fb)
    dr.text((24, H - 40), "VACCİNO V12 · arka tahrik hattı, sol (sağ ayna) · kabuk, teker ve lastik gizli · 19.12.2026", fill=(90, 90, 90), font=f)
    im.save(png)

def anchor(p, kesit=False):
    a, b = p["min"], p["max"]; c = p["merkez"]
    if kesit:                                             # kesit düzleminde (y = aks), parçanın ön (−x) yarıçapının %60'ı
        r = (b[0] - a[0]) / 2; return [2475.0 - 0.6 * r, 115.0, c[2]]
    return [c[0], b[1], c[2]] if p["ad"].startswith(("P6", "P4", "P7", "P8")) else c

def ciz(ad, kesit, konum, hedef, ortho=None, lens=60, baslik="", sec=None, dondur=0.0):
    sc, obs = sahne(kesit); cam = kamera(sc, B(konum), B(hedef), ortho, lens)
    if dondur: cam.rotation_euler.rotate_axis("Z", math.radians(dondur)); bpy.context.view_layer.update()
    png = OUT / f"tahrik_hat_{ad}.png"; sc.render.filepath = str(png); bpy.ops.render.render(write_still=True)
    nok = [(p["etiket"], anchor(p, kesit)) for p in L if (sec is None or p["ad"] in sec) and p["ad"] in obs]
    etiketle(str(png), sc, cam, nok, baslik); print("yazıldı", png)

H = [2475.0, 115.0, 300.0]
ANA = None
ciz("1_izometrik", False, [3300.0, 700.0, 1150.0], H, lens=55, baslik="Arka tahrik hattı — motor çıkışından göbek flanşına (izometrik, arkadan)")
ciz("2_arkadan", False, [3600.0, 115.0, 300.0], H, ortho=0.95, baslik="Arkadan görünüş (aks ekseni yatay, teker solda)")
ciz("3_ustten", False, [2475.0, 1500.0, 300.0], H, ortho=0.95, baslik="Üstten görünüş", dondur=90)
ciz("4_kesit_ustten", True, [2475.0, 1500.0, 330.0], [2475.0, 115.0, 330.0], ortho=0.85,
    baslik="Kesit (aks ekseni düzlemi, üstten): mil, kama, pimler, rulman, disk taşıyıcı ve flanş", dondur=90)
ciz("5_kesit_kose", True, [2475.0, 1500.0, 500.0], [2475.0, 115.0, 500.0], ortho=0.33,
    baslik="Köşe kesiti: fren torku yolu disk → taşıyıcı → 3×Ø6 pim → P8 yaka → kama → flanş → teker",
    sec=["P5_kardan_dis_sol", "P8_dis_saplama_sol", "P9_tacli_somun_M20x1.5_sol", "P13_pim_D6x14_x3_sol", "porya_arka", "rulman_arka", "gobek_flansi_arka",
         "disk_tasiyici_arka", "disk_arka", "kaliper_arka", "kollu_merkez_arka"], dondur=90)
