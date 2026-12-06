"""Gösterge paneli kokpit görseli: şase ön yarısı + direksiyon + panel + sürücü (adc_hafif)."""
import sys; sys.path.insert(0, "src")
import build123d as bd
from cad import model
import arac_tam as AT, gosterge_paneli as GP, surucu_model as SM
@model
def panel_kokpit():
    P = [c for c in AT._yapraklar(AT.mekanik_parcalar()) if (c.bounding_box().min.X < 2000)]
    for s in SM.kabuklar("adc_hafif"): s.color = bd.Color("#e2c9a6"); P.append(s)
    return bd.Compound(children=P, label="kokpit").rotate(bd.Axis.X, 90)
@model
def panel_goz():
    P = [c for c in AT._yapraklar(AT.mekanik_parcalar()) if (c.bounding_box().min.X < 1700)]
    return bd.Compound(children=P, label="kokpit_goz").rotate(bd.Axis.X, 90)
if __name__ == "__main__":
    print("panel_kokpit", panel_kokpit().id); print("panel_goz", panel_goz().id)
