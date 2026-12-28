"""Göbek Rev E: parça STEP'leri + flanş FEA girdisi. cad run araclar/gobek_denetim.py"""
import sys, build123d as bd; sys.path[:0] = ["src"]; import gobek_cnc as C, tahrik_parca as T, gobek_montaj as GM, itertools
for a, s in (("FL-F", C.flans("on")), ("FL-R", C.flans("arka")), ("DT-F", C.tasiyici("on")), ("DT-R", C.tasiyici("arka")), ("P8", T.p8()), ("KM", C.kollu())): q = s.solids(); assert len(q) == 1 and q[0].is_valid, a; bd.export_step(bd.Solid(q[0].wrapped), f"out/v13/gobek/{a}.step"); print(a, round(q[0].volume / 1e3, 1), "cm3")
for ad in ("on", "arka"):
    for (a, s, _), (b, t, _) in itertools.combinations(GM.parcalar(ad), 2):
        v = s & t; v = v.volume if v is not None and hasattr(v, "volume") else 0
        if v > 1: print("GİRİŞİM", a, b, round(v, 1))
