# cad run --with meshio bolge.py
import meshio, numpy as np, glob, json
out={}
for d in sorted(glob.glob("sonuc_*")):
    m=meshio.read(d+"/result.vtu"); X=m.points; s=m.point_data["von_mises"]; ad=d[6:]
    x,y,z=X.T
    ray = (np.abs(z)<=15.01)&(np.abs(y)<=25.01)
    kulak = z>15.5
    if ad.startswith("V3") or ad.startswith("V4"): kulak = z>21.5
    kelepce = ((z>15.01)&(z<=21.01)) | ((np.abs(y)>25.01)&(z<=21.01))
    xc = 35.0 if ad.startswith("V1") else 0.0
    kurtagzi = ray & (z<-12) & (np.abs(x-xc)<=25)
    rayk = ray & ~kurtagzi & (np.abs(x)<=60)
    def st(msk, uzak=None):
        v=s[msk]; return dict(maks=round(float(v.max()),1), p99=round(float(np.percentile(v,99)),1)) if v.size else None
    out[ad]=dict(ray_kulak_bolgesi=st(rayk), kurtagzi=st(kurtagzi), kulak=st(kulak), kelepce=st(kelepce&~ray) if (ad.startswith("V3") or ad.startswith("V4")) else None,
                 deplasman_maks=round(float(np.linalg.norm(m.point_data["displacement"],axis=1).max()),3))
    print(ad, out[ad])
json.dump(out,open("bolge_ozet.json","w"),indent=1)
