"""Şase v4 (GT kabuk uyumu) — v3.1 kafesinin topolojisi korunur, kabin kafesi düğümleri kabuğun içine taşınır.
Değişen: ön halka A direğini izler ve geriye yatar (üst köşe x 1255→1560, y 945→850); çatı X düğümleri 1800/900;
ana halka üstü 950→885 ve daralır (±320→±250); kabin yan rayları ve halka ayakları ±600→±505; arka tavan 800→722.
Değişmeyen: süspansiyon kulakları, aks, motor/akü bölmesi, pedal kutusu, koltuk rayı noktaları (±240).
Çıktı: out/v4_graph.json (düğüm sırası v3.1 ile aynı → yük/mesnet düğümleri eşlenir). python3 src/sase_v4_graf.py"""
import json
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parent.parent
G = json.loads((R / "out/v31_graph.json").read_text()); X = np.array(G["nodes"], float)
YAN = 505.0
def tasi(i, p): X[i] = p
for i, p in enumerate(X.copy()):
    if abs(abs(p[2]) - 600) < 1 and 1100 <= p[0] <= 2200:            # kabin yan rayları ve halka ayakları
        X[i][2] = np.sign(p[2]) * YAN
    if abs(abs(p[2]) - 600) < 1 and abs(p[1] - 557) < 2:            # ön halka bel düğümü
        X[i][1] = 540.0
    if abs(abs(p[2]) - 600) < 1 and abs(p[1] - 550) < 2 and abs(p[0] - 2150) < 1:   # ana halka omuz (D8)
        X[i][1] = 540.0
for i, p in enumerate(X.copy()):
    s = np.sign(p[2])
    if np.allclose(p[:2], [1255, 945], atol=2): X[i] = [1560, 850, s * 300]          # ön halka üst köşe
    if np.allclose(p[:2], [1702.5, 947.5], atol=2): X[i] = [1800, 892, s * 300]      # çatı yan rayı X düğümü
    if np.allclose(p[:2], [2150, 950], atol=2): X[i] = [2150, 885, s * 250]          # ana halka üst köşe
    if np.allclose(p[:2], [2680, 800], atol=2): X[i] = [2680, 722, s * 225]          # arka tavan
on = [i for i, p in enumerate(X) if np.allclose(p[:2], [1560, 850])]
ray = [i for i, p in enumerate(X) if np.allclose(p[:2], [1800, 892])]
orta = [i for i, p in enumerate(G["nodes"]) if np.allclose(p, [1478.75, 946.25, 0], atol=2)][0]
X[orta] = 0.5 * (X[on[0]] + X[ray[0]]) if np.sign(X[on[0]][2]) != np.sign(X[ray[0]][2]) else 0.5 * (X[on[0]] + X[ray[1]])
out = dict(G); out["nodes"] = X.round(2).tolist(); out["log"] = G.get("log", []) + ["v4: kabin kafesi GT kabuğa uyarlandı (sase_v4_graf.py)"]
(R / "out/v4_graph.json").write_text(json.dumps(out))
deg = [(i, np.round(a).tolist(), np.round(b).tolist()) for i, (a, b) in enumerate(zip(G["nodes"], X)) if np.linalg.norm(np.array(a) - b) > 0.5]
print("taşınan düğüm:", len(deg))
for d in deg: print(" ", d)
