"""Sunum görselleri: renk yerine malzemeye göre gri tonlar (alüminyum açık, çelik koyu, kauçuk siyah), stüdyo ışığı.
Çalıştır: cad run src/sunum_gorsel.py → model kimlikleri; görüntü: cad model snapshot ID out.png --preview"""
import sys
sys.path.insert(0, "src")
import build123d as bd
from cad import model
import arac_tam as AT, malzeme as MZ, surucu_model as SM

TON = {"AL": "#c3c8cf", "CELIK": "#7d838b", "KAUCUK": "#1c1c1c", "KOMPOZIT": "#3f4652", "KOPUK": "#2f343b", "CAM": (0.82, 0.86, 0.9, 0.35), "DIGER": "#9aa1a9"}
def ton(lab):
    m = MZ.ata(lab); k = m["anahtar"] if m else ""
    if lab.startswith("lastik") or lab.startswith("P10_"): return TON["KAUCUK"]
    if lab.startswith(("coilover_yay", "civata", "motor_diferansiyel", "P9_", "KM6_", "kaliper")): return "#3b3f45"
    if lab.startswith("coilover"): return "#d9dde2"
    if k.startswith("AL") or lab.startswith(("jant", "B")): return TON["AL"]
    if k in ("42CRMO4_QT", "E355_N_BORU", "S355J2_LEVHA", "S235JR_SAC", "X30CR13_DISK"): return TON["CELIK"]
    if k == "GFRP": return TON["KOMPOZIT"]
    if k == "EPP_KOPUK": return TON["KOPUK"]
    if k == "PC_LEVHA": return TON["CAM"]
    return TON["DIGER"]

def tonla(parts):
    out = []
    for c in AT._yapraklar(parts):
        s = bd.Solid(c.wrapped) if isinstance(c, bd.Solid) else (bd.Shell(c.wrapped) if isinstance(c, bd.Shell) else bd.Compound(c.wrapped))
        s.label = c.label; t = ton(c.label or "")
        s.color = bd.Color(*t) if isinstance(t, tuple) else bd.Color(t)
        out.append(s)
    return out

@model
def sunum_arac():
    return bd.Compound(children=tonla(AT.mekanik_parcalar()), label="vaccino_sunum").rotate(bd.Axis.X, 90)

@model
def sunum_arac_surucu():
    p = tonla(AT.mekanik_parcalar())
    for s in SM.kabuklar("adc_hafif"): s.color = bd.Color("#e2c9a6"); p.append(s)
    return bd.Compound(children=p, label="vaccino_sunum_surucu").rotate(bd.Axis.X, 90)

def _yakin(x0, x1, z_isaret=1):
    p = [c for c in tonla(AT.mekanik_parcalar()) if (bb := c.bounding_box()).max.X > x0 and bb.min.X < x1 and (bb.max.Z * z_isaret > -60)
         and not (c.label or "").startswith(("kapi_", "taban_saci", "bolme_saci"))]
    return bd.Compound(children=p, label="yakin").rotate(bd.Axis.X, 90)

@model
def sunum_on_kose():
    return _yakin(200, 800)

@model
def sunum_arka_aks():
    return _yakin(2150, 2800, 0)

if __name__ == "__main__":
    for f in (sunum_arac, sunum_arac_surucu, sunum_on_kose, sunum_arka_aks): print(f.__name__, f().id)
