"""Vaccino v8 minyatür kabuğu (gerçek ölçek, mm). İçi boş: dış gövde − 16 mm içeri ofsetli gövde (1:10'da 1,6 mm duvar).
Alt açık (şase tabanı), teker davlumbazları açık; ayrı arka tampon (v8) ve sensör tacı + LiDAR dahil.
Çıktı: export/minyatur_v8/_ham_kabuk_kapali.stl ve _ham_kabuk_camsiz.stl (yan camlar açık). Ölçekleme minyatur_v8.py'de."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import numpy as np
import build123d as bd
import gt_kabuk_cad as GK

DUVAR = 16.0
OUT = Path(__file__).resolve().parent.parent / "export/minyatur_v8"; OUT.mkdir(parents=True, exist_ok=True)
G = GK.govde_kati(); Gi = GK.govde_kati(ic=DUVAR)
def yaz(sh, ad): bd.export_stl(sh, str(OUT / f"_ham_{ad}.stl"), tolerance=0.5, angular_tolerance=0.25)
yaz(G, "govde"); yaz(Gi, "govde_ic")
PROF = [(2990, 398), (3070, 396), (3106, 384), (3120, 345), (3122, 230), (3114, 130), (3092, 60), (3050, 28), (2990, 20)]
ZS = [-530, -515, -490, -450, -360, -180, 0, 180, 360, 450, 490, 515, 530]
def dxz(z):
    a = abs(z); return -12 * (a / 360) ** 2 if a <= 360 else (-28 if a <= 450 else (-55 if a <= 490 else (-95 if a <= 515 else -150)))
kes = [bd.Wire.make_polygon([bd.Vector(x + dxz(z) * min(1.0, max(0.0, (x - 2990) / 80)), y - (20 if abs(z) > 500 and y > 300 else 0), z)
                             for x, y in PROF], close=True) for z in ZS]
yaz(bd.Solid.make_loft(kes, ruled=False), "tampon")
yaz(GK.yan_cam_bolge(1250, 1880), "cam1"); yaz(GK.yan_cam_bolge(1960, 2240, 18), "cam2")
hs = G.find_intersection_points(bd.Axis((1770.0, 2000, 0), (0, -1, 0)))
print("TAVAN_Y", max((h[0] if isinstance(h, tuple) else h).Y for h in hs), "TABAN_ACIK", GK.TABAN_ACIK, "YUVA_R", GK.YUVA_R)
