"""Dingil konumu / iz genişliği taraması: mevcut şase borularının (Ø30) 16" teker zarfına mesafesi.
Teker: R=250, genişlik 90 (+10 mm pay = 100), merkez y=115 (statik). Süspansiyon -25..+25 mm.
Ön tekerde direksiyon -24.5..+24.5° (dönme ekseni teker merkezi: kötü durum).
Sonuç: her (x, iz) için en küçük boşluk ve çakışan borular."""
import json, sys, numpy as np
G = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "out/frame_graph_clean.json"))
N = np.array(G["nodes"]); M = G["members"]
R_T, W_T, YC, R_TUBE = 250.0, 100.0, 115.0, 15.0
pts, owner = [], []
for k, (a, b) in enumerate(M):
    L = np.linalg.norm(N[b] - N[a]); s = np.linspace(0, 1, max(2, int(L / 5)))
    pts.append(N[a] + np.outer(s, N[b] - N[a])); owner += [k] * len(s)
P = np.vstack(pts); owner = np.array(owner)

def clearance(xc, zc, steer_list, dy_list):
    best = (1e9, None)
    for d in steer_list:
        th = np.radians(d)
        ax = np.array([np.sin(th), 0, np.cos(th)])  # teker ekseni (yanal, direksiyonla döner)
        for dy in dy_list:
            c = np.array([xc, YC + dy, zc]); v = P - c
            t = v @ ax; r = np.linalg.norm(v - np.outer(t, ax), axis=1)
            # sonlu silindire mesafe
            dr = np.maximum(r - R_T, 0); dt = np.maximum(np.abs(t) - W_T / 2, 0)
            dist = np.hypot(dr, dt) - R_TUBE
            i = np.argmin(dist)
            if dist[i] < best[0]: best = (dist[i], int(owner[i]))
    return best

steer = np.linspace(-24.5, 24.5, 15); travel = [-25, 0, 25]
out = {"on": [], "arka": []}
for t_f in (1000, 1010, 1030):
    for xf in (425, 450, 475, 500, 525):
        c, m = clearance(xf, t_f / 2, steer, travel)
        out["on"].append(dict(iz=t_f, x=xf, bosluk=round(float(c), 1), boru=[N[M[m][0]].round(0).tolist(), N[M[m][1]].round(0).tolist()]))
for t_r in (875, 950, 1000, 1010):
    for xr in (2450, 2475, 2500, 2525):
        c, m = clearance(xr, t_r / 2, [0.0], travel)
        out["arka"].append(dict(iz=t_r, x=xr, bosluk=round(float(c), 1), boru=[N[M[m][0]].round(0).tolist(), N[M[m][1]].round(0).tolist()]))
for k in out:
    for r in out[k]: print(k, r)
json.dump(out, open("out/teker_tarama.json", "w"), indent=1)
