"""Site için süspansiyon + direksiyon kinematik tablosu (src/animasyon.py'deki kose_poz çözücüsünden).
Her köşe ve parça grubu için, yaylanma (dy, mm) × kremayer (mm) ızgarasında site çerçevesinde 3×4 afin matris:
p' = M p + t   (site: metre, x = (X−1475)/1000, y = (Y+164)/1000, z = Z/1000; araçla aynı eksen yönleri).
Coilover: üst bağlantı etrafında dönme + eksen boyunca ölçek (yay sıkışır/uzar).
Çıktı: export/site/kinematik.json   Çalıştır: cad run araclar/site_kinematik.py"""
import sys, json
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import build123d  # noqa: F401  (cad run ortamı)
import animasyon as AN

O = np.array([1475.0, -164.0, 0.0])
S = np.diag([1.0, 1.0, -1.0])
DY = list(range(-25, 26, 5)); RK = list(range(-48, 49, 8))

def site(M, c):
    t = (M @ O + c - O) / 1000.0
    return [round(float(x), 5) for x in np.c_[M, t].ravel()]

def kose(ad, side, dy, rack):
    poz = AN.kose_poz(ad, dy, rack, 0.0)
    h = AN.H[ad]; k = AN.KOSE[ad]
    al = k.alfa_for(dy, rack)
    SL = AN.KS.rot(h["SH_L"], h["LF"], h["LR"], al)
    u = (h["SH_L"] - h["SH_U"]); L0 = np.linalg.norm(u); u /= L0; L1 = np.linalg.norm(SL - h["SH_U"])
    A = poz["yay_govde"][0]; Kx = np.eye(3) + (L1 / L0 - 1.0) * np.outer(u, u)
    Mc = A @ Kx; poz["coilover"] = (Mc, h["SH_U"] - Mc @ h["SH_U"])
    out = {}
    for g in ("alt", "ust", "rot", "dik", "coilover", "aks", "aks_dis"):
        if g not in poz: continue
        M, c = poz[g]
        if side < 0: M, c = S @ M @ S, S @ c
        out[g] = site(M, c)
    return out

tablo = {"dy": DY, "rack": RK, "rack_max": AN.RACK_MAX, "kose": {}}
for ad in ("on", "arka"):
    for side, sn in ((1, "sol"), (-1, "sag")):
        rks = RK if ad == "on" else [0]
        izgara = []
        for dy in DY:
            satir = []
            for rk in rks:
                rack = rk if side > 0 else -rk          # kremayer sola giderken sağ köşede ayna
                satir.append(kose(ad, side, float(dy), float(rack) if ad == "on" else 0.0))
            izgara.append(satir)
        tablo["kose"][f"{ad}_{sn}"] = izgara
# direksiyon kolonu ekseni (site çerçevesi) — simit kremayer ±48 ↔ ±180°
import ic_donanim as ID
a = (np.r_[ID.KOLON_ALT, 0.0] - O) / 1000; b = (np.r_[ID.SIMIT, 0.0] - O) / 1000
tablo["kolon"] = {"a": [round(float(x), 5) for x in a], "b": [round(float(x), 5) for x in b], "tam_tur_derece": 180}
# teker merkezleri (site) — tekerlek dönüşüne ek olarak 'dik' dönüşümü uygulanır
tablo["teker_merkezi"] = {f"{ad}_{sn}": [round(float(x), 5) for x in (np.array([AN.H[ad]["WC"][0], AN.H[ad]["WC"][1], AN.H[ad]["WC"][2] * s]) - O) / 1000]
                          for ad in ("on", "arka") for s, sn in ((1, "sol"), (-1, "sag"))}
out = Path(__file__).resolve().parents[1] / "export/site/kinematik.json"
out.write_text(json.dumps(tablo, separators=(",", ":")))
print(out, out.stat().st_size // 1024, "KB")
