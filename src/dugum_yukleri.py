"""Kiriş modelinden (3g tam araç) kritik düğüm saplama uçlarındaki kuvvet+momentleri çıkarır.
Saplama ucundaki yük = kalan yapının saplamaya uyguladığı kuvvet = saplama elemanının uçtaki global uç kuvveti."""
import importlib.util, json, numpy as np
spec = importlib.util.spec_from_file_location("f", "src/fem_v3.py"); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
spec2 = importlib.util.spec_from_file_location("d", "src/dugum.py")
C = np.array([1150.0, 0.0, 600.0])
DIRS = {"gecis_capraz": [-0.736, 0, -0.677], "enine": [0, 0, -1], "taban_rayi": [1, 0, 0],
        "dikme": [0, 1, 0], "x_capraz": [0.64, 0, -0.768], "esik_capraz": [0.857, 0.514, 0]}
s = f.kesit("boru"); m = f.Model("out/v3_graph.json"); F4, R4 = f.supports(m)
vert = {F4[0]: "xyz", F4[1]: "y", F4[2]: "y", F4[3]: "y", R4[0]: "yz", R4[1]: "y", R4[2]: "y", R4[3]: "y"}
c = m.nid(C)
cuts = {}
for k, d in DIRS.items():
    d = np.array(d) / np.linalg.norm(d)
    # gerçek çubuk yönü (graf) ile eşleştir
    cuts[k] = m.ensure_node(C + d * 150.0, 3.0)
loads = f.mass_loads(m, s, (0, -3, 0))
U, res = f.solve(m, s, loads, vert)
out = {}
for k, i in cuts.items():
    # c ile i arasındaki eleman
    idx = [j for j, (a, b) in enumerate(m.M) if {a, b} == {c, i}]; assert len(idx) == 1, k
    a, b = m.M[idx[0]]; X = m.X
    L = np.linalg.norm(X[b] - X[a]); R = f.local_frame(X[a], X[b]); T = np.kron(np.eye(4), R)
    ids = np.r_[6*a:6*a+6, 6*b:6*b+6]; fl = f.k_local(L, s) @ (T @ U[ids]); fg = T.T @ fl
    e = 6 if b == i else 0
    out[k] = dict(nokta=X[i].round(2).tolist(), F_N=fg[e:e+3].round(2).tolist(), M_Nmm=fg[e+3:e+6].round(1).tolist())
ext = loads.get(c, np.zeros(3))
tot = sum(np.array(v["F_N"]) for v in out.values())
print("düğüm dış yükü", np.round(ext, 2), " saplama kuvvetleri toplamı", tot.round(2), "(≈ -dış yük olmalı)")
for k, v in out.items(): print(k, v)
# kiriş modelindeki düğüm gerilmesi (karşılaştırma)
vm_node = max(r["vm"] for r in res if r["node"] == c)
print("kiriş modeli bu düğümde maks. von Mises:", round(vm_node, 1), "MPa")
json.dump(dict(saplama=out, dis_yuk=ext.tolist(), kiris_vm=vm_node), open("out/dugum_yukleri.json", "w"), indent=1)
