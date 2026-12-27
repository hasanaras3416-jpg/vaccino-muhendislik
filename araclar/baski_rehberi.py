import trimesh,numpy as np,sys,glob,os
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
def ciz(ax,f,az,el,renk):
    m=trimesh.load(f); v=m.vertices; a,e=np.radians(az),np.radians(el); d=np.array([np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)]); r=np.array([-np.sin(a),np.cos(a),0]); u=np.cross(d,r)
    n=m.face_normals; ok=n@d>0; t=m.triangles[ok]; dd=(t.mean(1)@d).argsort(); t=t[dd]; n=n[ok][dd]; L=np.array([.3,.25,.9]); L=.35*r+.55*u+.75*d; L/=np.linalg.norm(L); s=np.clip(.35+.65*(n@L),.2,1)[:,None]*np.array(renk)
    from matplotlib.collections import PolyCollection
    ax.add_collection(PolyCollection(np.stack([t@r,t@u],-1),facecolors=s,edgecolors=s,linewidths=.15)); p=np.stack([v@r,v@u],-1); ax.set_xlim(p[:,0].min()-3,p[:,0].max()+3); ax.set_ylim(p[:,1].min()-3,p[:,1].max()+3); ax.set_aspect("equal"); ax.axis("off"); return m.extents
if __name__=="__main__":
    F=[(f"1_SASE/SASE_TAM_1e12_TEK_PARCA",-60,28,"A) ŞASENİN TAMAMI, tek parça (1:12)"),("1_SASE/SASE_BUYUK_1e5_parca1_on",-60,28,"B1) Büyük şase, ön (1:5)"),("1_SASE/SASE_BUYUK_1e5_parca2_orta",-60,28,"B2) Büyük şase, orta"),("1_SASE/SASE_BUYUK_1e5_parca3_arka",-60,28,"B3) Büyük şase, arka"),
       ("2_TEKER_KOSESI_1e2/ON_KOSE_TOPLU_1e2",35,22,"C1) Ön teker köşesi, tek parça (1:2)"),("2_TEKER_KOSESI_1e2/ARKA_KOSE_TOPLU_1e2",35,22,"C2) Arka teker köşesi, tek parça (1:2)"),("3_PORYA_1e1/porya_on_govde",-60,45,"D1) Yeni ön porya gövdesi (1:1)"),("3_PORYA_1e1/porya_arka_govde",-60,45,"D2) Yeni arka porya gövdesi (1:1)"),("3_PORYA_1e1/ust_catal",-50,25,"D3) Üst çatal (1:1)"),("3_PORYA_1e1/alt_catal",-50,25,"D4) Alt çatal (1:1)")]
    fig=plt.figure(figsize=(16,15.5)); g=fig.add_gridspec(4,6,height_ratios=[1.35,1,1.15,.9]); yer=[g[0,:],g[1,:2],g[1,2:4],g[1,4:],g[2,:3],g[2,3:],g[3,:2],g[3,2:4],g[3,4],g[3,5]]
    for (f,az,el,t),y in zip(F,yer):
        ax=fig.add_subplot(y); e=ciz(ax,f"{sys.argv[1]}/{f}.stl",az,el,(.55,.7,.86) if f[0]=="1" else (.95,.62,.28) if f[0]=="2" else (.72,.76,.8)); ax.set_title(f"{t}\n{e[0]:.0f} × {e[1]:.0f} × {e[2]:.0f} mm",fontsize=12,weight="bold")
    fig.suptitle("Baskı rehberi: sergi için A ve C1 yeter",fontsize=19,weight="bold",y=.995); fig.tight_layout(); fig.savefig(sys.argv[2],dpi=110)
