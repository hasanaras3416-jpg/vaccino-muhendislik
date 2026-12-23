import meshio, numpy as np, sys
m = meshio.read(sys.argv[1] + "/result.vtu"); x = m.points; s = m.point_data["von_mises"]
p = np.array([float(v) for v in sys.argv[2].split(",")]); d = np.linalg.norm(x - p, axis=1)
for r0, r1 in ((0, 3), (3, 6), (6, 10), (10, 15), (15, 25)):
    n = (d >= r0) & (d < r1); print(f"{r0}-{r1} mm: {s[n].max():.0f} MPa")
# borunun plaka dışında kalan kısmı: plakadan (z 318–378) uzak, kulaktan > 40 mm
lug = np.array([502.8, 41.0, 348.4]); far = (np.linalg.norm(x - lug, axis=1) > 45) & (np.linalg.norm(x - [470, 15, 512], axis=1) > 35) & (np.linalg.norm(x - [395, 15, 282], axis=1) > 30) & (np.linalg.norm(x - [525, 15, 282], axis=1) > 30)
i = np.argmax(np.where(far, s, 0)); print("kulak/plaka bölgesi dışı en yüksek", round(float(s[i])), np.round(x[i], 1))
