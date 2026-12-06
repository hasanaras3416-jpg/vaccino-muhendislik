"""CalculiX .dat (EL PRINT S) → von Mises; bölgelere göre en büyük değerler.
Bölgeler: düğüm çevresi (merkezden ≤60 mm), saplama gövdesi (60–120 mm, kiriş nominaliyle karşılaştırma),
uç bölgesi (>120 mm, rijit bağlantı etkisi → yok sayılır). Köşebent plakası ayrıca (plaka düzlemi ±1.5 mm)."""
import sys, json, numpy as np
inp, dat = sys.argv[1], sys.argv[2]
C = np.array([1150.0, 0, 600.0])
lines = open(inp).read().split("\n")
i_node = lines.index("*NODE, NSET=NALL"); i_el = next(i for i, l in enumerate(lines) if l.startswith("*ELEMENT"))
X = {}
for l in lines[i_node+1:i_el]:
    p = l.split(","); X[int(p[0])] = [float(v) for v in p[1:4]]
cen = {}; j = i_el + 1; buf = []
while not lines[j].startswith("*"):
    buf += [int(v) for v in lines[j].replace(",", " ").split()]
    j += 1
for k in range(0, len(buf), 11):
    e = buf[k]; cen[e] = np.mean([X[n] for n in buf[k+1:k+5]], axis=0)
S = {}
for l in open(dat):
    p = l.split()
    if len(p) == 8:
        try: e = int(p[0]); s = np.array([float(v) for v in p[2:]])
        except ValueError: continue
        sx, sy, sz, txy, txz, tyz = s
        vm = np.sqrt(0.5*((sx-sy)**2 + (sy-sz)**2 + (sz-sx)**2) + 3*(txy**2 + txz**2 + tyz**2))
        S[e] = max(S.get(e, 0), vm)
E = np.array(list(S.keys())); V = np.array([S[e] for e in E]); P = np.array([cen[e] for e in E])
r = np.linalg.norm(P - C, axis=1)
plate = (np.abs(P[:, 1]) < 1.6) & (r > 16)
out = {}
for name, m in (("dugum_cevresi_r<=60", r <= 60), ("saplama_60-120", (r > 60) & (r <= 120)), ("uc_bolgesi_>120", r > 120),
                ("kosebent_plakasi", plate & (r <= 120))):
    if m.any():
        i = np.argmax(np.where(m, V, -1)); out[name] = dict(vm_maks=round(float(V[i]), 1), konum=P[i].round(1).tolist(),
                                                           p99=round(float(np.percentile(V[m], 99)), 1))
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)
