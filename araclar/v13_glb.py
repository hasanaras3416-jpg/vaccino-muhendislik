"""npz ağları → renkli GLB (metre, araç x,y,z). python3 araclar/v13_glb.py KLASOR sase.npz cikti.glb"""
import sys, glob, numpy as np, trimesh, re
KL, SA, O = sys.argv[1:4]; sc = trimesh.Scene()
TASI = [(("fren_ana_sil", "fren_mc2", "fren_motorlu", "fren_pedal", "fren_itme", "fren_mekik", "fren_oransal", "gaz_pedal", "park_freni"), (0, 10, 0)), (("aku_",), (0, 15, 0))]
ATLA = ("salincak_kulagi", "amortisor_ust_braketi", "kremayer_braketi", "toe_kulagi", "P2_kulak", "montaj_braketi", "bolme_saci", "taban_saci", "bagaj", "kablolar", "fren_hatlari", "P12_", "kapi", "panel", "ADC", "BMS", "joule", "semg4", "isik")
SUR = len(sys.argv) > 4
R = [("lastik", (22, 22, 24)), ("jant|kollu|fren_diski", (120, 124, 130)), ("coilover_yay", (205, 40, 35)), ("coilover|kaliper", (225, 185, 40)), ("salincak|toe_kolu|^rot", (40, 44, 52)), ("porya|gobek|disk_tas|rulman", (180, 184, 190)), ("aku_", (70, 120, 90)), ("^fren|pedal", (150, 155, 165)), (".", (70, 95, 140))]
def ekle(f, sase):
    z = np.load(f)
    for k in z.files:
        if not k.endswith("|v"): continue
        a = k[:-2]; v = z[k].astype(float)
        if sase: c = (240, 115, 30) if a.startswith(("plk", "kremayer")) else ((150, 185, 225) if any(q in a for q in BUYUK) else (215, 219, 226))
        else:
            if a.startswith(ATLA): continue
            c = next(c for r, c in R if re.search(r, a)); v = v + next((np.array(d) for o, d in TASI if a.startswith(o)), 0)
        if not sase and v[:, 1].min() > 400 and not a.startswith("direksiyon"): continue
        m = trimesh.Trimesh(v / 1000, z[a + "|t"], process=False); m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(baseColorFactor=[*c, 255], metallicFactor=.1, roughnessFactor=.6)); sc.add_geometry(m, node_name=a, geom_name=a)
BUYUK = ("cerceve", "kabin_X", "_pivot", "enine_x1150", "yan_kiris", "on_ust_ray_s")
ekle(SA, True)
if SUR:                                                  # 4. argüman: ek klasör (ust.npz, surucu.npz)
    import os
    for f, c in (("ust.npz", (235, 190, 60)), ("surucu.npz", (90, 110, 135)), ("kabuk.npz", (58, 60, 66))):
        if not os.path.exists(f"{sys.argv[4]}/{f}"): continue
        z = np.load(f"{sys.argv[4]}/{f}")
        for k in z.files:
            if k.endswith("|v"):
                m = trimesh.Trimesh(z[k].astype(float) / 1000, z[k[:-1] + "t"], vertex_normals=z[k[:-1] + "n"] if k[:-1] + "n" in z.files else None, process=False); m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(baseColorFactor=[*c, 255], metallicFactor=.1, roughnessFactor=.6)); sc.add_geometry(m, node_name=k[:-2], geom_name=k[:-2])
if os.environ.get("KABUK") if SUR else False:             # KABUK=<alfa 0–255>: kabuk saydamlığı
    for a, m in sc.geometry.items():
        if a.startswith("kabuk"): m.visual.material.baseColorFactor = [58, 60, 66, int(os.environ["KABUK"])]; m.visual.material.alphaMode = "BLEND" if int(os.environ["KABUK"]) < 255 else "OPAQUE"; m.visual.material.doubleSided = True; m.visual.material.roughnessFactor = .3
[ekle(f, False) for f in sorted(glob.glob(KL + "/m_01*.npz"))]; sc.export(O); print(O, len(sc.geometry))
