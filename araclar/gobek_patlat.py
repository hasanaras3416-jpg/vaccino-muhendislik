"""Göbek patlatılmış görünüm + montaj adımları (Cycles). cad run --with bpy --with numpy araclar/gobek_patlat.py AG_KLASORU CIKTI_KLASORU on|arka|adim_on [--hizli]"""
import sys, json
src = open("araclar/v13_render.py").read(); exec(src[:src.index("DIS = r")]); NE = SH[0]; ad = "arka" if NE == "arka" else "on"
MZ.update(por=(.20, .42, .72, .7, .3), flans=(.34, .36, .40, 1, .28), tas=(.20, .55, .30, .6, .32), kol=(.74, .75, .78, 1, .25), rul=(.86, .66, .20, 1, .22), civ=(.88, .30, .05, .5, .35), dsk=(.55, .57, .60, 1, .25), sap=(.50, .22, .55, .6, .32))
GR = dict(porya="por", gobek_flansi="flans", disk_tasiyici="tas", rulman_DAC35720033="rul", KM6="civ", kama="civ", segman="civ", saplama="civ", bijon="civ", disk_civata="civ", disk_somun="civ", kaliper_civata="civ", fren_diski="dsk", kaliper_PS1="kirmizi", kollu_merkez="kol", jant="jant", lastik="kaucuk", civata_M6_jant="civ", P8="sap", P9="civ", P13="civ")
# hedef merkez konumları (dingil boyunca, mm; − içeri, + tekere doğru) ve yana kaydırma (araç x, y)
HD = dict(KM6=(-640, 0, 0), disk_somun=(-580, 0, 0), disk_tasiyici=(-510, 0, 0), kama=(-450, 0, 40), fren_diski=(-390, 0, 0), disk_civata=(-335, 0, 0), kaliper_PS1=(-255, 0, 0), porya=(-150, 0, 0), kaliper_civata=(-60, 0, 0), rulman_DAC35720033=(-20, 0, 0), segman=(45, 0, 0), saplama=(105, 0, 0), gobek_flansi=(195, 0, 0), kollu_merkez=(350, 0, 0), bijon=(425, 0, 0), jant=(610, 0, 0), lastik=(610, 0, 0), civata_M6_jant=(610, 0, 0))
if ad == "arka": HD.update(P8=(-690, 0, 0), P13=(-590, 0, 0), P9=(735, 0, 0), disk_somun=(-560, 0, 0)); HD.pop("KM6"); HD.pop("kama")
z = np.load(f"{KL}/G_{ad}.npz"); X0 = 475.0 if ad == "on" else 2475.0; P = {}
for k in z.files:
    if k.endswith("|v"): P.setdefault(k.split("|")[0], []).append((z[k], z[k[:-1] + "t"].astype(int)))
def koy(g, kay, gizle=()):
    for v, t in P[g]:
        if kay is not None: v = v + kay
        me = bpy.data.meshes.new(g); me.from_pydata(B(v).tolist(), [], t.tolist()); me.update(); o = bpy.data.objects.new(g, me); bpy.context.scene.collection.objects.link(o); me.materials.append(malz(GR[g])); bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(30))
def merkez(g): v = np.vstack([v for v, _ in P[g]]); return (v.min(0) + v.max(0)) / 2
def ortam(kam, hed, lens, rx, ry, zem):
    sc = bpy.context.scene; sc.cycles.samples = 14 if HIZ else 48; sc.render.resolution_x, sc.render.resolution_y = (rx // 2, ry // 2) if HIZ else (rx, ry); h = Vector(hed)
    bpy.ops.mesh.primitive_plane_add(size=400, location=(h.x, h.y, zem)); q = bpy.context.active_object; m = bpy.data.materials.new("z"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (.80, .82, .85, 1); b.inputs["Roughness"].default_value = .5; q.data.materials.append(m)
    isik(h + Vector((2.0, 1.6, 2.4)), h, 130, 2.0); isik(h + Vector((1.6, -2.0, 1.4)), h, 70, 2.0); isik(h + Vector((-1.5, 0, 2.2)), h, 60, 2.5)
    c = bpy.data.cameras.new("c"); c.lens = lens; o = bpy.data.objects.new("c", c); sc.collection.objects.link(o); o.location = kam; o.rotation_euler = (h - Vector(kam)).to_track_quat("-Z", "Y").to_euler(); sc.camera = o; bpy.context.view_layer.update(); return sc, o
def iz(o, v, rx, ry): q = o.matrix_world.inverted() @ Vector(B(np.array([v], float))[0]); k = o.data.lens / 36; return [round((.5 + k * q.x / -q.z) * rx), round((.5 - k * q.y / -q.z * rx / ry) * ry)]
os.makedirs(CK, exist_ok=True)
if NE in ("on", "arka"):
    sahne(); N = {}; Z0 = 540.0
    for g in P:
        c = merkez(g); t = HD[g]; kay = np.array([t[1], t[2], Z0 + t[0] - c[2]]); koy(g, kay); v = np.vstack([v for v, _ in P[g]]) + kay; N[g] = [v.min(0).tolist(), v.max(0).tolist()]
    h = B(np.array([[X0, 115, Z0 + (10 if ad == "on" else 35)]]))[0]; sc, o = ortam((h[0] + 2.75, h[1] + 1.25, h[2] + .75), h, 75 if ad == "on" else 66, 2400, 1200, -.02 + (115 - 279 + 164) / 1000 - .06)
    json.dump({g: dict(ust=iz(o, [(a[0] + b[0]) / 2, b[1], (a[2] + b[2]) / 2], 2400, 1200), alt=iz(o, [(a[0] + b[0]) / 2, a[1], (a[2] + b[2]) / 2], 2400, 1200), orta=iz(o, [(p + q) / 2 for p, q in zip(a, b)], 2400, 1200)) for g, (a, b) in N.items()}, open(f"{CK}/patlat_{ad}.json", "w")); sc.render.filepath = f"{CK}/patlat_{ad}.png"; bpy.ops.render.render(write_still=True); print("RENDER", ad)
else:
    AD = [("rulman_DAC35720033", "segman"), ("gobek_flansi", "saplama"), ("disk_tasiyici", "fren_diski", "disk_civata", "disk_somun", "kama"), ("KM6",), ("kaliper_PS1", "kaliper_civata"), ("kollu_merkez", "jant", "lastik", "civata_M6_jant", "bijon")]
    YON = [1, 1, -1, -1, 0, 1]; UZ = [120, 170, 150, 110, 130, 230]
    for i, yeni in enumerate(AD):
        sahne(); koy("porya", None)
        for e in AD[:i]: [koy(g, None) for g in e]
        for j, g in enumerate(yeni):
            d = np.array([0, 0, YON[i] * UZ[i]], float)
            if g == "segman": d *= 1.6
            if g == "saplama": d = np.array([0, 0, 170.0])
            if g == "kama": d = np.array([0, 40.0, -75])
            if g == "kaliper_PS1": d = np.array([130.0, 0, 0])
            if g == "kaliper_civata": d = np.array([0, 0, 90.0])
            if g == "bijon": d = np.array([0, 0, 330.0])
            koy(g, d)
        ic = YON[i] < 0; h = B(np.array([[X0, 125, 540 + (-45 if ic else (60 if i < 5 else 110))]]))[0]; s = -1 if ic else 1; u = 1.0 if i < 5 else 1.75
        sc, o = ortam((h[0] + .95 * u, h[1] + s * .95 * u, h[2] + .42 * u), h, 84 if i < 5 else 82, 900, 640, -.08); sc.render.filepath = f"{CK}/adim_{i + 1}.png"; bpy.ops.render.render(write_still=True); print("RENDER adım", i + 1, flush=True)
