# cad run --with meshio bolge.py
import meshio, numpy as np, glob, json
import os
out=json.load(open("bolge_ozet.json")) if os.path.exists("bolge_ozet.json") else {}
for d in sorted(glob.glob("sonuc_*")):
    if not os.path.exists(d+"/result.vtu"): continue
    m=meshio.read(d+"/result.vtu"); X=m.points; s=m.point_data["von_mises"]; ad=d[6:]
    x,y,z=X.T
    ray = (np.abs(z)<=15.01)&(np.abs(y)<=25.01)
    kulak = z>15.5
    if ad.startswith("V3") or ad.startswith("V4"): kulak = z>21.5
    kelepce = ((z>15.01)&(z<=21.01)) | ((np.abs(y)>25.01)&(z<=21.01))
    xc = 35.0 if ad.startswith("V1") else 0.0
    kurtagzi = ray & (z<-12) & (np.abs(x-xc)<=25)
    if ad.startswith(("V6","V7")):
        kulak = (z>15.5)&(np.abs(x)>=21.9)&(np.abs(x)<=28.1)&(np.abs(y)<=31.01)
        kelepce = (~ray)&(~kulak)
        ucuz = 3.0
    rayk = ray & ~kurtagzi & (np.abs(x)<=60)
    def st(msk, uzak=None):
        v=s[msk]; return dict(maks=round(float(v.max()),1), p99=round(float(np.percentile(v,99)),1)) if v.size else None
    tek = None
    if ad.startswith(("V6","V7")):   # tekil köşeden (kulak iç yüzü × ray üst/alt kenarı) 3 mm uzak
        d = np.minimum.reduce([np.hypot(np.abs(x)-22, np.abs(y)-25)+np.abs(z-15)*0, ])
        uz = (np.hypot(np.abs(np.abs(x)-22), np.abs(np.abs(y)-25)) > 3) | (np.abs(z-15) > 3)
        tek = dict(ray_3mm_uzak=st(rayk & uz), kulak_3mm_uzak=st(kulak & uz))
    out[ad]=dict(ray_kulak_bolgesi=st(rayk), kurtagzi=st(kurtagzi), kulak=st(kulak), kelepce=st(kelepce&~ray) if (ad.startswith(("V3","V4","V6"))) else None, tekilden_uzak=tek,
                 deplasman_maks=round(float(np.linalg.norm(m.point_data["displacement"],axis=1).max()),3))
    print(ad, out[ad])
json.dump(out,open("bolge_ozet.json","w"),indent=1)
