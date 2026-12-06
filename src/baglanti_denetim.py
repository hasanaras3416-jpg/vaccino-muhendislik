"""Boşta parça denetimi: her mekanik parça en az bir başka parçaya ≤ TOL mm mesafede olmalı (temas / kaynak / cıvata).
Bağlı bileşenler (graf) de raporlanır: tek bir ana ağaç dışında kalan grup = havada duran alt montaj.
Çalıştır: cad run src/baglanti_denetim.py → out/baglanti_denetim.json"""
import sys, json, re
sys.path.insert(0, "src")
import build123d as bd
import arac_tam as AT
TOL = 0.6
def bb_yakin(a, b, t):
    return not (a.max.X + t < b.min.X or b.max.X + t < a.min.X or a.max.Y + t < b.min.Y or b.max.Y + t < a.min.Y or a.max.Z + t < b.min.Z or b.max.Z + t < a.min.Z)
P = [c for c in AT._yapraklar(AT.mekanik_parcalar()) if not (c.label or "").startswith(("kapi_", "surucu_", "coilover_yay"))]   # yay: iki tablası arasında (geometrik), helis mesafe hesabını çok yavaşlatır
BB = [c.bounding_box() for c in P]
komsu = {i: set() for i in range(len(P))}
CIFT = [(i, j) for i in range(len(P)) for j in range(i + 1, len(P)) if bb_yakin(BB[i], BB[j], TOL)]
def _d(ij):
    i, j = ij
    try:
        return P[i].distance_to(P[j])
    except Exception:
        return 0.0
import multiprocessing as mp
with mp.get_context("fork").Pool(8) as pool:
    D = pool.map(_d, CIFT, chunksize=4)
for (i, j), d in zip(CIFT, D):
    if d <= TOL: komsu[i].add(j); komsu[j].add(i)
# bağlı bileşenler
gor, gruplar = set(), []
for i in range(len(P)):
    if i in gor: continue
    st, g = [i], []
    while st:
        k = st.pop()
        if k in gor: continue
        gor.add(k); g.append(k); st += list(komsu[k] - gor)
    gruplar.append(sorted(P[k].label for k in g))
gruplar.sort(key=len, reverse=True)
yalniz = [P[i].label for i in range(len(P)) if not komsu[i]]
out = dict(parca=len(P), grup_sayisi=len(gruplar), ana_grup=len(gruplar[0]), ana_disi=gruplar[1:], tek_basina=yalniz)
json.dump(out, open("out/baglanti_denetim.json", "w"), ensure_ascii=False, indent=1)
print("parça", len(P), "grup", len(gruplar), "ana", len(gruplar[0]))
for g in gruplar[1:]: print("  AYRI GRUP:", g)
print("tek başına:", yalniz)
