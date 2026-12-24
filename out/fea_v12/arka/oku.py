"""Arka alt salıncak FEA sonucunu bölgelere ayırıp okur (tekil noktalar ayrı)."""
import meshio, numpy as np, json, sys
d = sys.argv[1] if len(sys.argv) > 1 else "sonuc"
m = meshio.read(d + "/result.vtu"); x = m.points; s = m.point_data["von_mises"]
B = {"amortisor_kulagi": ([2395.0, 41.0, 379.7], 30), "pivot_LF": ([2385, 15, 282], 26), "pivot_LR": ([2565, 15, 282], 26), "rotil_yuvasi": ([2475, 15, 477], 32)}
out = {}; maske = np.ones(len(x), bool)
for k, (p, r) in B.items():
    dd = np.linalg.norm(x - p, axis=1); n = dd < r; out[k] = round(float(s[n].max()), 1); maske &= ~n
    for r0, r1 in ((r, r + 10), (r + 10, r + 25), (r + 25, r + 45)):
        out[f"{k}_{r0}-{r1}mm"] = round(float(s[(dd >= r0) & (dd < r1)].max()), 1)
i = np.argmax(np.where(maske, s, 0)); out["boru_govdesi"] = round(float(s[i]), 1); out["boru_govdesi_yer"] = [round(v, 1) for v in x[i]]
top = np.argsort(-s)[:8]; out["en_yuksek_8"] = [[round(float(s[j]), 0)] + [round(v, 1) for v in x[j]] for j in top]
print(json.dumps(out, ensure_ascii=False, indent=1))
