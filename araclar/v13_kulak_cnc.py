"""Rev E tek parça kulaklar: yerel koordinatta ayrı STEP → out/v13/kulakE. cad run araclar/v13_kulak_cnc.py"""
import sys, build123d as bd; sys.path[:0] = ["src"]; import alt_sase_v13 as A
for ad, s, n in (("K1_pivot_kulagi", A.pivot_kulagi(), 16), ("K2_amortisor_kulagi_on_sol", A.amortisor_kulagi("on"), 1), ("K3_amortisor_kulagi_arka_sol", A.amortisor_kulagi("arka"), 1), ("K4_toe_kulagi", A.toe_kulagi(), 2)):
    s = bd.Solid(s.wrapped); s.label = ad; b = s.bounding_box(); bd.export_step(s, f"out/v13/kulakE/{ad}.step"); print(ad, n, "adet", [round(v, 1) for v in b.size], round(s.volume * 2.7e-6, 3), "kg", s.is_valid)
