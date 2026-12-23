"""Alt salıncak ön Rev C FEA girdisi (23 Ara 2026): üretim geometrisi (GE 10 E iç yuva, coilover A gözü) tek katı STEP.
Ağ örülemediği için (19 Ara) parça ShapeFix + clean ile sadeleştirilir. Çalıştır: cad run araclar/alt_salincak_fea_v12.py"""
import sys
from pathlib import Path
import build123d as bd
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import on_kose_v11 as OK
from OCP.ShapeFix import ShapeFix_Shape, ShapeFix_Wireframe
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
p = next(q for q in OK.sabit_parcalar() if q.label == "alt_salincak_v11")
s = p.solids()[0] if len(p.solids()) == 1 else p
u = ShapeUpgrade_UnifySameDomain(s.wrapped, True, True, True); u.Build()
w = ShapeFix_Wireframe(u.Shape()); w.SetPrecision(0.05); w.ModeDropSmallEdges = True; w.FixSmallEdges(); w.FixWireGaps()
f = ShapeFix_Shape(w.Shape()); f.Perform()
q = bd.Solid(f.Shape()) if f.Shape().ShapeType().name == "TopAbs_SOLID" else bd.Shape.cast(f.Shape())
from OCP.BRepAlgoAPI import BRepAlgoAPI_Defeaturing
for esik in (0.5, 2.0, 5.0):                      # küçük kayma yüzlerini (≤ eşik mm²) kaldır: netgen bunlarda çöküyordu
    kucuk = [fc for fc in q.faces() if fc.area < esik]
    if not kucuk: continue
    d = BRepAlgoAPI_Defeaturing(); d.SetShape(q.wrapped)
    for fc in kucuk: d.AddFaceToRemove(fc.wrapped)
    d.SetRunParallel(False); d.Build()
    if d.IsDone():
        r = bd.Shape.cast(d.Shape()); r = r.solids()[0] if len(r.solids()) == 1 else r
        if abs(r.volume - q.volume) < 0.002 * q.volume: q = r; print("defeature", esik, len(kucuk), "→ yüz", len(q.faces()), "hacim", round(q.volume))
        else: print("defeature reddedildi (hacim)", esik, r.volume)
    else: print("defeature olmadı", esik)
q.label = "alt_salincak_revc"
print("hacim", s.volume, q.volume, "yüz", len(s.faces()), len(q.faces()))
bd.export_step(q, str(ROOT / "out/fea_v12/revc/alt_salincak_revc.step"))
