"""LX200 diski (Ø170, 4 mm) + taslak kaliper zarfı: disk düzlemi içeri kaydırıldıkça porya ve salıncaklara en dar boşluk, ±40 mm × direksiyon.
uv run --with numpy,scipy,trimesh,networkx,manifold3d python3 araclar/disk_bosluk.py PORYA.npz T.npz"""
import sys, json, trimesh, numpy as np, manifold3d as mf
from scipy.spatial import ConvexHull
sys.path[:0] = ["araclar", "src"]; import mafsal_aci as MA; from suspansiyon import align
def man(v, t):
    q = trimesh.Trimesh(v, t, process=True); q.merge_vertices(digits_vertex=4); m = mf.Mesh(np.asarray(q.vertices, np.float32), np.asarray(q.faces, np.uint32)); m.merge(); x = mf.Manifold(m); assert x.status() == mf.Error.NoError, x.status(); return x
P, T = np.load(sys.argv[1]), np.load(sys.argv[2]); M = mf.Manifold
pa = lambda z, k: man(z[k + "|v"], z[k + "|t"])
def zc(x, y, r, a, b): return M.cylinder(b - a, r, r, 96).translate((x, y, a))
def levha(L, a, b): q = np.vstack([np.c_[x + r * np.cos(t), y + r * np.sin(t)] for x, y, r in L for t in [np.linspace(0, 2 * np.pi, 48, endpoint=False)]]); return mf.CrossSection([q[ConvexHull(q).vertices]]).extrude(b - a).translate((0, 0, a))
for ad in ("on", "arka"):
    k = MA.Kose(ad); h = k.h; x0, y0 = h["WC"][:2]; s = 1 if ad == "on" else -1
    por = {a: pa(P, f"porya_{a}_{ad}_sol") for a in ("govde", "ust_catal", "alt_catal")}
    kol = {a: pa(T, f"{a}_salincak_{ad}_sol") for a in ("alt", "ust")}; co = [q for q in T.files if q.startswith(f"coilover") and f"_{ad}_sol" in q and q.endswith("|v")]; rt = pa(T, "rot_on_sol") if ad == "on" else None
    X = lambda R, o, o2: np.c_[R, o2 - R @ o]
    poz = [k.poz_yay(dy, r) for dy in (-40, -25, 0, 25, 40) for r in ((-MA.KREMAYER_YARIM, 0, MA.KREMAYER_YARIM) if ad == "on" else (0,))]
    for dis in (494.3, 493.3, 492.3, 491.3, 490.3):                        # diskin tekere bakan yüzü (araç z); V13 bugün 494,3
        d = zc(x0, y0, 85, dis - 4, dis)
        # kaliper zarfı (makettekiyle aynı temsili ölçü; her yöne +2 mm): piston dışta, köprü, iç çene
        kx = lambda a: x0 + s * a
        kl = M.batch_boolean([zc(kx(72), y0, 25, dis + 9, dis + 53), levha([(kx(97), y0 - 22, 9), (kx(97), y0 + 22, 9)], dis - 33, dis + 36), levha([(kx(97), y0 - 22, 9), (kx(97), y0 + 22, 9), (kx(60), y0 - 21, 8), (kx(60), y0 + 21, 8)], dis - 33, dis - 11), zc(kx(92), y0 + 38, 10, dis - 6, dis + 54), zc(kx(92), y0 - 38, 10, dis - 6, dis + 54)], mf.OpType.Add)
        o = {"disk-" + a: round(d.min_gap(m, 15), 2) for a, m in por.items()} | {"kaliper-" + a: round(kl.min_gap(m, 15), 2) for a, m in por.items()}
        for p in poz:
            A = dict(alt=X(p["Ra"], h["LF"], h["LF"]), ust=X(p["Rb"], h["UF"], h["UF"])); Q = X(p["R"], h["LBJ"], p["T"](h["LBJ"])); dd, kk = d.transform(Q), kl.transform(Q)
            for a in kol:
                m = kol[a].transform(A[a])
                for n, g in (("disk", dd), ("kaliper", kk)): q = f"{n}-{a} salıncak"; o[q] = min(o.get(q, 99), round(g.min_gap(m, 15), 2))
        print(ad, "disk dış yüz", dis, o, flush=True)
