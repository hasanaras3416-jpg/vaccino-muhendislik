"""Ön köşe v11 FEA için tek parça modelleri (12 Ara): porya_v11 (7075-T651), alt/üst salıncak v11 (E355 boru + S355 yuva).
STEP: cad model export <id> out/fea_v11/<ad>.step · çalışma dosyaları out/fea_v11/*_calisma.json · yükler out/fea_v11/rotil_yukleri.json"""
import sys
from pathlib import Path
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import on_kose_v11 as OK

def tek(ad):
    q = next(p for p in list(OK.sabit_parcalar()) + list(OK.donen_parcalar()) if (p.label or "").startswith(ad))
    s = q.moved(bd.Location()); s.label = ad; return s

@model
def fea_porya_v11(): return bd.Compound(children=[tek("porya_v11_on")], label="porya_v11")
@model
def fea_alt_salincak_v11(): return bd.Compound(children=[tek("alt_salincak_v11")], label="alt_salincak_v11")
@model
def fea_ust_salincak_v11(): return bd.Compound(children=[tek("ust_salincak_v11")], label="ust_salincak_v11")

if __name__ == "__main__":
    for f in (fea_porya_v11, fea_alt_salincak_v11, fea_ust_salincak_v11): print(f.__name__, f().id)
