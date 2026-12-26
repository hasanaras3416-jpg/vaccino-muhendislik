import build123d as bd, json, sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
s=bd.import_step(sys.argv[1]); hp=json.load(open("out/susp_kinematik.json"))
seg=[]
for e in s.edges():
    a,b=e.start_point(),e.end_point(); seg.append(((a.X,a.Y,a.Z),(b.X,b.Y,b.Z)))
fig,axs=plt.subplots(2,1,figsize=(16,11),gridspec_kw=dict(height_ratios=[1,1.1]))
for ax,(i,j,ad) in zip(axs,[(0,1,"Yandan (x–y)"),(0,2,"Üstten (x–z)")]):
    for a,b in seg: ax.plot([a[i],b[i]],[a[j],b[j]],c="#555",lw=.4)
    for k,c in (("on","tab:blue"),("arka","tab:red")):
        h=hp[k]["hardpoint"]
        for n,m in (("LF","o"),("LR","o"),("UF","^"),("UR","^"),("SH_U","s"),("SH_L","s")):
            for sg in ((1,-1) if j==2 else (1,)):
                ax.plot(h[n][i],h[n][j]*(sg if j==2 else 1),m,c=c,ms=6)
            ax.annotate(n,(h[n][i],h[n][j]),fontsize=7,color=c,xytext=(3,3),textcoords="offset points")
    if j==1: ax.axhline(-164,c="k",lw=.8); ax.text(0,-180,"zemin",fontsize=8)
    ax.set_aspect("equal"); ax.grid(alpha=.3); ax.set_title(ad)
fig.suptitle("V13 alt şase (26.12.26 f3d, kule kaçıklıkları simetriye göre düzeltildi) + V12 sert noktalar: ● alt pivot ▲ üst pivot ■ amortisör")
plt.tight_layout(); plt.savefig(sys.argv[2],dpi=100)
