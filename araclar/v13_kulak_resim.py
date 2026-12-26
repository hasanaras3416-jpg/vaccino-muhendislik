import build123d as bd, sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig=plt.figure(figsize=(14,6))
for k,(f,bas) in enumerate([("out/v13/kulak/V2_ayri_kulak_enine_eksende.step","Ayrı plaka kulak (V1/V2)"),("out/v13/kulak/V5_U_kelepce_6mm_enine_30x50.step","U kelepçe 6 mm + enine 30×50 (V5, öneri)")]):
    ax=fig.add_subplot(1,2,k+1,projection="3d"); s=bd.import_step(f)
    for e in s.edges():
        pts=[e.position_at(t) for t in np.linspace(0,1,12 if e.geom_type!="LINE" else 2)]
        ax.plot([p.X for p in pts],[p.Z for p in pts],[p.Y for p in pts],c="#333",lw=.6)
    ax.set_xlim(-90,90); ax.set_ylim(-120,60); ax.set_zlim(-60,60); ax.set_box_aspect((180,180,120))
    ax.view_init(25,-55); ax.set_title(bas); ax.set_xlabel("x (ray boyu)"); ax.set_ylabel("z (dışa)"); ax.set_zlabel("y")
plt.tight_layout(); plt.savefig("out/v13/kulak/kulak_varyant_resim.png",dpi=110)
