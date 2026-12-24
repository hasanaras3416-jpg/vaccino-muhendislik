"""Bir noktadan uzaklaştıkça en yüksek gerilme + plaka/kulak bölgesi dışında borunun en yüksek gerilmesi (arka)."""
import meshio, numpy as np, sys
m = meshio.read(sys.argv[1] + "/result.vtu"); x = m.points; s = m.point_data["von_mises"]
p = np.array([float(v) for v in sys.argv[2].split(",")]); d = np.linalg.norm(x - p, axis=1)
for r0, r1 in ((0, 3), (3, 6), (6, 10), (10, 15), (15, 25)):
    n = (d >= r0) & (d < r1); print(f"{r0}-{r1} mm: {s[n].max():.0f} MPa")
H = dict(SH_L=[2395.0, 41.0, 379.7], LBJ=[2475, 15, 477], LF=[2385, 15, 282], LR=[2565, 15, 282])
far = np.ones(len(x), bool)
for k, r in (("LBJ", 35), ("LF", 30), ("LR", 30)): far &= np.linalg.norm(x - H[k], axis=1) > r
far &= ~((x[:, 1] > 18) & (np.abs(x[:, 2] - 400) < 56) & (np.abs(x[:, 0] - 2420) < 45))   # taban plakası + kaynak çizgisi bandı
i = np.argmax(np.where(far, s, 0)); print("plaka/kaynak bandı dışı en yüksek", round(float(s[i])), np.round(x[i], 1))
