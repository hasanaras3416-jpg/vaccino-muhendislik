"""Dört salıncak, doğru iz (susp_kinematik_v5, rotil +35 mm) + arka uç Rev H. cad run --with netgen-mesher araclar/salincak_fea_v13.py {on|arka} {alt|ust}
Yük: porya yükleri (araclar/porya_yuk_revh.py) en kötü üç durum; iç pivot delikleri sabit; amortisör kuvveti pivot ekseni momentinden. E355+N 355 MPa."""
import sys, json, subprocess, os, re, numpy as np, build123d as bd; sys.path[:0] = ["src"]
ad, ki = sys.argv[1:3]; O = "out/v13/porya/salincak"; os.makedirs(O, exist_ok=True); D = json.load(open("out/susp_kinematik_v5.json")); h = {k: np.array(v, float) for k, v in D[ad]["hardpoint"].items()}; Y = json.load(open("out/v13/porya/yukler.json"))
if ad == "on":
    import on_kose_v11 as OK; s = next(p for p in OK.sabit_parcalar() if p.label.startswith(f"{ki}_salincak")); s = s.solids()[0]
else: s = bd.import_step(f"out/v13/porya/arka_{ki}_salincak_revH.step").solids()[0]
from OCP.ShapeFix import ShapeFix_Shape, ShapeFix_Wireframe
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.BRepAlgoAPI import BRepAlgoAPI_Defeaturing
u = ShapeUpgrade_UnifySameDomain(s.wrapped, True, True, True); u.Build(); w = ShapeFix_Wireframe(u.Shape()); w.SetPrecision(0.05); w.ModeDropSmallEdges = True; w.FixSmallEdges(); w.FixWireGaps()
f = ShapeFix_Shape(w.Shape()); f.Perform(); q = bd.Shape.cast(f.Shape()); q = q.solids()[0]
for esik in (0.5, 2.0, 5.0):
    k = [x for x in q.faces() if x.area < esik]
    if not k: continue
    d = BRepAlgoAPI_Defeaturing(); d.SetShape(q.wrapped); [d.AddFaceToRemove(x.wrapped) for x in k]; d.SetRunParallel(False); d.Build()
    if d.IsDone():
        r = bd.Shape.cast(d.Shape()).solids()
        if len(r) == 1 and abs(r[0].volume - q.volume) < .002 * q.volume: q = r[0]
q.label = "kol"; F = f"{O}/{ki}_{ad}.step"; bd.export_step(q, F); print(ad, ki, "hacim", round(s.volume), round(q.volume), "kısa kenar", sorted(round(e.length, 2) for e in q.edges())[:4])
yz = json.loads(subprocess.run(["cad", "step", "solve", F, "--json"], capture_output=True, text=True).stdout)["faces"]; sl = [(x["ref"], x["area_mm2"], np.array(x["center_mm"])) for x in yz if x["surface"] == "cylinder"]
yak = lambda p, r, a, b: [x[0] for x in sl if np.linalg.norm(x[2] - p) < r and a < x[1] < b]
P1, P2, J = ("LF", "LR", "LBJ") if ki == "alt" else ("UF", "UR", "UBJ"); piv = yak(h[P1], 6, 1900, 2400) + yak(h[P2], 6, 1900, 2400); lb = yak(h[J], 6, 700, 1300); sh = yak(h["SH_L"], 25, 100, 145) if ki == "alt" else []
assert len(piv) >= 2 and lb and (ki == "ust" or len(sh) == 2), (piv, lb, sh, [(x[1], x[2].round().tolist()) for x in sl])
e = h[P2] - h[P1]; e /= np.linalg.norm(e); us = h["SH_U"] - h["SH_L"]; us /= np.linalg.norm(us)
for du in (("3g_cukur+0.8g_fren", "3g+1.2g_yanal", "1g_fren") if ki == "alt" else ("1g_fren", "1.2g_viraj_dis")):
    Fk = -np.array(Y[f"{ad}|{du}"][J]); L = [dict(faces=lb, type="force", vector_N=Fk.round(1).tolist())]; c = 0
    if ki == "alt": c = -np.dot(np.cross(h[J] - h[P1], Fk), e) / np.dot(np.cross(h["SH_L"] - h[P1], us), e); L.append(dict(faces=sh, type="force", vector_N=(c * us).round(1).tolist()))
    st = dict(material=dict(name="E355+N", E_MPa=210000, nu=.3, yield_MPa=355), margin=1.01, fixtures=[dict(faces=piv, type="fixed")], loads=L, mesh=dict(size_mm=5 if ki == "alt" else 4)); o = f"{O}/{ki}_{ad}_{re.sub('[^0-9a-z.]', '_', du)}"; os.makedirs(o, exist_ok=True); json.dump(st, open(o + "/c.json", "w"))
    d = json.loads(subprocess.run(["cad", "step", "solve", F, "--study", o + "/c.json", "--out", o, "--json"], capture_output=True, text=True).stdout or "{}"); m = d.get("measurements", {})
    print(ad, ki, du, "amortisör", round(c), (d.get("error") or "")[:60], {k: m.get(k) for k in ("max_von_mises_MPa", "max_von_mises_at_mm", "safety_factor", "max_displacement_mm")}, flush=True)
