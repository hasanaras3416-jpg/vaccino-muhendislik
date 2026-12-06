"""Web sitesi (vaccino-showcase) için gerçek CAD'den seyreltilmiş GLB.
Düğüm adları sitenin parça kimlikleri: frame, suspension, brake, steering, motor, diff, battery, drive, seat, hmi, pc, camera, power,
wheel_fl / wheel_fr / wheel_rl / wheel_rr (teker merkezine göre yerel koordinat, dönen parçalar).
Site çerçevesi (metre): ileri −X, yukarı +Y, sağ −Z.  x = (X−1475)/1000, y = (Y+164)/1000 (zemin = lastik altı, R 279), z = Z/1000.
Çalıştır: cad run araclar/site_glb.py → export/site/vaccino_v31.glb (+ site_parcalar.json: grup merkezleri, ölçüler)."""
import sys, re, json
from pathlib import Path
sys.path.insert(0, "src")
import build123d as bd
import arac_tam as AT, ic_donanim as ID, gosterge_paneli as GP, surucu_karti as SK, fren as FR

KURAL = [
    ("wheel", r"^(jant|lastik|gobek_flansi|kollu_merkez|disk_tasiyici|fren_diski|rulman_|civata_M6_jant|KM6_)"),
    ("brake", r"^(kaliper|fren_|pedal_kutusu|park_freni|gaz_pedal)"),
    ("steering", r"^(kremayer|direksiyon|rot_on)"),
    ("suspension", r"^((alt|ust)_salincak|coilover|toe_kolu|civata_M10|porya|amortisor_ust_braketi|salincak_kulagi|toe_kulagi)"),
    ("motor", r"^(motor_diferansiyel|P1_|P2_|P3_)"),
    ("diff", r"^P(4|5|6|7|8|9|10|11|13)_"),
    ("battery", r"^aku"),
    ("seat", r"^(koltuk|kemer_)"),
    ("hmi", r"^(gosterge_|nextion_|panel_butonu)"),
    ("drive", r"^semg4"),
    ("frame", r"^(B\d{3}|cekme_kancasi|bolme_saci|taban_saci|kemer_kulagi)"),
]
def grup(lab):
    for g, d in KURAL:
        if re.match(d, lab or ""): return g
    return None

KOSE = {"wheel_fl": (475, 505), "wheel_fr": (475, -505), "wheel_rl": (2475, 505), "wheel_rr": (2475, -505)}
def kose_bul(c):
    b = c.bounding_box(); x, z = (b.min.X + b.max.X) / 2, (b.min.Z + b.max.Z) / 2
    return min(KOSE, key=lambda k: (KOSE[k][0] - x) ** 2 + (KOSE[k][1] - z) ** 2)

from OCP.gp import gp_Trsf, gp_Pnt, gp_Vec, gp_Ax1, gp_Dir
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
def site(c, merkez=None):
    """mm araç → m site (tam dönüşüm: konum dahil ölçeklenir). merkez verilirse teker merkezine göre yerel."""
    dx, dy, dz = (-1475.0, 164.0, 0.0) if merkez is None else (-merkez[0], -115.0, -merkez[2])
    t2 = gp_Trsf(); t2.SetTranslation(gp_Vec(dx, dy, dz))          # mm kalır: glTF dışa aktarıcı mm → m çevirir
    r = gp_Trsf(); r.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), 1.5707963267948966)   # dışa aktarıcının Z-yukarı→Y-yukarı dönüşümünü dengeler
    s = bd.Shape.cast(BRepBuilderAPI_Transform(c.wrapped, r.Multiplied(t2), True).Shape())
    s.label = c.label; s.color = c.color
    return s

parcalar = list(AT._yapraklar(AT.mekanik_parcalar())) + SK.parcalar() + FR.hatlar()          # hatlar: ön/arka devre renkleri sitede          # gösterge paneli mekanik_parcalar içinde
gruplar = {}
for c in parcalar:
    g = grup(c.label)
    if g is None: continue
    if g == "wheel":
        k = kose_bul(c); X, Z = KOSE[k]; gruplar.setdefault(k, []).append(site(c, (X, 115, Z)))
    else:
        gruplar.setdefault(g, []).append(site(c))
# temsili hacimler (ic_donanim kütle kutuları): bilgisayar, sensörler, güç dağıtımı
for k in ID.K:
    s = k["sekil"]
    if s[0] != "kutu": continue
    g = "pc" if k["ad"] == "ADC_bilgisayar" else "camera" if k["ad"] == "ADC_sensorler_catida" else "power" if k["ad"].startswith(("BMS_", "joulemetre")) else None
    if g:
        b = bd.Box(*s[2]).moved(bd.Location(tuple(s[1]))).solid(); b.label = k["ad"]; gruplar.setdefault(g, []).append(site(b))
kok = bd.Compound(children=[bd.Compound(children=v, label=k) for k, v in sorted(gruplar.items())], label="vaccino_v31")
out = Path("export/site"); out.mkdir(parents=True, exist_ok=True)
bd.export_gltf(kok, str(out / "vaccino_v31.glb"), binary=True, linear_deflection=1.5, angular_deflection=0.3)
bilgi = {}
for k, v in gruplar.items():
    b0 = bd.Compound(children=v).bounding_box()
    class _B: pass
    b = _B(); b.min = bd.Vector(b0.min.X, b0.min.Z, -b0.max.Y); b.max = bd.Vector(b0.max.X, b0.max.Z, -b0.min.Y)
    m = lambda v: round(v / 1000, 3)
    bilgi[k] = dict(adet=len(v), merkez=[m((b.min.X + b.max.X) / 2), m((b.min.Y + b.max.Y) / 2), m((b.min.Z + b.max.Z) / 2)],
                    min=[m(b.min.X), m(b.min.Y), m(b.min.Z)], max=[m(b.max.X), m(b.max.Y), m(b.max.Z)])
(out / "site_parcalar.json").write_text(json.dumps(bilgi, indent=1))
print({k: v["adet"] for k, v in bilgi.items()}, (out / "vaccino_v31.glb").stat().st_size // 1024, "KB")
