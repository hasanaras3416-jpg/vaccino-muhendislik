"""CNC / torna paketi: her parça ayrı STEP (yerel koordinat), tek katı + hacim geri okuma denetimi.
cad run araclar/v13_cnc_paket.py  → export/v13_RevD/3_CNC"""
import build123d as bd, sys, os, json, shutil; sys.path.insert(0, "src")
D = "export/v13_RevD/3_CNC"; [os.makedirs(f"{D}/{x}", exist_ok=True) for x in ("STEP", "CIZIM")]
import gobek_cnc as C, tahrik_parca as T, rot_adaptor as RA
def sag(s): return s.mirror(bd.Plane.XY)
AL, CE = "EN AW-7075-T651", "42CrMo4 +QT 28–34 HRC"
import porya_revh as PH
L = [("PO-HF_porya_govde_on_sol", lambda: PH.govde("on"), AL, 1), ("PO-HF_porya_govde_on_SAG", lambda: sag(PH.govde("on")), AL, 1), ("PO-HR_porya_govde_arka_sol", lambda: PH.govde("arka"), AL, 1), ("PO-HR_porya_govde_arka_SAG", lambda: sag(PH.govde("arka")), AL, 1),
     ("PO-HU_ust_catal", PH.ust_catal, AL, 4), ("PO-HA_alt_catal", PH.alt_catal, AL, 4),
     ("FL-F_gobek_flansi_on", lambda: C.flans("on"), CE, 2), ("FL-R_gobek_flansi_arka", lambda: C.flans("arka"), CE, 2), ("KM_kollu_merkez", C.kollu, AL, 4),
     ("DT-F_disk_tasiyici_on", lambda: C.tasiyici("on"), CE, 2), ("DT-R_disk_tasiyici_arka", lambda: C.tasiyici("arka"), "EN AW-7075-T6511", 2),
     ("P4_ic_saplama", T.p4, CE, 2), ("P6_kayar_ara_mil", T.p6, CE, 2), ("P7_kayar_kovan", T.p7, CE, 2), ("P8_dis_saplama", T.p8, CE, 2), ("410_rot_ic_adaptor", RA.adaptor, CE, 2)]
R = []
for ad, fn, m, n in L:
    s = fn(); k = [x for x in s.solids()]; assert len(k) == 1, (ad, len(k)); s = bd.Solid(k[0].wrapped); s.label = ad; assert s.is_valid, ad
    f = f"{D}/STEP/{ad}_{n}ADET.step"; bd.export_step(s, f); b = bd.import_step(f); assert len(b.solids()) == 1 and abs(b.volume - s.volume) / s.volume < 1e-4, ad
    q = s.bounding_box().size; R.append(dict(parca=ad, malzeme=m, adet=n, zarf=[round(v, 1) for v in q], kg=round(s.volume * (2.81e-6 if m.startswith("EN") else 7.85e-6), 3), dosya=os.path.basename(f))); print(R[-1], flush=True)
json.dump(R, open(f"{D}/liste.json", "w"), ensure_ascii=False, indent=1)
