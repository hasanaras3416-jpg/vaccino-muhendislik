import meshio, numpy as np
for yn in ("L1_yanal_dikey","L2_fren_boyuna"):
    m=meshio.read(f"sonuc_V7_catal44_kanatlar_tam__{yn}/result.vtu"); X=m.points; s=m.point_data["von_mises"]; x,y,z=X.T
    k=(z>15.5)&(np.abs(x)>=21.9)&(np.abs(x)<=28.1)
    kok=k&(z<=24)&(np.abs(y)<=25); uc=k&(np.hypot(y-15,z-32)<=12)
    sing=(np.hypot(np.abs(x)-22,np.abs(np.abs(y)-25))<3)
    i=np.argmax(np.where(k,s,0)); print(yn,"kulak maks",round(s[i],1),"@",X[i].round(1)," kök(HAZ, tekilden 3mm uzak)",round(s[kok&~sing].max(),1)," delik çevresi",round(s[uc].max(),1))
