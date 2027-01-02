"""V13 kendi alt takımımız: tek başına ve araçta (Cycles). cad run --with bpy --with numpy araclar/v13_alt_takim_render.py NPZ_KLASORU CIKTI_KLASORU sahne [...] [--hizli]
npz: T (export/vaccino_v13 tek STEP ağı). Salıncak kırmızı, porya mavi, kaliper altın."""
import sys, math, re, os, numpy as np, bpy; from mathutils import Vector
AR = [a for a in sys.argv[1:] if not a.startswith("--")]; KL, CK, SH = AR[0], AR[1], AR[2:]; HIZ = "--hizli" in sys.argv
B = lambda v: np.c_[-v[:, 0], v[:, 2], v[:, 1] + 164.0] / 1000
MZ = dict(sase=(.62, .67, .74, .9, .32), plaka=(.80, .36, .10, .45, .38), alu=(.72, .74, .77, 1, .36), celik=(.42, .44, .47, 1, .3), koyu=(.035, .037, .042, .4, .42), porya=(.30, .52, .82, .85, .3), kaucuk=(.018, .018, .019, 0, .8), jant=(.80, .81, .83, 1, .22),
          kirmizi=(.62, .03, .03, .2, .35), altin=(.86, .68, .32, 1, .25), kumas=(.03, .03, .034, 0, .85), kemer=(.55, .03, .04, 0, .7), elektronik=(.05, .08, .16, .3, .4), aku=(.08, .30, .45, .2, .4), motor=(.05, .055, .065, .7, .35), bakir=(.75, .10, .08, .3, .4),
          karbon=(.016, .017, .02, .35, .34), cam=(.004, .006, .009, 0, .04), led=(1, 1, 1, 0, .3), stop=(.8, .005, .005, 0, .1), amber=(1, .35, .01, 0, .2), surucu=(.55, .57, .6, 0, .75), kask=(.8, .8, .82, .1, .2), turuncu=(1, .3, .02, 0, .3), sac=(.60, .62, .65, 1, .5))
YY = dict(led=6.0, stop=2.0, amber=1.5, turuncu=2.0)
KU = [("salincak|toe_kolu", "kirmizi"), ("kaliper", "altin"), ("^SASE.(D-L|FLANS)", "plaka"), ("^SASE", "sase"), ("sac|bagaj_kabi", "sac"), ("^porya_civata|civata|somun|rotil|burc|kontra|pim|saplama|rulman|gobek|P[4-9]_", "celik"), ("^porya|disk_tas", "porya"), ("fren_diski", "celik"), ("kaliper", "kirmizi"), ("coilover_yay", "altin"), ("coilover|salincak|toe_kolu|^rot_|kremayer|direksiyon", "koyu"),
      ("lastik", "kaucuk"), ("jant|kollu", "jant"), ("hatlari|kablosu_arti|faz_kablosu", "bakir"), ("muhafazasi", "alu"), ("kablo", "motor"), ("motor_dif", "motor"), ("P1_|P3_", "alu"), ("^aku", "aku"), ("semg4|BMS|joule|ADC|nextion|lidar|kamera|sensor", "elektronik"), ("fren|pedal|park", "alu"), ("koltuk", "kumas"), ("kemer", "kemer"), ("gosterge", "koyu"), ("otonom", "turuncu"),
      ("^cam_|bagaj_paneli_cam", "cam"), ("Helmet", "kask"), ("^surucu", "surucu"), ("stop|isik_bandi|sinyal_pence", "stop"), ("sinyal", "amber"), ("altin|citasi", "altin"), ("far_.*insert", "led"), ("acil_durdurma_butonu", "stop"), ("ic_camurluk", "kaucuk"), ("^kabuk|difuzor|izgara|maske|hava|valans|kanatcik|plaka|yazi|kapi_kolu|silecek|far_", "karbon")]
def grup(a): return next((m for r, m in KU if re.search(r, a)), "alu")
def sahne():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render; r.engine = "CYCLES"; sc.cycles.samples = 16 if HIZ else 40; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 8; r.resolution_x, r.resolution_y = (900, 560) if HIZ else (1600, 960)
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.80, .83, .88, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .55; return sc
def malz(ad, alfa=1.0):
    n = f"{ad}_{alfa}"
    if n in bpy.data.materials: return bpy.data.materials[n]
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; c = MZ[ad]; b.inputs["Base Color"].default_value = (*c[:3], 1); b.inputs["Metallic"].default_value = c[3]; b.inputs["Roughness"].default_value = c[4]; b.inputs["Alpha"].default_value = alfa
    if ad in YY: b.inputs["Emission Color"].default_value = (*c[:3], 1); b.inputs["Emission Strength"].default_value = YY[ad]
    if ad in ("karbon", "cam", "kask"): b.inputs["Coat Weight"].default_value = .6
    return m
def yukle(dosya, alfa=1.0, atla=None, kutu=None):
    T = {}
    for f in dosya:
        z = np.load(f"{KL}/{f}.npz")
        for k in z.files:
            if not k.endswith("|v"): continue
            a = k[:-2]
            if atla and re.search(atla, a): continue
            v = z[k]; t = z[k[:-1] + "t"].astype(int)
            if kutu and not all(kutu[2 * i] <= (v[:, i].min() + v[:, i].max()) / 2 <= kutu[2 * i + 1] for i in range(3)): continue
            T.setdefault(grup(a), []).append((v, t))
    for g, L in T.items():
        n = np.cumsum([0] + [len(v) for v, _ in L]); V = B(np.vstack([v for v, _ in L])); F = np.vstack([t + o for (v, t), o in zip(L, n)])
        if g in ("karbon", "cam", "surucu", "kask"): q, i = np.unique(np.round(V, 5), axis=0, return_inverse=True); V, F = q, i.ravel()[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
        me = bpy.data.meshes.new(g); me.from_pydata(V.tolist(), [], F.tolist()); me.update(); o = bpy.data.objects.new(g, me); bpy.context.scene.collection.objects.link(o); me.materials.append(malz(g, alfa if g != "cam" or alfa < 1 else 1.0)); bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(32))
def isik(loc, hed, e, boy, c=(1, 1, 1)): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = boy; l.color = c; o = bpy.data.objects.new("l", l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(hed) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
DIS = r"^dzus|^baglanti|^mentese|^kilit|^sensor|^lidar|^kamera|^ayna|^otonom|^bagaj_mandal"
AT = "salincak|coilover|porya|rotil|^rot_|kremayer|direksiyon|disk|kaliper|gobek|rulman|saplama|bijon|somun|M8x20_kaliper|5_16|segman|kama_|GE10E|civata_(M10|M6|krem)|toe_|^P[4-9]|^P1[013]|motor_dif|jant|kollu|lastik|KM6"
YOK = rf"^(?!.*({AT}))"                                        # alt takım dışındaki her şey
TK = "lastik|^jant|kollu|M6_jant|KM6"
VW = {"1_alt_takim_on": ([(["T"], 1, YOK)], (2.0, -2.75, 1.75), (-1.38, 0, .33), 58, None), "2_alt_takim_arka": ([(["T"], 1, YOK)], (-4.75, 2.6, 1.8), (-1.62, 0, .28), 46, None),
      "3_on_kose": ([(["T"], 1, YOK + "|" + TK)], (.62, 1.45, .78), (-.44, .36, .30), 68, (150, 750, -200, 900, 60, 900)), "4_arka_kose": ([(["T"], 1, YOK + "|" + TK)], (-3.45, 1.5, .85), (-2.47, .36, .30), 64, (2100, 2900, -200, 900, -120, 900)),
      "5_aracta_on": ([(["T"], 1, None)], (1.75, -2.75, 1.75), (-1.38, 0, .36), 42, None), "6_aracta_arka": ([(["T"], 1, None)], (-4.75, 2.55, 1.75), (-1.5, 0, .36), 42, None),
      "7_aracta_on_kose": ([(["T"], 1, TK)], (.75, 1.65, .85), (-.47, .33, .27), 42, None), "8_aracta_arka_kose": ([(["T"], 1, TK + "|koltuk|kemer|bagaj|bolme_saci")], (-3.75, 1.5, 1.15), (-2.45, .08, .28), 42, None),
      "9_aracta_ustten": ([(["T"], 1, "koltuk|kemer|taban_saci|bagaj|bolme_saci|SASE.UST|gosterge|nextion|panel")], (-1.4, -.001, 6.2), (-1.4, 0, 0), 62, None)}
VW |= {"27_kabuksuz_koyu": ([(["T"], 1, None)], (1.9, -3.0, 1.35), (-1.42, 0, .50), 44, None), "27_kabuksuz": ([(["T"], 1, None)], (1.75, -2.75, 1.75), (-1.38, 0, .42), 42, None),
       "27_on_kose": ([(["T"], 1, YOK + "|" + TK)], (.62, 1.45, .78), (-.44, .36, .30), 66, (150, 750, -200, 900, 60, 900)), "27_arka_tahrik": ([(["T"], 1, TK + "|koltuk|kemer|bagaj|bolme_saci")], (-3.75, 1.5, 1.15), (-2.45, .08, .28), 42, None),
       "27_porya": ([(["T"], 1, r"^(?!(porya|SASE D-L_braket|kaliper|fren_diski|rulman|segman|gobek|disk_tas|KM6|saplama|civata_kaliper))")], (.10, 1.50, .50), (-.475, .52, .285), 62, (150, 750, -200, 900, 60, 900))}
os.makedirs(CK, exist_ok=True)
for ad in SH:
    D, kam, hed, lens, kt = VW[ad]; sc = sahne()
    for f, al, at in D: yukle(f, al, at, kt)
    bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, -.002)); z = bpy.context.active_object; m = bpy.data.materials.new("zemin"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (.60, .62, .65, 1); b.inputs["Roughness"].default_value = .32; z.data.materials.append(m)
    KY = ad.endswith("koyu")
    if KY: b.inputs["Base Color"].default_value = (.012, .012, .014, 1); b.inputs["Roughness"].default_value = .22; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (.01, .011, .013, 1)
    h = Vector(hed); isik(h + Vector((2.5, -3.2, 3.8)), h, 420, 3.5); isik(h + Vector((-3.5, 3.0, 2.6)), h, 260, 4); isik(h + Vector((0, 0, 4.5)), h, 220, 5)
    c = bpy.data.cameras.new("c"); c.lens = lens; o = bpy.data.objects.new("c", c); sc.collection.objects.link(o); o.location = kam; o.rotation_euler = (h - Vector(kam)).to_track_quat("-Z", "Y").to_euler(); sc.camera = o; sc.render.filepath = f"{CK}/{ad}.png"; bpy.ops.render.render(write_still=True); print("RENDER", ad, flush=True)
