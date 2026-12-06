"""Madde 26b/26c/45f: 174 cm sürücü kaskı ile boru kafesi arası açıklık taraması.
Antropometri (Drillis-Contini oranları, boy 1740): kalça eklemi→omuz 0.298H=519, kalça→baş tepesi ≈836 mm (gövde hattı boyunca).
Kask: küre R=160, merkezi kalçadan gövde hattı boyunca 700 mm (kask tepesi ≈ baş tepesi +24 mm) [VARSAYIM].
Gövde hattı düşeyden θ kadar arkaya yatık. Kalça noktası H=(Hx, Hy, 0).
Kural: kask ile tüm borular arası ≥50 mm (Madde 26b)."""
import json, sys, numpy as np
G = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "out/v31_graph.json"))
N = np.array(G["nodes"]); M = G["members"]
P = []; own = []
for k, (a, b) in enumerate(M):
    L = np.linalg.norm(N[b]-N[a]); s = np.linspace(0, 1, max(2, int(L/4)))
    P.append(N[a] + np.outer(s, N[b]-N[a])); own += [k]*len(s)
P = np.vstack(P); own = np.array(own)
R_K, D_K = 160.0, 700.0
CATI = 963.0   # sabit tavan paneli alt yüzü ≈ çatı rayı üstü (Madde 46f). 2 Ara 2026 eklendi: önceki tarama yalnız borulara bakıyordu.
def clearance(Hx, Hy, th):
    t = np.radians(th); c = np.array([Hx + D_K*np.sin(t), Hy + D_K*np.cos(t), 0])
    d = np.linalg.norm(P - c, axis=1) - 15 - R_K; i = int(np.argmin(d))
    if CATI - (c[1] + R_K) < d[i]: return CATI - (c[1] + R_K), c, ("çatı paneli", "y=963")
    a, b = M[own[i]]
    return d[i], c, (N[a].round(0).tolist(), N[b].round(0).tolist())
rows = []
for Hy in (120, 180, 250):
    for th in (20, 25, 30, 35, 40, 45):
        ok = []
        for Hx in range(1300, 1901, 10):
            d, c, m = clearance(Hx, Hy, th)
            if d >= 50: ok.append((Hx, round(d, 1)))
        best = max((clearance(Hx, Hy, th)[0], Hx) for Hx in range(1300, 1901, 10))
        rows.append(dict(Hy=Hy, aci=th, uygun_Hx=[ok[0][0], ok[-1][0]] if ok else None, en_iyi_bosluk=round(best[0], 1), en_iyi_Hx=best[1],
                         sinirlayan=clearance(best[1], Hy, th)[2]))
        print(rows[-1])
json.dump(rows, open("out/surucu_kask.json", "w"), indent=1)
