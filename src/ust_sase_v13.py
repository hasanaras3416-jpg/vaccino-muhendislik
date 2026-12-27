"""V13 üst şase (Aşama 2, TASLAK, 27 Ara 2026): Ø30x2 6061-T6 boru; V12 v4 kafesinin üst düğümleri aynen (out/v4_graph.json),
ayaklar V13 alt şasesinin (src/alt_sase_v13.py, 1230 mm) üst yüzlerine oturur. Çalıştır: cad run src/ust_sase_v13.py [step]"""
import build123d as bd, numpy as np, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alt_sase_v13 as A
G4 = json.load(open(f"{A.KOK}/out/v4_graph.json")); Q = np.array(G4["nodes"], float); D, ET = 30.0, 2.0
# alt şaseye basan düğümler: v4 no → (yeni nokta = yüzeydeki ayak merkezi, taşıyan profil)
AYAK = {}
for sg, ys, a, b, c, d, e, f, h, k in ((1, "sol", 17, 18, 13, 12, 4, 40, 69, 0), (-1, "sag", 22, 36, 15, 11, 5, 34, 70, 0)):
    AYAK[a] = ((1150, 25, sg * 505), "enine_x1150"); AYAK[b] = ((2150, 25, sg * 505), f"cerceve_arka_basamak_{ys}")
    AYAK[c] = ((838, 25, sg * 312.6), f"cerceve_on_gecis_{ys}"); AYAK[d] = ((760, 368, sg * 250), f"on_dikme_x760_{ys}")
    AYAK[e] = ((95, 265, sg * 250), f"on_ust_ray_{ys}"); AYAK[f] = ((2800, 315, sg * 250), f"arka_ust_ray_{ys}"); AYAK[h] = ((2150, 300, sg * 265), f"arka_dikme_x2150_{ys}")
CIKAR = tuple(tuple(sorted(x)) for x in json.loads(os.environ.get("VACCINO_UST_CIKAR", "[]")))      # deneme: çıkarılan borular [[4,16],...]
ust = lambda i: Q[i][1] > 355 and i not in (11, 12, 34, 40) or i in (71, 72)
AD = {(17, 20): "A_diregi_alt_sol", (19, 22): "A_diregi_alt_sag", (20, 21): "A_diregi_ust_sol", (19, 23): "A_diregi_ust_sag", (21, 23): "on_cati_enine", (29, 31): "ana_halka_ust",
      (30, 32): "ana_halka_kemer_enine", (4, 16): "on_ray_gogus_sol", (5, 6): "on_ray_gogus_sag", (6, 16): "gogus_enine", (33, 35): "arka_ust_enine_46h_sokulur"}
def cubuklar():
    L = []
    for m in G4["members"]:
        i, j = sorted(m[:2])
        if not (ust(i) or ust(j)) or (i, j) in CIKAR: continue
        p, q = [np.array(AYAK[n][0] if n in AYAK else Q[n], float) for n in (i, j)]
        L.append(((i, j), p, q))
    # düz devam eden parçalar tek boru: ana halka dikmesi (18–71–39–32) / (36–72–38–30)
    for zin in ((18, 71, 39, 32), (36, 72, 38, 30)):
        seg = [tuple(sorted(x)) for x in zip(zin[:-1], zin[1:])]; P = {k: (a, b) for k, a, b in L}
        if all(s in P for s in seg):
            nok = [np.array(AYAK[n][0] if n in AYAK else Q[n], float) for n in zin]; L = [x for x in L if x[0] not in seg]; L.append(((zin[0], zin[-1]), nok[0], nok[-1]))
    return L
def oncelik(x):
    (i, j), p, q = x; k = {i, j}
    if k in ({18, 32}, {36, 30}): return 0
    if k in ({29, 31}, {17, 20}, {19, 22}): return 1
    if k in ({31, 32}, {29, 30}, {20, 21}, {19, 23}): return 2
    if k in ({30, 32}, {6, 16}, {21, 23}, {21, 85}, {23, 84}): return 3
    return 4 + 1 / np.linalg.norm(q - p)
def sil(p, q, r, uz0=0.0, uz1=0.0):
    u = (q - p) / np.linalg.norm(q - p); a = p - u * uz0; h = np.linalg.norm(q - p) + uz0 + uz1
    return bd.Solid.make_cylinder(r, h, bd.Plane(origin=tuple(a), z_dir=tuple(u)))
def kati():
    alt = [(p.ad, p) for p in A.profiller()]; dolu = {}
    for ad, p in alt:                                    # alt profilin dolu dış gövdesi (ağız kesimi için)
        sk = bd.make_face(bd.Polyline(*[(x[0], x[1]) for x in p.dis], close=True)); dolu[ad] = bd.Plane(origin=tuple(p.O), x_dir=tuple(p.u), z_dir=tuple(p.w)).location * bd.extrude(sk, amount=p.b / 2, both=True)
    kap = [pl.kati() for pl in A.plakalar()]; kes = list(dolu.values()) + kap; out = []; once = []
    for x in sorted(cubuklar(), key=oncelik):
        (i, j), p, q = x; u0, u1 = (25.0 if i in AYAK else 14.0), (25.0 if j in AYAK else 14.0)   # düğümde uzat, sonra kes
        if 4 in (i, j) or 5 in (i, j): u0 = 90.0
        d = sil(p, q, D / 2, u0, u1); s = d - sil(p, q, D / 2 - ET, u0 + 1, u1 + 1); bb = d.bounding_box()
        for k in kes + once:
            b = k.bounding_box()
            if all(getattr(bb.min, c) < getattr(b.max, c) and getattr(b.min, c) < getattr(bb.max, c) for c in "XYZ"): s = s - k
        m = max(s.solids(), key=lambda v: v.volume)
        if not m.is_valid:
            for h in (0.05, -0.05, 0.11):                 # teğet yüzeyde boolean takılırsa eksende yüzde birkaç mm kaydırıp yeniden kes
                e = bd.Location((h, h / 2, h / 3)); s2 = (d - sil(p, q, D / 2 - ET, u0 + 1, u1 + 1)).moved(e)
                for k in kes + once:
                    b = k.bounding_box()
                    if all(getattr(bb.min, c) < getattr(b.max, c) and getattr(b.min, c) < getattr(bb.max, c) for c in "XYZ"): s2 = s2 - k
                m2 = max(s2.solids(), key=lambda v: v.volume)
                if m2.is_valid: m = m2; break
        once.append(d); out.append((AD.get((i, j), f"boru_{i}_{j}"), m, float(np.linalg.norm(q - p)), (i, j)))
    return out
if __name__ == "__main__":
    K = kati(); kg = sum(s.volume for _, s, _, _ in K) * 2.7e-6; print(len(K), "boru,", round(sum(l for *_, l, _ in K) / 1000, 2), "m,", round(kg, 2), "kg")
    for a, s, l, k in K: s.label = "UST " + a; print("" if s.is_valid else "GEÇERSİZ", f"  {a:28s} {l:7.0f} mm {s.volume*2.7e-6:5.2f} kg")
    al = [s for a, s, t in A.sase()]
    n = 0
    for a, s, *_ in K:
        for t in al:
            v = s & t; v = v.volume if v is not None and hasattr(v, "volume") else 0
            if v > 1: n += 1; print("İÇ İÇE", a, v)
    c = sum((np.array(tuple(s.center())) * s.volume for _, s, _, _ in K), np.zeros(3)) / sum(s.volume for _, s, _, _ in K); print("iç içe", n, "AM", c.round())
    A_ = A.sase(); vA = sum(s.volume for _, s, _ in A_); cA = sum((np.array(tuple(s.center())) * s.volume for _, s, _ in A_), np.zeros(3)) / vA
    json.dump(dict(ust_kg=round(kg, 2), ust_AM=c.round(1).tolist(), alt_kg=round(vA * 2.7e-6, 2), alt_profil_kg=round(sum(s.volume for _, s, t in A_ if t == "profil") * 2.7e-6, 2), alt_AM=cA.round(1).tolist(), boru=[dict(ad=a, mm=round(l), kg=round(s.volume * 2.7e-6, 3)) for a, s, l, _ in K]), open(f"{A.KOK}/out/v13/ust_sase.json", "w"), indent=1, ensure_ascii=False)
    if "step" in sys.argv: bd.export_step(bd.Compound(children=[s for _, s, _, _ in K] + al, label="V13_sase_taslak"), f"{A.KOK}/out/v13/tam_sase_v13_taslak.step")
