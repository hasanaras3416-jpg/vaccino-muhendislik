import sys,os,glob,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build123d as bd, numpy as np
from yeniden import govde_yuzleri
from kur import oku
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing
f=glob.glob("f3d/29/*.smb")[0]
parca=[]
# çevre halkası
g=[g for g in govde_yuzleri(f) if len(g["faces"])==52][0]
fs=[]
for F in g["faces"]:
    ws=[bd.Wire.make_polygon([bd.Vector(*np.array(p)*10) for p in l["v"]],close=True) for l in F["loops"]]
    ws.sort(key=lambda w:-bd.Face(w).area); fs.append(bd.Face(ws[0],ws[1:]) if len(ws)>1 else bd.Face(ws[0]))
sew=BRepBuilderAPI_Sewing(1e-2); [sew.Add(x.wrapped) for x in fs]; sew.Perform()
sl=bd.Shape.cast(sew.SewedShape()).shells(); ss=sorted([bd.Solid(s) for s in sl],key=lambda s:-abs(s.volume))
halka=ss[0]-ss[1]; print("halka",round(halka.volume/1e3,1))
parca.append(("cevre_halkasi_30x50",halka))
for i,s in oku(f):
    bb=s.bounding_box()
    if bb.size.X>3000: continue   # takım gövdesi
    parca.append((f"cubuk_{i}",s))
comp=bd.Compound(children=[p[1] for p in parca])
for n,s in parca: s.label=n
bd.export_step(bd.Compound(children=[s for _,s in parca]),"alt_iskelet_kaptan.step")
json.dump([dict(ad=n,hacim_cm3=round(s.volume/1e3,1),bb=[round(v,1) for v in (tuple(s.bounding_box().min)+tuple(s.bounding_box().max))]) for n,s in parca],open("alt_iskelet_kaptan.json","w"),indent=1,ensure_ascii=False)
print(len(parca), round(sum(s.volume for _,s in parca)/1e3,1),"cm3", round(sum(s.volume for _,s in parca)*2.7e-6,2),"kg Al")
