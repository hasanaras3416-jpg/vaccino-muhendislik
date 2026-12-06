"""v3 yerleşim kontrolleri: kutu hacimleri ile boru yüzeyi (Ø30) arası en küçük mesafe.
Negatif = çakışma."""
import json, numpy as np
import sys
G = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "out/v3_graph.json")); N = np.array(G["nodes"]); M = G["members"]
P = []; own = []
for k, (a, b) in enumerate(M):
    L = np.linalg.norm(N[b]-N[a]); s = np.linspace(0, 1, max(2, int(L/3)))
    P.append(N[a] + np.outer(s, N[b]-N[a])); own += [k]*len(s)
P = np.vstack(P); own = np.array(own)
def box_clear(lo, hi):
    lo, hi = np.array(lo, float), np.array(hi, float)
    d = np.maximum(np.maximum(lo - P, P - hi), 0); dist = np.linalg.norm(d, axis=1) - 15
    i = int(np.argmin(dist)); a, b = M[own[i]]
    return round(float(dist[i]), 1), [N[a].round(0).tolist(), N[b].round(0).tolist()]
checks = {
 "Bagaj 500x400x200 (x2167-2667, y316-716, z±100) Madde 46h": ([2167, 316, -100], [2667, 716, 100]),
 "Akü kutusu 9x5 (x2575-2795, y15-105, z±158)": ([2575, 15, -158], [2795, 105, 158]),
 "Kapı şablonu 800x500 yatay, yan izdüşüm (x1185-1985? kontrol z=550..650)": ([1185, 315 + 20, 560], [2115, 815, 640]),
 "Diferansiyel rezervi (x2375-2575, y40-200, z±150) [VARSAYIM ölçü]": ([2375, 40, -150], [2575, 200, 150]),
 "Ayak/pedal bölmesi (x560-770, y15-230, z±200)": ([560, 15, -200], [770, 230, 200]),
}
res = {k: box_clear(*v) for k, v in checks.items()}
for k, v in res.items(): print(f"{k:75s} {v}")
json.dump(res, open(sys.argv[2] if len(sys.argv) > 2 else "out/yerlesim_kontrol.json", "w"), ensure_ascii=False, indent=1)
# direksiyon mili (simit x1000,y500 → kremayer x355,y100, z=0) ile borular
a = np.array([1000, 500, 0.]); b = np.array([355, 100, 0.]); d = b - a
t = np.clip((P - a) @ d / (d @ d), 0, 1); dist = np.linalg.norm(P - (a + np.outer(t, d)), axis=1) - 15 - 10
i = int(np.argmin(dist)); print("Direksiyon mili (Ø20, VARSAYIM hat) en yakın boru:", round(float(dist[i]), 1), [N[x].round(0).tolist() for x in M[own[i]]])
