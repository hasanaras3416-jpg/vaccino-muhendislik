"""Porya Rev H + arka salıncak uçları (ön düzeni: GE 10 E salıncakta) → sol/sağ üçgen ağ, araç koordinatı. cad run araclar/porya_montaj_mesh.py CIKTI.npz
Arka salıncaklar STEP: out/v13/porya/arka_{alt,ust}_salincak_revH.step"""
import sys, json, numpy as np, build123d as bd; sys.path[:0] = ["src"]
import porya_revh as P, suspansiyon_cad as SC
SC.D = json.load(open("out/susp_kinematik_v5.json")); h = {k: np.array(v, float) for k, v in SC.D["arka"]["hardpoint"].items()}; Kq = P.eksen("arka"); O = {}
def ekle(ad, s):
    for sg, y in ((1, "sol"), (-1, "sag")):
        v, t = s.tessellate(0.05, 0.2); v = np.array([[q.X, q.Y, q.Z] for q in v], np.float32) * [1, 1, sg]; t = np.array(t, np.uint32); O[f"{ad}_{y}|v"] = v.astype(np.float32); O[f"{ad}_{y}|t"] = t if sg > 0 else t[:, ::-1]
for ad in ("on", "arka"):
    L = bd.Location(tuple(P.nokta(ad)["o"]))
    for a, s in (("porya_govde", P.govde(ad)), ("porya_ust_catal", P.yerlestir(P.ust_catal(), ad, "UBJ")), ("porya_alt_catal", P.yerlestir(P.alt_catal(), ad, "LBJ"))): ekle(f"{a}_{ad}", s.moved(L))
    for J, C in (("UBJ", P.CIV_U), ("LBJ", P.CIV_L)):                                    # M8 başlar + pul (tekere bakan yüz): ISO 4762 Ø13×8, pul 1,6
        z = -2.0 if J == "UBJ" else 22.0; g = None
        for u, t in C: x, y = P.govde_nokta(ad, J, u, t); q = P.Cz(x, y, 6.5, z, z + 9.6); ekle(f"porya_civata_{J}_{ad}_{u:.0f}_{t:.0f}", q.moved(L))
BOYUN = 7.5
def uc(s, J, ref, r):
    s = s - bd.Solid.make_sphere(32.0).moved(bd.Location(tuple(J)))
    for p in ref: v = (p - J) / np.linalg.norm(p - J); s = s + SC.cyl(J + v * 11.5, J + v * 40, BOYUN)      # Ø15 boyun: fren diskine yer (Ø18 ile ±25'te 0,3 mm kalıyordu)
    s = s + SC.cyl(J - Kq * 10, J + Kq * 10, 13.5); return s - SC.cyl(J - Kq * 20, J + Kq * 20, 9.5)
for q in SC.corner("arka", 1, teker=False):
    if q.label.startswith(("alt_salincak", "ust_salincak")):
        al = q.label.startswith("alt"); J = h["LBJ" if al else "UBJ"]; s = uc(q, J, (h["LF"], h["LR"]) if al else (h["UF"], h["UR"]), 9.0 if al else 8.0)
        so = sorted(s.solids(), key=lambda x: -x.volume); print(q.label, "katı", len(so), [round(x.volume) for x in so], so[0].is_valid); ekle(q.label[:-4], so[0]); bd.export_step(so[0], f"out/v13/porya/arka_{'alt' if al else 'ust'}_salincak_revH.step")
for J, n in (("LBJ", "alt"), ("UBJ", "ust")):
    J = h[J]; cyl = SC.cyl; k = bd.Solid.make_sphere(8.0).moved(bd.Location(tuple(J)))
    ekle(f"rotil_GE10E_dis_bilezik_{n}_arka", cyl(J - Kq * 3, J + Kq * 3, 9.5) - k); ekle(f"rotil_GE10E_ic_bilezik_{n}_arka", (k & cyl(J - Kq * 4.5, J + Kq * 4.5, 20)) - cyl(J - Kq * 6, J + Kq * 6, 5.0))
    for sg in (1, -1): ekle(f"rotil_ara_burc_{n}_arka_{sg}", cyl(*sorted([J + Kq * sg * 4.5, J + Kq * sg * 14], key=lambda p: p[1]), 7, 5.1))
    ekle(f"rotil_civata_M10_rotil_{n}_arka", cyl(J - Kq * 26.4, J + Kq * 32, 5.0) + cyl(J - Kq * 26.4, J - Kq * 20, 8.0) + cyl(J + Kq * 20, J + Kq * 30, 8.0))
np.savez(sys.argv[1], **O); print(len(O) // 2)
