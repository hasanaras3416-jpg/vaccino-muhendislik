import meshio, numpy as np, sys
m = meshio.read(sys.argv[1] + "/result.vtu"); x = m.points; s = m.point_data["von_mises"]
for ad, p in [("alt_catal_ust_plaka", (471.2, 31.8, 509.9)), ("alt_catal_alt_plaka", (468.8, -1.8, 514.1)), ("ust_catal_alt_plaka", (486.6, 253.2, 482.1)), ("ust_catal_ust_plaka", (489.0, 286.8, 477.9))]:
    n = np.linalg.norm(x - p, axis=1) < 18
    print(ad, round(float(s[n].max()), 1) if n.any() else None, "MPa")
