"""Göbek köşesi ağları. cad run araclar/gobek_patlat_ag.py KLASOR → G_on.npz, G_arka.npz"""
import sys, numpy as np, build123d; sys.path[:0] = ["src"]; import gobek_montaj as GM
for ad in ("on", "arka"):
    O = {}
    for a, s, g in GM.tum(ad):
        for i, q in enumerate(s.solids()): v, t = q.tessellate(.05, .15); O[f"{g}|{a}#{i}|v"] = np.array([[p.X, p.Y, p.Z] for p in v], np.float32); O[f"{g}|{a}#{i}|t"] = np.array(t, np.uint32)
    np.savez(f"{sys.argv[1]}/G_{ad}.npz", **O); print(ad, len(O) // 2, sorted({k.split("|")[0] for k in O}))
