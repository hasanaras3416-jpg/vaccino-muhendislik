"""Rev C alt salıncak FEA sonucunu bölgelere ayırıp okur (tekil noktaları — sabitleme ve kulak köşeleri — ayrı)."""
import meshio, numpy as np, json, sys
d = sys.argv[1] if len(sys.argv) > 1 else "sonuc"
m = meshio.read(d + "/result.vtu"); x = m.points; s = m.point_data["von_mises"]
B = {"amortisor_kulagi": ([502.8, 41.0, 348.4], 30), "pivot_LF": ([395, 15, 282], 26), "pivot_LR": ([525, 15, 282], 26), "rotil_yuvasi": ([470, 15, 512], 32)}
out = {}; maske = np.ones(len(x), bool)
for k, (p, r) in B.items():
    n = np.linalg.norm(x - p, axis=1) < r; out[k] = round(float(s[n].max()), 1); maske &= ~n
    for r0, r1 in ((r, r + 10), (r + 10, r + 25)):
        nn = (np.linalg.norm(x - p, axis=1) >= r0) & (np.linalg.norm(x - p, axis=1) < r1)
        out[f"{k}_{r0}-{r1}mm"] = round(float(s[nn].max()), 1)
i = np.argmax(np.where(maske, s, 0)); out["boru_govdesi"] = round(float(s[i]), 1); out["boru_govdesi_yer"] = [round(v, 1) for v in x[i]]
print(json.dumps(out, ensure_ascii=False, indent=1))
