import build123d as bd, sys, glob, os, json, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from yeniden import govde_yuzleri
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing, BRepBuilderAPI_MakeSolid
from OCP.TopoDS import TopoDS
from OCP.ShapeFix import ShapeFix_Solid
def solid(g):
    fs=[]
    for f in g["faces"]:
        ws=[bd.Wire.make_polygon([bd.Vector(*np.array(p)*10) for p in l["v"]],close=True) for l in f["loops"]]
        # en büyük döngü dış
        ws.sort(key=lambda w:-bd.Face(w).area)
        fs.append(bd.Face(ws[0],ws[1:]) if len(ws)>1 else bd.Face(ws[0]))
    sew=BRepBuilderAPI_Sewing(1e-2)
    for f in fs: sew.Add(f.wrapped)
    sew.Perform(); sh=bd.Shape.cast(sew.SewedShape())
    sl=sh.shells()
    if len(sl)!=1: return None
    try:
        s=bd.Solid(sl[0])
        if s.volume<0: s=bd.Solid(s.wrapped.Reversed())
        return s if s.is_valid else None
    except Exception: return None
def oku(path):
    out=[];seen=set()
    for g in govde_yuzleri(path):
        if len(g["faces"])<6: continue
        key=tuple(sorted(tuple(np.round(p,2)) for f in g["faces"] for l in f["loops"] for p in l["v"]))
        if key in seen: continue
        seen.add(key); s=solid(g)
        if s is not None and s.volume>1: out.append((g["i"],s))
    return out
if __name__=="__main__":
    for path in sys.argv[1:]:
        r=oku(path); print(path,len(r))
        for i,s in r:
            bb=s.bounding_box(); print(" ",i,round(s.volume/1e3,1),"cm3",[round(v,1) for v in (bb.min.X,bb.min.Y,bb.min.Z,bb.max.X,bb.max.Y,bb.max.Z)])
