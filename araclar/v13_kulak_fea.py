"""V13 alt şase: salıncak iç pivot kulağı varyantları (26 Ara, kaptan: "kulaklar kaynak yerinden kırılır gibi, içi dolu kalın / U şeklinde bağlı değerlendirelim").
Yerel model: 30x50x2 ray (x boyunca, y dik, dış yan yüz z=+15), 30x30x2 enine boru (z<-15), bir kulak (çatal) pivot (y15, z32)."""
import build123d as bd, os, sys
OUT = "out/v13/kulak"
L = 360.0           # ray boyu
G = 24.0            # çatal aralığı (GE 10 E + ara burçlar) [VARSAYIM]
PY, PZ, R = 15.0, 32.0, 16.0

def kutu(x0, x1, y0, y1, z0, z1):
    return bd.Box(x1-x0, y1-y0, z1-z0).moved(bd.Location(((x0+x1)/2, (y0+y1)/2, (z0+z1)/2)))

def profil(x0, x1, w_y, w_z, t, yc=0, zc=0):          # x boyunca dikdörtgen boru
    return kutu(x0, x1, yc-w_y/2, yc+w_y/2, zc-w_z/2, zc+w_z/2) - kutu(x0-1, x1+1, yc-w_y/2+t, yc+w_y/2-t, zc-w_z/2+t, zc+w_z/2-t)

def ray():  return profil(-L/2, L/2, 50, 30, 2)
def enine(xc):   # 30x30x2, z boyunca, ray iç yüzünden içeri
    d = kutu(xc-15, xc+15, -15, 15, -215, -15) - kutu(xc-13, xc+13, -13, 13, -216, -14.99)
    return d

def kulak(xc, t, z0):
    """Tek kulak plakası (normal x): z0..PZ dikdörtgen + R yuvarlak uç, Ø10,2 delik."""
    sk = bd.Sketch() + bd.Rectangle(PZ - z0, 50 + (PY + R - 25)).moved(bd.Location(((z0+PZ)/2, (-25 + PY + R)/2)))
    sk += bd.Circle(R).moved(bd.Location((PZ, PY)))
    sk -= bd.Circle(5.1).moved(bd.Location((PZ, PY)))
    # sketch düzlemi: yerel x=z, yerel y=y ; ekstrüzyon x yönünde
    pl = bd.Plane(origin=(xc + t/2, 0, 0), x_dir=(0, 0, 1), z_dir=(-1, 0, 0))
    return bd.extrude(pl * sk, amount=t)

def enine50(xc):  # 30x50x2, ray ile aynı yükseklik (y ±25)
    return kutu(xc-15, xc+15, -25, 25, -215, -15) - kutu(xc-13, xc+13, -23, 23, -216, -14.99)

def varyant(ad):
    p = ray()
    if ad == "V1_ayri_kulak_kurtagzi_yaninda":        # mevcut durum: 5 mm ayrı kulaklar, enine boru 35 mm ötede
        t = 5.0; p += enine(35.0)
        for s in (-1, 1): p += kulak(s*(G/2 + t/2), t, 15.0)
    elif ad == "V2_ayri_kulak_enine_eksende":          # enine boru kulak ekseninde
        t = 6.0; p += enine(0.0)
        for s in (-1, 1): p += kulak(s*(G/2 + t/2), t, 15.0)
    elif ad == "V3_U_kelepce_6mm":                     # kaptan önerisi: U ile birbirine bağlı, rayı saran
        t = 6.0; p += enine(0.0); xa = G/2 + t + 15   # taban plakası kulakların 15 mm dışına taşar
        p += kutu(-xa, xa, -31, 31, 15, 21)            # yan taban plakası
        p += kutu(-xa, xa, 25, 31, -15, 21)            # üst sarma
        p += kutu(-xa, xa, -31, -25, -15, 21)          # alt sarma
        for s in (-1, 1): p += kulak(s*(G/2 + t/2), t, 21.0)
    elif ad == "V4_U_kelepce_dolu_10mm":               # içi dolu kalın kulak + U
        t = 10.0; p += enine(0.0); xa = G/2 + t + 15
        p += kutu(-xa, xa, -31, 31, 15, 21)
        p += kutu(-xa, xa, 25, 31, -15, 21)
        p += kutu(-xa, xa, -31, -25, -15, 21)
        for s in (-1, 1): p += kulak(s*(G/2 + t/2), t, 21.0)
    elif ad == "V5_U_kelepce_6mm_enine_30x50":         # V3 + pivot hizasındaki enine boru 30x50
        t = 6.0; p += enine50(0.0); xa = G/2 + t + 15
        p += kutu(-xa, xa, -31, 31, 15, 21)
        p += kutu(-xa, xa, 25, 31, -15, 21)
        p += kutu(-xa, xa, -31, -25, -15, 21)
        for s in (-1, 1): p += kulak(s*(G/2 + t/2), t, 21.0)
    elif ad == "V6_gercek_catal44_yan_plaka_kesik":     # alt_sase_v13 kelepçesi: çatal 44 (yuva 36), yan plaka kulak arasında kesik, enine 30x50
        t = 6.0; g = 44.0; p += enine50(0.0); xa = g/2 + t + 15
        u = kutu(-xa, xa, -31, 31, 15, 21) + kutu(-xa, xa, 25, 31, -15, 21) + kutu(-xa, xa, -31, -25, -15, 21)
        u -= kutu(-g/2, g/2, -32, 32, 14.99, 21.5)
        p += u
        for s in (-1, 1):
            xm = s*(g/2 + t/2)
            sk = bd.Sketch() + bd.Rectangle(PZ - 15.0, 62).moved(bd.Location(((15.0+PZ)/2, 0)))
            sk += bd.Circle(R).moved(bd.Location((PZ, PY))); sk -= bd.Circle(5.1).moved(bd.Location((PZ, PY)))
            pl = bd.Plane(origin=(xm + t/2, 0, 0), x_dir=(0, 0, 1), z_dir=(-1, 0, 0))
            p += bd.extrude(pl * sk, amount=t)
    elif ad == "V7_catal44_kanatlar_tam":               # V6 ama kanatlar tam; yalnız yan plakanın ortası (y ±25,5) kesik — yuva kanatlara değmez
        t = 6.0; g = 44.0; p += enine50(0.0); xa = g/2 + t + 15
        u = kutu(-xa, xa, -31, 31, 15, 21) + kutu(-xa, xa, 25, 31, -15, 21) + kutu(-xa, xa, -31, -25, -15, 21)
        u -= kutu(-g/2, g/2, -25.5, 25.5, 14.99, 21.5)
        p += u
        for s in (-1, 1):
            xm = s*(g/2 + t/2)
            sk = bd.Sketch() + bd.Rectangle(PZ - 15.0, 62).moved(bd.Location(((15.0+PZ)/2, 0)))
            sk += bd.Circle(R).moved(bd.Location((PZ, PY))); sk -= bd.Circle(5.1).moved(bd.Location((PZ, PY)))
            pl = bd.Plane(origin=(xm + t/2, 0, 0), x_dir=(0, 0, 1), z_dir=(-1, 0, 0))
            p += bd.extrude(pl * sk, amount=t)
    return p

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for ad in sys.argv[1:] or ["V1_ayri_kulak_kurtagzi_yaninda", "V2_ayri_kulak_enine_eksende", "V3_U_kelepce_6mm", "V4_U_kelepce_dolu_10mm"]:
        s = varyant(ad)
        s = s.clean() if hasattr(s, "clean") else s
        print(ad, len(s.solids()), round(s.volume/1e3, 1), "cm3", "kulak kütlesi yok")
        bd.export_step(s, f"{OUT}/{ad}.step")
