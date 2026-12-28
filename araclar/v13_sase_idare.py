"""İdare sunumu için şase görselleri. cad run --with bpy --with numpy araclar/v13_sase_idare.py NPZ_KLASORU CIKTI_KLASORU; ardından araclar/v13_sase_idare_etiket.py"""
import sys, json
src = open("araclar/v13_render.py").read(); exec(src[:src.index("DIS = r")])
MZ.update(alt=(.10, .22, .42, .75, .33), ust=(.66, .69, .73, 1, .27), kulak=(.88, .36, .06, .35, .38))
KU[:0] = [("^SASE UST", "ust"), ("^SASE (D-L|FLANS)", "kulak"), ("^SASE", "alt")]
def W2C(sc, o, v):                                        # perspektif izdüşüm (36 mm sensör, 16:9) → 0–1
    q = o.matrix_world.inverted() @ v; k = o.data.lens / 36.0; return type("P", (), dict(x=.5 + k * q.x / -q.z, y=.5 + k * q.y / -q.z * 16 / 9))
os.makedirs(CK, exist_ok=True); PIX = {}
NOK = dict(ust=(1650, 890, 210), kapi=(1650, 330, 497), alt=(1500, 0, 505), on=(395, 246, 282), motor=(2475, 216, 97), arka=(2565, 246, 282), direk=(262, 105, 133), kanca=(-50, -28, 0), halka=(2150, 540, 505))
for ad, kam, hed, lens in (("capraz", (1.55, 2.95, 1.75), (-1.40, 0, .42), 46), ("yan", (-1.3725, 7.5, .56), (-1.3725, 0, .56), 82)):
    sc = sahne(); sc.cycles.samples = 48; sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; yukle("A", 1.0, "^(?!SASE)")
    bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, .13 if ad == "yan" else .128)); z = bpy.context.active_object; m = bpy.data.materials.new("zemin"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (.74, .76, .79, 1); b.inputs["Roughness"].default_value = .4; z.data.materials.append(m)
    h = Vector(hed); isik(h + Vector((2.5, 3.2, 3.8)), h, 420, 3.5); isik(h + Vector((-3.5, 3.0, 2.6)), h, 260, 4); isik(h + Vector((0, 0, 4.5)), h, 240, 5)
    c = bpy.data.cameras.new("c"); c.lens = lens; o = bpy.data.objects.new("c", c); sc.collection.objects.link(o); o.location = kam; o.rotation_euler = (h - Vector(kam)).to_track_quat("-Z", "Y").to_euler(); sc.camera = o; bpy.context.view_layer.update()
    N = dict(NOK) if ad == "capraz" else dict(x0=(-15, -25, 265), x1=(2815, -25, 265), y0=(2165, -25, 490), y1=(2000, 907, 250))
    PIX[ad] = {k: [round(float(q.x) * 1920), round(float(1 - q.y) * 1080)] for k, v in N.items() for q in [W2C(sc, o, Vector(B(np.array([v], float))[0]))]}
    sc.render.filepath = f"{CK}/sase_{ad}.png"; bpy.ops.render.render(write_still=True); print("RENDER", ad, flush=True)
json.dump(PIX, open(f"{CK}/pix.json", "w")); print(PIX)
