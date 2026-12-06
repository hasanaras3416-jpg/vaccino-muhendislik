"""STEP'teki dolu Ø30 çubuklardan boru eksen segmentlerini çıkarır -> out/tubes.json
Her boru yüzeyi (silindir veya düz B-spline) üçgenlenir, PCA ile eksen doğrusu bulunur,
eşdoğrusal/çakışan parçalar birleştirilir."""
import json
import numpy as np
import build123d as bd

shp = bd.import_step("input/sase_dolu.step")
solids = sorted(shp.solids(), key=lambda s: -s.volume)
frame, battery = solids[0], solids[1]
extras = [s for s in solids[2:]]
lines = []
for body in [frame] + extras:
    for f in body.faces():
        if f.geom_type == bd.GeomType.PLANE:
            continue
        pts = np.array([tuple(v) for v in f.tessellate(0.2)[0]])
        c = pts.mean(0)
        u, s, vt = np.linalg.svd(pts - c)
        d = vt[0]
        t = (pts - c) @ d
        radial = np.linalg.norm((pts - c) - np.outer(t, d), axis=1)
        # boru yüzeyinin ekseni: radyal mesafe ~15 olmalı; ortalama merkez yüzeyin kendi ağırlık merkezi
        # (kısmi silindir yüzeylerinde c eksenden kayar) -> merkezi en küçük kareler ile 2B daire uydurarak düzelt
        e1 = vt[1]; e2 = vt[2]
        P2 = np.c_[(pts - c) @ e1, (pts - c) @ e2]
        A = np.c_[2*P2, np.ones(len(P2))]
        bvec = (P2**2).sum(1)
        sol, *_ = np.linalg.lstsq(A, bvec, rcond=None)
        cx, cy = sol[0], sol[1]; r = np.sqrt(sol[2] + cx**2 + cy**2)
        c2 = c + cx*e1 + cy*e2
        lines.append(dict(a=(c2 + d*t.min()).tolist(), b=(c2 + d*t.max()).tolist(), r=float(r), len=float(t.max()-t.min())))
print("tube faces:", len(lines), "r range", min(l['r'] for l in lines), max(l['r'] for l in lines))

# birleştir: aynı doğru üzerinde (açı<1°, mesafe<2mm) ve üst üste/bitişik
def merge(lines):
    L = [dict(a=np.array(l['a']), b=np.array(l['b'])) for l in lines]
    changed = True
    while changed:
        changed = False
        for i in range(len(L)):
            for j in range(i+1, len(L)):
                A, B = L[i], L[j]
                d1 = (A['b']-A['a']); n1 = d1/np.linalg.norm(d1)
                d2 = (B['b']-B['a']); n2 = d2/np.linalg.norm(d2)
                if abs(n1@n2) < np.cos(np.radians(1)): continue
                def dist(p): v = p - A['a']; return np.linalg.norm(v - (v@n1)*n1)
                if dist(B['a']) > 2 or dist(B['b']) > 2: continue
                ta = [0, d1@n1, (B['a']-A['a'])@n1, (B['b']-A['a'])@n1]
                if min(ta[2],ta[3]) > ta[1] + 5 or max(ta[2],ta[3]) < -5: continue
                lo, hi = min(ta), max(ta)
                L[i] = dict(a=A['a']+lo*n1, b=A['a']+hi*n1)
                del L[j]; changed = True; break
            if changed: break
    return L
M = merge(lines)
tubes = [dict(a=[round(x,1) for x in m['a']], b=[round(x,1) for x in m['b']], L=round(float(np.linalg.norm(m['b']-m['a'])),1)) for m in M]
tubes.sort(key=lambda t: (t['a'][0], t['a'][1]))
bb = battery.bounding_box()
json.dump(dict(tubes=tubes, battery=dict(min=list(bb.min), max=list(bb.max), vol=battery.volume),
               frame_solid_volume=frame.volume, extras_volume=sum(e.volume for e in extras)),
          open("out/tubes.json","w"), indent=1)
print("merged tubes:", len(tubes), "total surface length", round(sum(t['L'] for t in tubes)), "mm")
for i,t in enumerate(tubes): print(i, t['a'], t['b'], t['L'])
