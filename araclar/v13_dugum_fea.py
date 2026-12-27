"""V13 Rev B düğüm FEA'sı: gerçek parçalar birleştirilir, gerçek pivot yükü (out/v13/pivot_yukleri.json). cad run araclar/v13_dugum_fea.py [N1 N2 N3]"""
import sys, json, os; sys.path.insert(0, "src")
import build123d as bd, numpy as np, alt_sase_v13 as A
A.dikmede = lambda *a: True; _dk = A.dis_kulak; A.dis_kulak = lambda *a, cent=None, **k: _dk(*a, **k)     # FEA: yuva ve köşe boşluğu kaynakla dolu sayılır (kulak kanat ucuna 3 mm gömülü tek parça)
Y = json.load(open("out/v13/pivot_yukleri.json")); O = "out/v13/dugum"; ZA = "arka|3g_cukur+0.8g_fren"; ZO = "on|3g_cukur+0.8g_fren"
K = lambda x0, x1, y0, y1, z0, z1: bd.Box(x1-x0, y1-y0, z1-z0).moved(bd.Location(((x0+x1)/2, (y0+y1)/2, (z0+z1)/2)))
DUG = {"N1_arka_LF": (K(2240, 2540, -60, 110, 120, 330), ["cerceve_arka_yan_sol", "enine_x2385_pivot", "arka_dikme_x2410_sol", "plk_arka_LF_sol"], [("LF", ZA, (2385,))]),
       "N2_arka_ust": (K(2165, 2600, 100, 330, 120, 330), ["arka_yan_kiris_sol", "arka_ust_enine_x2385", "arka_dikme_x2410_sol", "arka_dikme_x2280_sol", "plk_arka_UF_sol", "plk_arka_amortisor_sol"], [("SH_U", ZA, (2341.6,)), ("UF", ZA, (2385,))]),
       "N3_on_ust": (K(380, 579, 100, 330, 120, 330), ["on_ust_ray_sol", "on_ust_enine_x483", "on_dikme_x395_sol", "on_dikme_x550_sol", "plk_on_UR_sol", "plk_on_amortisor_sol"], [("SH_U", ZO, (483.2,)), ("UR", ZO, (525,))])}
if __name__ == "__main__":
    P = {a: s for a, s, t in A.sase()}
    for n in sys.argv[1:] or DUG:
        kut, on, yuk = DUG[n]; par = {a: (s & kut) for a, s in P.items() if a.startswith(tuple(on))}
        t = None; L = {}
        for a, s in par.items():
            s = s.solids()[0]
            if "amortisor" in a and "kulak" in a:          # eğik kulak ↔ plaka arası kaynak dolgusu (≤2 mm)
                yk = 205.0 if "on_ust" not in n else 209.0; yk = 205.0 if n.startswith("N2") else 209.0
                alt_ = (s & K(0, 4000, 0, yk - 4, -400, 400)).solids()[0]; f = max((q for q in alt_.faces() if abs(q.center().Y - (yk - 4)) < .01), key=lambda q: q.area)
                s = (alt_ + bd.extrude(f, amount=5, dir=(0, 1, 0))).solids()[0]
            L[a] = s; t = s if t is None else t + s
        t = t.clean(); assert len(t.solids()) == 1, len(t.solids()); s = t.solids()[0]
        s = bd.Solid(s.wrapped); bd.export_step(s, f"{O}/{n}.step")
        # kaynak çizgileri: bir parçanın başka parça yüzeyine oturan kenarları
        W = []; ad = list(L)
        for a in ad:
            for b in ad:
                if a == b or not (L[a].bounding_box().min.X - 1 < L[b].bounding_box().max.X and L[b].bounding_box().min.X - 1 < L[a].bounding_box().max.X): continue
                for e in L[a].edges():
                    for u in np.linspace(0, 1, max(3, int(e.length / 1.5))):
                        p = e.position_at(u)
                        if L[b].distance_to(bd.Vertex(p)) < 0.02: W.append([p.X, p.Y, p.Z])
        json.dump(dict(kaynak=np.round(W, 2).tolist(), kutular={a: [list(q.bounding_box().min), list(q.bounding_box().max)] for a, q in L.items()},
                       yuk=[dict(nokta=k, durum=d, F=Y[d][k]) for k, d, _ in yuk]), open(f"{O}/{n}.json", "w"))
        print(n, round(s.volume / 1e3, 1), "cm3 kaynak nok.", len(W))
