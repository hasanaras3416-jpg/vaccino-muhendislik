"""Direksiyon × süspansiyon kontrolü (ön sol köşe; sağ simetrik): kremayer −48/0/+48 mm × yaylanma −25/0/+20 mm.
Her durumda dönen/dönen olmayan köşe parçaları (teker, jant, porya, kaliper) ile salıncaklar, coilover, rot, kulaklar,
şase boruları ve kremayer arasındaki en küçük mesafe; ayrıca teker dönüş açısı ve bump steer (toe değişimi).
Çalıştır: cad run src/direksiyon_kontrol.py → out/direksiyon_kontrol.json"""
import sys, json
import numpy as np
sys.path.insert(0, "src")
import build123d as bd
import animasyon as A, suspansiyon_cad as SC, sase_konfig, gobek as GB

def yerlestir(s, M, c):
    U_, _, V_ = np.linalg.svd(M); M = U_ @ V_
    return s.moved(bd.Location(bd.Plane(origin=tuple(c), x_dir=tuple(M[:, 0]), z_dir=tuple(M[:, 2]))))

ad = "on"; h = A.H[ad]
c = SC.corner(ad, 1, teker=False); L = {x.label: x for x in c}
_, yay, gov, mil = SC.coilover(h["SH_U"], h["SH_L"], ayri=True)
grup = {"alt": [L["alt_salincak_on_sol"]], "ust": [L["ust_salincak_on_sol"]], "rot": [L["rot_on_sol"]],
        "yay_govde": [gov, yay], "yay_mil": [mil],
        "dik": [GB.porya(ad), GB.kaliper(ad)], "don": [GB.jant(ad), GB.lastik(ad)]}
sabit = [x for x in c if x.label.startswith(("salincak_kulagi", "amortisor_ust", "civata_M10x70", "civata_M12x80", "salincak_burcu", "civata_M10x50_amortisor_ust"))]
sabit += [t for t in sase_konfig.kur(True).children if t.bounding_box().min.X < 700 and t.bounding_box().max.X > 250 and t.bounding_box().max.Z > 200]
kr = SC.kremayer()
CIFT = [("don", "alt"), ("don", "ust"), ("don", "rot"), ("don", "yay_govde"), ("don", "yay_mil"), ("don", "sabit"),
        ("dik", "yay_govde"), ("rot", "alt"), ("rot", "yay_mil"), ("rot", "sabit")]
sonuc = []
def teker_ekseni(P):
    M, _ = P["don"]; return M @ np.array([0, 0, 1.0])
def durum(args):
    rack, dy = args
    P = A.kose_poz(ad, dy, rack, 0.0)
    G = {k: [yerlestir(s_, *P[k]) for s_ in v] for k, v in grup.items()}
    G["sabit"] = sabit
    enkucuk = {}
    for a_, b_ in CIFT:
        d = 1e9
        for x in G[a_]:
            bx = x.bounding_box()
            for y in G[b_]:
                by = y.bounding_box()
                gap = max(bx.min.X - by.max.X, by.min.X - bx.max.X, bx.min.Y - by.max.Y, by.min.Y - bx.max.Y, bx.min.Z - by.max.Z, by.min.Z - bx.max.Z)
                if gap > 60: d = min(d, gap); continue
                d = min(d, x.distance_to(y))
        enkucuk[f"{a_}<->{b_}"] = round(float(d), 1)
    ax = teker_ekseni(P); steer = float(np.degrees(np.arctan2(-ax[0], ax[2]))); camber = float(np.degrees(np.arcsin(np.clip(ax[1], -1, 1))))
    return dict(kremayer_mm=rack, yaylanma_mm=dy, direksiyon_derece=round(steer, 2), kamber_derece=round(camber, 2),
                en_kucuk_mm=min(enkucuk.values()), en_yakin=min(enkucuk, key=enkucuk.get), mesafeler=enkucuk)
import multiprocessing as mp
with mp.get_context("fork").Pool(4) as pool:
    sonuc = pool.map(durum, [(r, d) for r in (-48.0, 0.0, 48.0) for d in (-25.0, 0.0, 20.0)])
for r in sonuc: print(r["kremayer_mm"], r["yaylanma_mm"], "dönüş", r["direksiyon_derece"], "kamber", r["kamber_derece"], "en küçük", r["en_kucuk_mm"], r["en_yakin"])
# bump steer: kremayer 0'da −25…+20 mm toe değişimi
bs = []
for dy in np.linspace(-25, 20, 10):
    ax = teker_ekseni(A.kose_poz(ad, float(dy), 0.0, 0.0)); bs.append((round(float(dy), 1), round(float(np.degrees(np.arctan2(-ax[0], ax[2]))), 3)))
out = dict(durumlar=sonuc, bump_steer=bs, bump_steer_aralik_derece=round(max(b for _, b in bs) - min(b for _, b in bs), 3))
json.dump(out, open("out/direksiyon_kontrol.json", "w"), ensure_ascii=False, indent=1)
print("bump steer (dy, toe°):", bs); print("aralık", out["bump_steer_aralik_derece"], "°")
