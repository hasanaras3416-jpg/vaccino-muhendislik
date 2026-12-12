import meshio, numpy as np, sys
m = meshio.read(sys.argv[1] + "/result.vtu"); x = m.points; s = m.point_data["von_mises"]
p = np.array([float(v) for v in sys.argv[2].split(",")]) if len(sys.argv) > 2 else np.array([487.3, 24.4, 388.0]); d = np.linalg.norm(x - p, axis=1)
for r0, r1 in ((0, 3), (3, 6), (6, 10), (10, 15), (15, 25), (25, 40)):
    n = (d >= r0) & (d < r1); print(f"tepeden {r0}-{r1} mm: maks {s[n].max():.0f} MPa")
# tepe dışı en yüksek 5 bölge (tepeden >25 mm)
far = d > 25; idx = np.argsort(-s * far)[:400]
seen = []
for i in idx:
    if all(np.linalg.norm(x[i] - q) > 20 for q in seen):
        seen.append(x[i]); print("bölge", np.round(x[i], 0), round(float(s[i])), "MPa")
    if len(seen) == 4: break
