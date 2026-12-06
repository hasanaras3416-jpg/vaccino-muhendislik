"""Rot ↔ jant/lastik, gerçek katı geometriyle: kremayer ±48 mm (tam kilit, animasyondaki strok) × teker −25/0/+20 mm.
Pozlar src/animasyon.kose_poz (kinematik çözücü)."""
import sys, json, numpy as np
sys.path.insert(0, "src")
import build123d as bd
import animasyon as A, suspansiyon_cad as SC, gobek as GB
def tasi(sh, M, c):
    U, _, Vt = np.linalg.svd(M); M = U @ Vt
    return sh.moved(bd.Location(bd.Plane(origin=tuple(c), x_dir=tuple(M[:, 0]), z_dir=tuple(M[:, 2]))))
parts = {p.label: p for p in SC.corner("on", 1, teker=False)}
rot = [v for k, v in parts.items() if k.startswith("rot")][0]
jant, lastik, kollu = GB.jant("on"), GB.lastik("on"), GB.kollu_merkez("on")
sonuc = []
for rack in (-48.0, 0.0, 48.0):
    for dy in (-25.0, 0.0, 20.0):
        P = A.kose_poz("on", dy, rack, 0.0)
        r_ = tasi(rot, *P["rot"]); don = [tasi(s, *P["don"]) for s in (jant, lastik, kollu)]
        mind = min(r_.distance_to(s) for s in don)
        sonuc.append(dict(kremayer=rack, teker=dy, rot_teker_min_mm=round(float(mind), 1)))
        print(sonuc[-1])
json.dump(sonuc, open("out/rot_teker_kontrol.json", "w"), indent=1)
