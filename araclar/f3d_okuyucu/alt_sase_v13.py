"""Kaptan + arkadaşın 26.12.26 alt şase f3d'si → STEP. Fusion bileşen dönüşümleri BREP'te yok:
z≈0'da duran kule gövdeleri, önizlemedeki simetriye göre eşinin aynasına taşınır [VARSAYIM, `big.png` önizlemesi]."""
import sys,os,glob,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build123d as bd, numpy as np
from yeniden import govde_yuzleri
from kur import oku
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing
f=sys.argv[1]; out=sys.argv[2]
g=[g for g in govde_yuzleri(f) if len(g["faces"])==52][0]
fs=[]
for F in g["faces"]:
    ws=[bd.Wire.make_polygon([bd.Vector(*np.array(p)*10) for p in l["v"]],close=True) for l in F["loops"]]
    ws.sort(key=lambda w:-bd.Face(w).area); fs.append(bd.Face(ws[0],ws[1:]) if len(ws)>1 else bd.Face(ws[0]))
sew=BRepBuilderAPI_Sewing(1e-2); [sew.Add(x.wrapped) for x in fs]; sew.Perform()
ss=sorted([bd.Solid(s) for s in bd.Shape.cast(sew.SewedShape()).shells()],key=lambda s:-abs(s.volume))
parca=[("halka_30x50",ss[0]-ss[1],"taban")]
gov=[(i,s) for i,s in oku(f) if s.bounding_box().size.X<3000]
duz=[]
for i,s in gov:
    bb=s.bounding_box(); zc=(bb.min.Z+bb.max.Z)/2
    if bb.max.Y>60 and abs(zc)<20 and bb.size.Z<40:
        es=[t for j,t in gov if j!=i and abs(t.bounding_box().min.X-bb.min.X)<1 and abs(t.bounding_box().max.Y-bb.max.Y)<1 and abs(abs((t.bounding_box().min.Z+t.bounding_box().max.Z)/2)-250)<5]
        sg=np.sign((es[0].bounding_box().min.Z+es[0].bounding_box().max.Z)/2)
        s=s.moved(bd.Location((0,0,-sg*250-zc))); duz.append((i,f"z0 → {-sg*250:+.0f}"))
    elif bb.max.Y>60 and bb.size.Z>400 and abs(zc)>5:
        s=s.moved(bd.Location((0,0,-zc))); duz.append((i,f"z kaçık {zc:+.0f} → 0"))
    parca.append((f"cubuk_{i}",s,"kule" if bb.max.Y>60 else "taban"))
bd.export_step(bd.Compound(children=[p[1] for p in parca]),out+".step")
bil=[dict(ad=n,grup=gr,hacim_cm3=round(s.volume/1e3,1),profil=("30x50" if round(s.volume/1e3,1) and abs(min(s.bounding_box().size.X,s.bounding_box().size.Y,s.bounding_box().size.Z)-50)<1 or n.startswith("halka") else "30x30"),bb=[round(v,1) for v in tuple(s.bounding_box().min)+tuple(s.bounding_box().max)]) for n,s,gr in parca]
json.dump(dict(duzeltmeler=duz,parcalar=bil,kutle_kg=round(sum(s.volume for _,s,_ in parca)*2.7e-6,2)),open(out+".json","w"),indent=1,ensure_ascii=False)
print(len(parca),"parça", round(sum(s.volume for _,s,_ in parca)*2.7e-6,2),"kg"); print(duz)
