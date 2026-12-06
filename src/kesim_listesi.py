# /// script
# dependencies = ["cad[build123d]"]
# ///
"""v3 fiziksel boru kesim listesi: eksen boyu, uç açıları (karşı boruyla en küçük açı), grup."""
import sys, csv, json, numpy as np
sys.path.insert(0, "src")
import importlib.util
spec = importlib.util.spec_from_file_location("s", "src/sase_v3.py")
src = open("src/sase_v3.py").read().replace("@model", "")
ns = {"__name__": "kesim", "__file__": "src/sase_v3.py"}; exec(compile(src, "sase_v3", "exec"), ns)
X, MEM, B = ns["X"], ns["MEM"], ns["BORULAR"]
def angle_at(p, end):
    a, b = X[p["a"]], X[p["b"]]; d = (b - a) if end == p["a"] else (a - b); d /= np.linalg.norm(d)
    best = 90.0
    for q in B:
        if q is p: continue
        for e in (q["a"], q["b"]):
            pass
        qa, qb = X[q["a"]], X[q["b"]]; v = qb - qa; t = (X[end] - qa) @ v / (v @ v)
        if -0.01 <= t <= 1.01 and np.linalg.norm(qa + t * v - X[end]) < 2:
            ang = np.degrees(np.arccos(abs(d @ (v / np.linalg.norm(v)))))
            best = min(best, ang)
    return round(best, 1)
rows = []; tot = 0
for i, p in enumerate(B, 1):
    L = float(np.linalg.norm(X[p["b"]] - X[p["a"]])); tot += L
    rows.append([f"B{i:03d}", p["grup"], *X[p["a"]].round(1), *X[p["b"]].round(1), round(L, 1),
                 angle_at(p, p["a"]), angle_at(p, p["b"]), round(L * 175.93e-6 * 2.7, 3)])
with open("export/kesim_listesi_v32.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["no", "grup", "ax", "ay", "az", "bx", "by", "bz", "eksen_boyu_mm",
                                   "uc_a_aci_derece", "uc_b_aci_derece", "kutle_kg_eksen"]); w.writerows(rows)
print(len(rows), "boru, toplam eksen", round(tot / 1000, 2), "m; en uzun", max(r[8] for r in rows), "mm")
print("6 m'lik stok boy sayısı (kesim kaybı %10 ile) ≈", int(np.ceil(tot * 1.1 / 6000)))
