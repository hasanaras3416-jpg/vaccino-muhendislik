"""v3 şase kütle ve ağırlık merkezi: Ø30x2 boruların mesh birleşimi (manifold3d).
Dış birleşim − iç birleşim. 96 segmentli silindirler alan oranı ile düzeltilir.
Düğüm küreleri ile/olmadan iki değer verilir (gerçek kopyalı kaynaklı birleşim arada)."""
import json, numpy as np, manifold3d as mf
import sys
G = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "out/v3_graph.json")); N = np.array(G["nodes"]); M = G["members"]; grp = G["groups"]
SEG = 96; RHO = 2.70e-6
corr = 1 / (SEG / (2*np.pi) * np.sin(2*np.pi/SEG))  # çokgen→daire alan düzeltmesi
def cyl(a, b, r):
    d = b - a; L = np.linalg.norm(d); z = d / L
    c = mf.Manifold.cylinder(L, r, r, SEG)
    x = np.cross(z, [0, 0, 1.0]); 
    if np.linalg.norm(x) < 1e-9: R = np.eye(3) if z[2] > 0 else np.diag([1, -1, -1])
    else:
        x /= np.linalg.norm(x); y = np.cross(z, x); R = np.column_stack([x, y, z])  # yerel z -> d
        # columns: images of local x,y,z
    T = np.column_stack([R, a]).tolist()
    return c.transform(T)
def props(man):
    mesh = man.to_mesh(); V = np.array(mesh.vert_properties)[:, :3]; F = np.array(mesh.tri_verts)
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    vol6 = np.einsum("ij,ij->i", a, np.cross(b, c)); vol = vol6.sum() / 6
    cen = ((a + b + c) * vol6[:, None]).sum(0) / (24 * vol)
    return vol, cen
def frame(sel, spheres):
    outs = [cyl(N[i], N[j], 15) for k, (i, j) in enumerate(M) if sel(grp[k])]
    ins = [cyl(N[i], N[j], 13) for k, (i, j) in enumerate(M) if sel(grp[k])]
    if spheres:
        used = sorted({i for k, m in enumerate(M) if sel(grp[k]) for i in m})
        outs += [mf.Manifold.sphere(15, SEG).translate(N[i].tolist()) for i in used]
        ins += [mf.Manifold.sphere(13, SEG).translate(N[i].tolist()) for i in used]
    return mf.Manifold.batch_boolean(outs, mf.OpType.Add) - mf.Manifold.batch_boolean(ins, mf.OpType.Add)
res = {}
for label, sel in (("STEP (mevcut)", lambda g: g == "mevcut"), ("v3 tam", lambda g: True),
                   ("v3 koltuk rayı hariç", lambda g: not g.startswith("D11"))):
    vals = []
    for sp in (False, True):
        v, c = props(frame(sel, sp)); vals.append((v*corr*RHO, c))
    kg = [round(x[0], 2) for x in vals]; c = vals[0][1]
    L = sum(np.linalg.norm(N[j]-N[i]) for k, (i, j) in enumerate(M) if sel(grp[k]))
    res[label] = dict(kg_kuresiz=kg[0], kg_kureli=kg[1], eksen_m=round(L/1000, 2), AM=c.round(0).tolist())
    print(label, res[label])
# doğrulama: tek boru 1 m analitik
v, _ = props(cyl(np.zeros(3), np.array([1000., 0, 0]), 15) - cyl(np.zeros(3), np.array([1000., 0, 0]), 13))
print("öz-test 1 m boru:", round(v*corr*RHO, 4), "kg (analitik", round(np.pi*(15**2-13**2)*1000*RHO, 4), ")")
json.dump(res, open(sys.argv[2] if len(sys.argv) > 2 else "out/kutle_v3.json", "w"), ensure_ascii=False, indent=1)
