# /// script
# dependencies = ["cad[build123d]"]
# ///
"""v7 simülasyon meshleri (ROS REP-103, mm; URDF/MJCF ölçek 0,001). base_link: arka aks ortası, zemin. Şase→ROS: x=2475−X, y=Z, z=Y+159.
govde: şase v4 + iç donanım + süspansiyon v5 (tekerler hariç) · kabuk: v7 dış kabuk + camlar + sensörler (ayrı görsel mesh) ·
teker/dingil: v5 köşelerinde (teker merkezi z=±540).  cad run src/sim_meshes_v7.py --stl"""
import sys
from pathlib import Path
import numpy as np, build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_v7 as A, gt_kabuk_cad as GK, gobek as GB
R = np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0]], float); OFS = np.array([2475.0, 0.0, 159.0])
WC = {"on": np.array([475.0, 115.0, 505.0 + A.IZ_EK]), "arka": np.array([2475.0, 115.0, 505.0 + A.IZ_EK])}
TEKER = ("porya", "rulman", "KM6", "gobek_flansi", "disk_tasiyici", "fren_diski", "kaliper", "kollu_merkez", "civata_M6_jant", "jant_", "lastik")
KABUK = ("kabuk_", "arka_maske", "stop_pence", "maske_altin", "arka_yazi", "cam_", "izgara", "far_", "hava_girisi", "burun", "isik_bandi", "plaka", "acil_durdurma", "arka_valans", "difuzor", "sensor_taci",
         "lidar_", "otonom_lamba", "kamera_", "ayna_kamerasi", "baglanti_", "dzus_", "mentese_", "kilit_")
def don(s, M, c):
    m = s.moved(bd.Location(bd.Plane(origin=tuple(c), x_dir=tuple(M[:, 0]), z_dir=tuple(M[:, 2])))); m.label = s.label; return m
def ros(s): return don(s, R, OFS)
def yaprak(p):
    ch = list(getattr(p, "children", []) or [])
    if ch:
        for c in ch: yield from yaprak(c)
    else: yield p
@model
def sim7_govde():
    P = [q for p in A.tum_parcalar_v4(surucu="adc_hafif") for q in yaprak(p)]
    return bd.Compound(children=[ros(s) for s in P if not (s.label or "").startswith(TEKER + KABUK)], label="govde")
@model
def sim7_kabuk():
    P = GK.parcalar_ham() + A.trim_ve_donanim()
    return bd.Compound(children=[ros(s) for s in P], label="kabuk")
def kose(ad, side, donen):
    ps = ([GB.gobek_flansi(ad), GB.disk_tasiyici(ad), GB.disk(ad), GB.kollu_merkez(ad), GB.jant(ad), GB.lastik(ad)] + ([GB.kilit_somunu(ad)] if ad == "on" else [])) if donen else [GB.porya(ad), GB.kaliper(ad), GB.rulman(ad)]
    ps = [s.moved(bd.Location((0, 0, A.IZ_EK))) for s in ps]
    w = WC[ad].copy()
    if side < 0: ps = [s.mirror(bd.Plane.XY) for s in ps]; w[2] *= -1
    return bd.Compound(children=[don(s, R, -R @ w) for s in ps], label=("teker" if donen else "dingil"))
@model
def sim7_teker_on_sol(): return kose("on", 1, True)
@model
def sim7_teker_on_sag(): return kose("on", -1, True)
@model
def sim7_teker_arka_sol(): return kose("arka", 1, True)
@model
def sim7_teker_arka_sag(): return kose("arka", -1, True)
@model
def sim7_dingil_on_sol(): return kose("on", 1, False)
@model
def sim7_dingil_on_sag(): return kose("on", -1, False)
@model
def sim7_dingil_arka_sol(): return kose("arka", 1, False)
@model
def sim7_dingil_arka_sag(): return kose("arka", -1, False)
M = dict(govde=sim7_govde, kabuk=sim7_kabuk, teker_on_sol=sim7_teker_on_sol, teker_on_sag=sim7_teker_on_sag, teker_arka_sol=sim7_teker_arka_sol,
         teker_arka_sag=sim7_teker_arka_sag, dingil_on_sol=sim7_dingil_on_sol, dingil_on_sag=sim7_dingil_on_sag,
         dingil_arka_sol=sim7_dingil_arka_sol, dingil_arka_sag=sim7_dingil_arka_sag)
if __name__ == "__main__":
    Path("sim_v7/meshes").mkdir(parents=True, exist_ok=True)
    for ad, f in M.items():
        h = f()
        if "--stl" in sys.argv:
            h.export(f"sim_v7/meshes/{ad}.stl", tolerance=(2.0 if ad in ("govde", "kabuk") else 0.5), angle=(28 if ad in ("govde", "kabuk") else 15))
            import subprocess   # MuJoCo sınırı: mesh başına ≤200.000 üçgen → 150.000'e seyrelt (python3 + fast-simplification)
            subprocess.run(["python3", "araclar/stl_seyrelt.py", f"sim_v7/meshes/{ad}.stl"], check=False)
        print(ad, h.id)
