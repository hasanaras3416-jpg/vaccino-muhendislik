"""Şase v4 FEM: fem_v3 çözücüsü ve yük durumları; düğüm sırası v3.1 ile aynı olduğundan yük/mesnet noktaları
v3.1 koordinatlarıyla bulunup aynı indeksle v4'e eşlenir (çubuk üstü noktalar aynı oranla taşınır).
Ek: Madde 26d yükleri v4'ün yeni halka/çatı noktalarına da uygulanır. python3 src/fem_v4.py"""
import json, sys
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__file__))
import fem_v3 as F
G3 = json.load(open("out/v31_graph.json")); G4 = json.load(open("out/v4_graph.json"))
X3 = np.array(G3["nodes"], float)

class Model4(F.Model):
    def nid(self, p, tol=3.0):
        d = np.linalg.norm(X3 - np.asarray(p, float), axis=1); i = int(np.argmin(d))
        if i < len(X3) and d[i] < tol: return i
        return super().nid(p, tol)
    def ensure_node(self, p, tol=1.0):
        p = np.asarray(p, float); d = np.linalg.norm(X3 - p, axis=1)
        if d.min() < tol: return int(np.argmin(d))
        for a, b in self.M:                                   # v3.1 çubuğu üstündeyse aynı oranla v4'te böl
            if a >= len(X3) or b >= len(X3): continue
            A, B = X3[a], X3[b]; t = (p - A) @ (B - A) / ((B - A) @ (B - A))
            if 0 < t < 1 and np.linalg.norm(A + t * (B - A) - p) < tol:
                return super().ensure_node(self.X[a] + t * (self.X[b] - self.X[a]), 1.0)
        return super().ensure_node(p, tol)

s = F.kesit("boru")
for label, G in (("v3.1 (karşılaştırma)", G3), ("v4 (GT kabuk uyumlu)", G4)):
    m = Model4(G, None)
    print(f"\n### {label}: {m.length()/1000:.2f} m boru, {m.length()*s['A']*F.RHO:.2f} kg")
    for r in F.run_all(m, s):
        print(f"  {r['durum'][:58]:58s} SF {r['SF_min']:5.2f}  σ {r['vm_kritik']:6.1f}  u {r['u_maks']:5.2f}  " +
              " ".join(f"{k}={v}" for k, v in r.items() if k in ("K_burulma", "K_egilme", "yuk_sehim", "koltuk_cokme")) + f"  @ {r['kritik'][:60]}")
