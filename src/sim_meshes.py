"""Simülasyon görsel meshleri, ROS çerçevesinde (REP-103: x ileri, y sol, z yukarı), mm (URDF/MJCF'de ölçek 0,001).
base_link orijini: arka aks ortası, zemin izdüşümü (Autoware kuralı). Şase→ROS: x = 2475 − X, y = Z, z = Y + 159.
Teker/dingil meshleri kendi teker merkezlerinde (dönme ekseni +y)."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import sase_konfig, suspansiyon_cad as SC, gobek as GB, tahrik as TH, kapi as KP, surucu_karti as SK, ic_donanim as ID, surucu_model as SM, koltuk as KL, tahrik_detay as TD

R = np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0]], float)
OFS = np.array([2475.0, 0.0, 159.0])
WC = {"on": np.array([475.0, 115.0, 505.0]), "arka": np.array([2475.0, 115.0, 505.0])}

def donustur(s, M, c):
    L = bd.Location(bd.Plane(origin=tuple(c), x_dir=tuple(M[:, 0]), z_dir=tuple(M[:, 2])))
    m = s.moved(L); m.label = s.label; m.color = s.color; return m

def ros(s): return donustur(s, R, OFS)

def ayna(s):
    m = s.mirror(bd.Plane.XY); m.label = s.label; m.color = s.color; return m

@model
def sim_govde():
    """Yaylanan kütle: şase, iç donanım, kapılar, tahrik birimi, kremayer, salıncaklar/amortisörler tasarım konumunda."""
    p = list(sase_konfig.kur(True).children)
    p += [c for c in TD.detay_parcalari() if not (c.label or '').startswith(('P4', 'P5', 'P6', 'P7', 'P8', 'P9', 'P10'))]
    import direksiyon as DR, kemer as KM, on_yapi as OY
    p += [SC.kremayer()] + DR.parcalar() + KM.parcalar() + OY.parcalar() + SK.parcalar() + ID.cad_parcalar() + KL.parcalar() + SM.kabuklar("adc_hafif")   # Rev C: kapılar yok; sürücü seyreltilmiş (MuJoCo ≤200k yüzey)
    for ad in ("on", "arka"):
        for side in (1, -1): p += SC.corner(ad, side, teker=False)
    return bd.Compound(children=[ros(s) for s in p], label="govde")

def kose(ad, side, donen):
    ps = ([GB.gobek_flansi(ad), GB.disk_tasiyici(ad), GB.disk(ad), GB.kollu_merkez(ad), GB.jant(ad), GB.lastik(ad)] + ([GB.kilit_somunu(ad)] if ad == "on" else [])) if donen else [GB.porya(ad), GB.kaliper(ad), GB.rulman(ad)]
    w = WC[ad].copy()
    if side < 0: ps = [ayna(s) for s in ps]; w[2] *= -1
    return bd.Compound(children=[donustur(s, R, -R @ w) for s in ps], label=("teker" if donen else "dingil"))

@model
def sim_teker_on_sol(): return kose("on", 1, True)
@model
def sim_teker_on_sag(): return kose("on", -1, True)
@model
def sim_teker_arka_sol(): return kose("arka", 1, True)
@model
def sim_teker_arka_sag(): return kose("arka", -1, True)
@model
def sim_dingil_on_sol(): return kose("on", 1, False)
@model
def sim_dingil_on_sag(): return kose("on", -1, False)
@model
def sim_dingil_arka_sol(): return kose("arka", 1, False)
@model
def sim_dingil_arka_sag(): return kose("arka", -1, False)

MODELLER = dict(govde=sim_govde, teker_on_sol=sim_teker_on_sol, teker_on_sag=sim_teker_on_sag, teker_arka_sol=sim_teker_arka_sol,
                teker_arka_sag=sim_teker_arka_sag, dingil_on_sol=sim_dingil_on_sol, dingil_on_sag=sim_dingil_on_sag,
                dingil_arka_sol=sim_dingil_arka_sol, dingil_arka_sag=sim_dingil_arka_sag)

if __name__ == "__main__":
    for ad, f in MODELLER.items():
        h = f(); h.export(f"sim/meshes/{ad}.stl", tolerance=(1.5 if ad == "govde" else 0.5), angle=(28 if ad == "govde" else 15)) if "--stl" in sys.argv else None
        print(ad, h.id)
