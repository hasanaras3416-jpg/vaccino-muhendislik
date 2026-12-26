import sys,glob,json,numpy as np; sys.path.insert(0,"sab")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Rectangle
from yeniden import govde_yuzleri
keep=[d["ad"] for d in json.load(open("alt_iskelet_kaptan.json"))]
ids={int(k.split("_")[1]) for k in keep if k.startswith("cubuk")}
pol=[]
for g in govde_yuzleri(glob.glob("f3d/29/*.smb")[0]):
    if not (g["i"] in ids or len(g["faces"])==52): continue
    if len(g["faces"])==52 and g["i"]!=52: continue
    ytop=max(p[1] for f in g["faces"] for l in f["loops"] for p in l["v"])
    for f in g["faces"]:
        V=[np.array(l["v"])*10 for l in f["loops"]]
        if np.ptp(V[0][:,1])<1e-3 and abs(V[0][0,1]-ytop*10)<1e-3:
            pol.append([v[:,[0,2]].tolist() for v in V])
hp=json.load(open("/home/user/vaccino-muhendislik/out/susp_kinematik.json"))
fig,ax=plt.subplots(figsize=(16,8))
for p in pol:
    if len(p)>1:
        ax.add_patch(Polygon(p[0],closed=True,fc="#cfd6de",ec="#333",lw=.6,zorder=0))
        for q in p[1:]: ax.add_patch(Polygon(q,closed=True,fc="white",ec="#333",lw=.4,zorder=0.1))
    else: ax.add_patch(Polygon(p[0],closed=True,fc="#cfd6de",ec="#333",lw=.6,zorder=1))
for k,c in (("on","tab:blue"),("arka","tab:red")):
    h=hp[k]["hardpoint"]
    for sg in (1,-1):
        P=lambda n:(h[n][0],sg*h[n][2])
        for a in ("LF","LR"): ax.plot(*P(a),"o",c=c,ms=7); ax.plot([P(a)[0],P("LBJ")[0]],[P(a)[1],P("LBJ")[1]],c=c,lw=2)
        ax.plot(*P("SH_L"),"s",c="k",ms=5)
        wc=h["WC"]; ax.add_patch(Rectangle((wc[0]-270,sg*wc[2]-45),540,90,fc="none",ec=c,ls="--"))
        for a in ("LF","LR"): ax.annotate(f"{a} x{h[a][0]:.0f}",P(a),xytext=(P(a)[0]-50,P(a)[1]+sg*(55)),fontsize=8,color=c)
ax.set_aspect("equal"); ax.set_xlim(-100,2950); ax.set_ylim(-700,700); ax.grid(alpha=.3)
ax.set_title("Kaptanın 30x50 alt iskeleti (üstten; x geri, z sol; mm) + V12 alt salıncak iç pivotları LF/LR, rotil, amortisör alt (■), teker")
plt.tight_layout(); plt.savefig("cerceve_pivot_ust.png",dpi=110)
