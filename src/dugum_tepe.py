"""Düğümdeki tepe gerilmenin yayılımı: tepe noktasından uzaklığa göre en büyük gerilme ve akma (103 MPa) üstü hacim.
Keskin iç köşe (kaynak dikişi modellenmedi) tekilliği ise gerilme 1–2 mm içinde hızla düşer."""
import sys, json, numpy as np
inp, dat = sys.argv[1], sys.argv[2]
lines = open(inp).read().split("\n")
i_node = lines.index("*NODE, NSET=NALL"); i_el = next(i for i, l in enumerate(lines) if l.startswith("*ELEMENT"))
X = {int(l.split(",")[0]): [float(v) for v in l.split(",")[1:4]] for l in lines[i_node+1:i_el]}
buf = []; j = i_el + 1
while not lines[j].startswith("*"):
    buf += [int(v) for v in lines[j].replace(",", " ").split()]; j += 1
cen, vol = {}, {}
for k in range(0, len(buf), 11):
    e = buf[k]; c = np.array([X[n] for n in buf[k+1:k+5]]); cen[e] = c.mean(0)
    vol[e] = abs(np.linalg.det(np.array([c[1]-c[0], c[2]-c[0], c[3]-c[0]]))) / 6
S = {}
for l in open(dat):
    p = l.split()
    if len(p) == 8:
        try: e = int(p[0]); sx, sy, sz, a, b, c = map(float, p[2:])
        except ValueError: continue
        vm = np.sqrt(0.5*((sx-sy)**2+(sy-sz)**2+(sz-sx)**2)+3*(a*a+b*b+c*c)); S[e] = max(S.get(e, 0), vm)
E = np.array(list(S)); V = np.array([S[e] for e in E]); P = np.array([cen[e] for e in E]); Vol = np.array([vol[e] for e in E])
C = np.array([1150., 0, 600.]); nodez = np.linalg.norm(P - C, axis=1) <= 60
pk = P[nodez][np.argmax(V[nodez])]
d = np.linalg.norm(P - pk, axis=1)
res = {"tepe_konum": pk.round(1).tolist()}
for rr in (0, 1, 2, 3, 4, 6, 10):
    m = nodez & (d > rr); res[f"tepe_disinda_{rr}mm"] = round(float(V[m].max()), 1)
over = nodez & (V > 103)
res["akma_ustu_hacim_mm3"] = round(float(Vol[over].sum()), 1)
res["akma_ustu_bolge_yaricap_mm"] = round(float(d[over].max()) if over.any() else 0, 1)
res["akma_ustu_eleman"] = int(over.sum())
# akma üstü elemanların ayrı kümeleri (5 mm)
pts = P[over]; groups = []
for p in pts:
    for g in groups:
        if np.linalg.norm(g[0] - p) < 8: g.append(p); break
    else: groups.append([p])
res["akma_ustu_kumeler"] = [dict(merkez=np.mean(g, 0).round(1).tolist(), eleman=len(g)) for g in groups]
print(json.dumps(res, ensure_ascii=False, indent=1)); json.dump(res, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)
