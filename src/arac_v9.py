"""Vaccino v9 (7 Ara 2026, DEVIR/12): v8 montajı + v9 kabuk (gt_kabuk_cad: A direği, derzler, silecek, sinyaller, kapı kolları,
iç çamurluklar) + aletsiz sökülen bagaj paneli (arka cam, 4 çeyrek tur kelebek mandal, mandal yuvaları şasenin üst arka borularına
kelepçeli; Madde 46h) + tavan ön Dzus bağlantısı ön camdan A direğine alındı.
Çalıştır: cad run src/arac_v9.py  ·  mekanik STEP: cad run src/arac_v9.py --mekanik  (kabuk STEP: VACCINO_KABUK_YUZEY=1, bkz. DEVIR/07 madde 12)"""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_v8 as A8
GK = A8.GK

# ---------------- bağlantılar: v8 listesi, tavan ön Dzus'u ön cam yerine A direğine (yatık ayak)
_baglantilar_v8 = A8.baglantilar
def baglantilar_v9():
    Y = (0, 1, 0)
    out = []
    for q in _baglantilar_v8():
        if "kabin_ust_on_" not in (q.label or ""): out.append(q)
    for sz, t in ((1, "sol"), (-1, "sag")):
        try: out += A8.ayak(f"kabin_ust_on_{t}", (1560, 850, sz * 300), (0, 0.2, sz), "dzus")
        except Exception as e: print("A direği bağlantısı atlandı", t, e)
    return out
A8.baglantilar = baglantilar_v9

# ---------------- bagaj paneli (arka cam) mandalları: üst arka borular 31→35 ((2150,885,±250) → (2680,722,±225), Ø30)
BORU_A, BORU_B, BORU_R = np.array([2150.0, 885.0, 250.0]), np.array([2680.0, 722.0, 225.0]), 15.0
MANDAL_X = (2330.0, 2600.0)

def _boru(x, sz):
    t = (x - BORU_A[0]) / (BORU_B[0] - BORU_A[0]); p = BORU_A + t * (BORU_B - BORU_A); p[2] *= sz
    d = BORU_B - BORU_A; d[2] *= sz
    return p, d / np.linalg.norm(d)

def bagaj_mandallari():
    """Her biri: kelebek başlı çeyrek tur mandal (cam üstünde baş + mil) ve boruya kelepçeli yuva (kelepçe + dikme).
    Cam (5 mm) mil için Ø9 delinir; mil Ø8. Panel elle, aletsiz sökülür."""
    out = []; i = 0
    for x in MANDAL_X:
        for sz in (1, -1):
            i += 1
            p, d = _boru(x, sz)
            yg = GK.y_ust(x, p[2])                                    # cam dış yüzü (gövde dış yüzü)
            if yg is None: print("mandal yüzeyi bulunamadı", x, sz); continue
            komsu = [GK.y_ust(x + dx, p[2] + dz) for dx, dz in ((14, 0), (-14, 0), (0, 14), (0, -14))]
            egim = max(abs(k - yg) for k in komsu if k is not None) / 14.0      # cam eğimi (dy/dr)
            ust = yg + 13.0 * egim + 0.5                                        # baş, camın yüksek kenarına değmesin
            cam_alt = yg - 5.0 * np.sqrt(1 + egim ** 2) - 9.0 * egim            # dikme üstü camın alçak kenarının altında
            # yuva: boruyu saran kelepçe + cam altına 1 mm kalacak dikme
            pl = bd.Plane(origin=tuple(p - d * 11), z_dir=tuple(d))
            kel = bd.Solid.make_cylinder(BORU_R + 5, 22, pl) - bd.Solid.make_cylinder(BORU_R, 22, pl)
            dik = GK._silindir((x, p[1], p[2]), (x, cam_alt - 1.0, p[2]), 9.0) - bd.Solid.make_cylinder(BORU_R, 60, bd.Plane(origin=tuple(p - d * 30), z_dir=tuple(d)))
            yv = kel + dik; yv.label, yv.color = f"bagaj_mandal_yuvasi_{i}", "#9aa1aa"; out.append(yv)
            # mandal: mil + baş + kelebek kanadı
            mil = GK._silindir((x, cam_alt - 1.0, p[2]), (x, ust, p[2]), 4.0)
            bas = GK._silindir((x, ust, p[2]), (x, ust + 5.0, p[2]), 13.0)
            kan = GK.kutu(x - 3, x + 3, ust + 5.0, ust + 12.0, p[2] - 14, p[2] + 14)
            m = mil + bas + kan; m.label, m.color = f"bagaj_mandali_{i}", "#c9ced6"; out.append(m)
    return out

def mandal_delikleri(parcalar):
    """Bagaj paneli camında Ø9 mil delikleri (mandal başı camın üstüne oturur)."""
    for j, c in enumerate(parcalar):
        if (c.label or "") != "cam_arka": continue
        q = c
        for x in MANDAL_X:
            for sz in (1, -1):
                p, _ = _boru(x, sz)
                q = q - GK._silindir((x, p[1], p[2]), (x, p[1] + 400, p[2]), 4.5)
        ok = q._wrapped and (abs(q.volume - c.volume) < 0.05 * c.volume if c.volume > 1 else abs(q.area - c.area) < 0.05 * c.area)   # STEP yüzey modunda cam yüzeydir
        if ok:
            q.label, q.color = "bagaj_paneli_cam_arka", c.color; parcalar[j] = q
        else: print("mandal deliği geçersiz, cam olduğu gibi kaldı")
    return parcalar

def tum_parcalar_v9(surucu="adc_hafif"):
    p = A8.tum_parcalar_v4(surucu)
    return mandal_delikleri(p) + bagaj_mandallari()

def mekanik_parcalar_v9(surucu="adc_hafif"):
    return A8.mekanik_parcalar_v8(surucu) + bagaj_mandallari()

@model
def vaccino_v9():
    return bd.Compound(children=tum_parcalar_v9(), label="Vaccino_v9_GT")

@model
def gorsel_vaccino_v9():
    return bd.Compound(children=tum_parcalar_v9(), label="Vaccino_v9_GT").rotate(bd.Axis.X, 90)

@model
def vaccino_v9_mekanik():
    return bd.Compound(children=mekanik_parcalar_v9(), label="Vaccino_v9_mekanik_kabuksuz")

if __name__ == "__main__":
    if "--mekanik" in sys.argv:
        m = vaccino_v9_mekanik(); print("vaccino_v9_mekanik", m.id)
    else:
        h = vaccino_v9(); print("vaccino_v9", h.id)
        if "--gorsel" in sys.argv:
            g = gorsel_vaccino_v9(); print("gorsel_vaccino_v9", g.id)
