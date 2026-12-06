"""Ekibin 174 cm sürücü modeli (Blender GLB) — şase koordinatında yüzey kabukları. Kaynak: input/surucu/surucu_{adc,mileage}.npz
(src/surucu_glb_hazirla.py üretir; yerleşim sabitleri orada). Kabuk = hacimsiz yüzey: kütle tablosuna girmez (sürücü 70 kg ayrı kalemde)."""
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
HERE = Path(__file__).resolve().parent

def kabuklar(surum="adc"):
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace
    from OCP.BRep import BRep_Builder
    from OCP.TopoDS import TopoDS_Compound
    from OCP.gp import gp_Pnt
    d = np.load(HERE / f"../input/surucu/surucu_{surum}.npz")
    adlar = sorted({k.split("__")[0] for k in d.files})
    out = []
    for ad in adlar:
        v, f, c = d[f"{ad}__v"], d[f"{ad}__f"], d[f"{ad}__c"]
        B = BRep_Builder(); comp = TopoDS_Compound(); B.MakeCompound(comp)
        P = [gp_Pnt(*map(float, p)) for p in v]
        for a, b, cc in f:
            if a == b or b == cc or a == cc: continue
            try:
                poly = BRepBuilderAPI_MakePolygon(P[a], P[b], P[cc], True)
                fc = BRepBuilderAPI_MakeFace(poly.Wire(), True)
                if fc.IsDone(): B.Add(comp, fc.Face())
            except Exception:
                pass
        s = bd.Compound(comp); s.label = f"surucu_{ad.replace('.', '_')}"; s.color = bd.Color(*[float(x) for x in c[:3]])
        out.append(s)
    return out

@model
def surucu_adc():
    return bd.Compound(children=kabuklar("adc"), label="surucu_adc")

@model
def surucu_mileage():
    return bd.Compound(children=kabuklar("mileage"), label="surucu_mileage")

@model
def surucu_adc_hafif():
    """Paylaşım için seyreltilmiş (~%12) ADC sürücüsü."""
    return bd.Compound(children=kabuklar("adc_hafif"), label="surucu_adc_hafif")

if __name__ == "__main__":
    for f in (surucu_adc, surucu_mileage): print(f.__name__, f().id)
