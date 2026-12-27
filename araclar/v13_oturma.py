"""V13 birleşim denetimi: her profil/boru ucunun dış kenarı boyunca noktalar → komşu parçalara uzaklık. 0 = boşluksuz oturuyor.
cad run araclar/v13_oturma.py  → out/v13/oturma.json"""
import build123d as bd, os, sys, json, numpy as np; sys.path.insert(0, "src")
import alt_sase_v13 as A, ust_sase_v13 as U
AL = A.sase(); K = U.kati(); FL = U.flanslar(); TUM = [(a, s) for a, s, _ in AL] + [("UST " + a, s) for a, s, *_ in K] + [("UST " + a, s) for a, s in FL]
BB = [(a, s, s.bounding_box()) for a, s in TUM]; C = {k: (p, q) for k, p, q in U.cubuklar()}
def yakin(ad, p):
    v = bd.Vertex(*p); en = (99.0, "")
    for a, s, b in BB:
        if a == ad or any(p[i] < tuple(b.min)[i] - 6 or p[i] > tuple(b.max)[i] + 6 for i in range(3)): continue
        d = s.distance_to(v)
        if d < en[0]: en = (d, a)
        if d < 1e-3: break
    return en
R = []
def uc(ad, kati, p, u, x0, x1, dis):
    for nm, x in (("1", x0), ("2", x1)):
        N = []
        for e in kati.edges():
            m = e.position_at(.5); t = e.tangent_at(.5)
            if abs(np.dot(tuple(t), u)) > .9999: continue                      # eksene paralel kenar
            for w in np.linspace(.02, .98, max(4, min(16, int(e.length / 4)))):
                q = np.array(tuple(e.position_at(w))); s = (q - p) @ u
                if abs(s - x) > abs(s - (x0 + x1 - x)) or not dis(q): continue   # yakın uç, yalnız dış yüzey kenarı
                N.append(q)
        if not N: R.append((ad, nm, 99, "kenar yok")); continue
        D = [yakin(ad, q) for q in N]; g = max(D, key=lambda d: d[0]); R.append((ad, nm, round(g[0], 3), g[1], round(100 * np.mean([d[0] < .1 for d in D])), N[int(np.argmax([d[0] for d in D]))].round(1).tolist()))
for p in ([] if os.environ.get('VACCINO_UZ') else A.profiller()):
    dis = lambda q, p=p: max(abs((q - p.O) @ p.v) - p.a / 2, abs((q - p.O) @ p.w) - p.b / 2) > -.01
    uc(p.ad, p.kati(), p.O, p.u, p.x0, p.x1, dis)
for a, s, l, k in K:
    if k not in C: continue
    p, q = C[k]; u = (q - p) / np.linalg.norm(q - p); dis = lambda r, p=p, u=u: np.linalg.norm(np.cross(r - p, u)) > 14.99
    uc("UST " + a, s, p, u, 0, np.linalg.norm(q - p), dis)
kot = [r for r in R if r[2] > .1]; print(len(R), "uç denetlendi; boşluk > 0,1 mm:", len(kot)); [print("  ", *r) for r in sorted(kot, key=lambda r: -r[2])]
EKI = os.environ.get("VACCINO_UZ", "")
json.dump(dict(uc_sayisi=len(R), bosluklu=[list(map(str, r)) for r in kot], hepsi={f'{r[0]}|{r[1]}': [r[2], r[3], r[4] if len(r) > 4 else 0] for r in R if r[0].startswith('UST')}), open(f"out/v13/oturma{EKI}.json" if not EKI else f"{os.environ['OTDIR']}/ot{EKI}.json", "w"), indent=1, ensure_ascii=False)
