import meshio, numpy as np, sys
m = meshio.read(sys.argv[1] + "/result.vtu"); x = m.points; s = m.point_data["von_mises"]
for ad, p, r in [("yuva (GE 10 E) çevresi", (470, 15, 512), 22), ("yuva-saplama/boru geçişi", (468, 15, 485), 15), ("boru gövdesi orta", (430, 15, 380), 20), ("iç pivot LF", (395, 15, 282), 25)]:
    n = np.linalg.norm(x - p, axis=1) < r
    print(ad, round(float(s[n].max()), 1) if n.any() else None, "MPa")
