"""V12 kabuk STEP → ince ağ + gerçek yüzey normalleri (npz). cad run araclar/v13_kabuk_ag.py KLASOR (KLASOR/v12step/…kabuk_panelleri.step → KLASOR/ekk/kabuk.npz)"""
import build123d as bd, numpy as np, sys
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.TopLoc import TopLoc_Location
from OCP.BRep import BRep_Tool
from OCP.BRepLib import BRepLib
from OCP.TopAbs import TopAbs_REVERSED
S=sys.argv[1]; g=bd.import_step(S+"/v12step/Vaccino_v12_02a_kabuk_panelleri.step"); O={}
def yap(c,ad):
    if c.children: [yap(x,ad if not x.label else x.label) for x in c.children]; return
    BRepMesh_IncrementalMesh(c.wrapped,.6,False,.12,True); V,N,T=[],[],[]; n0=0
    for f in c.faces():
        l=TopLoc_Location(); t=BRep_Tool.Triangulation_s(f.wrapped,l)
        if t is None: continue
        t.ComputeNormals(); tr=l.Transformation(); r=f.wrapped.Orientation()==TopAbs_REVERSED
        for i in range(1,t.NbNodes()+1):
            p=t.Node(i).Transformed(tr); d=t.Normal(i).Transformed(tr); V.append((p.X(),p.Y(),p.Z())); s=-1 if r else 1; N.append((s*d.X(),s*d.Y(),s*d.Z()))
        for i in range(1,t.NbTriangles()+1):
            a,b,q=t.Triangle(i).Get(); T.append((n0+a-1,n0+(q if r else b)-1,n0+(b if r else q)-1))
        n0+=t.NbNodes()
    if T: k=f"{ad}_{len(O)//3}"; O[k+"|v"]=np.array(V,np.float32); O[k+"|t"]=np.array(T,np.uint32); O[k+"|n"]=np.array(N,np.float32)
yap(g,"kabuk"); np.savez_compressed(S+"/ekk/kabuk.npz",**O); print(len(O)//3, sum(len(v) for k,v in O.items() if k.endswith("|t")))
