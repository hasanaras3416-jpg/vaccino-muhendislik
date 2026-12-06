"""Sunum: dış kabuk K1 ile araç, yarı saydam kabuk (şase görünür) ve koltuk yakın görünüş. cad run src/gorsel_kabuk.py"""
import sys
from pathlib import Path
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_tam as AT, govde as GV, koltuk as KL, kemer as KM

@model
def gorsel_arac_govdeli():
    p = AT.mekanik_parcalar("adc_hafif") + GV.parcalar()
    return bd.Compound(children=p, label="vaccino_govdeli").rotate(bd.Axis.X, 90)

@model
def gorsel_arac_govde_saydam():
    g = []
    for s in GV.parcalar():
        if s.label == "govde_karbon": s.color = bd.Color(0.12, 0.13, 0.15, 0.22)
        g.append(s)
    p = AT.mekanik_parcalar("adc_hafif") + g
    return bd.Compound(children=p, label="vaccino_govde_saydam").rotate(bd.Axis.X, 90)

@model
def gorsel_koltuk_kemer():
    return bd.Compound(children=AT.malzeme_ata(KM.oyuklar(KL.parcalar() + KM.parcalar())), label="koltuk_kemer").rotate(bd.Axis.X, 90)

if __name__ == "__main__":
    for f in (gorsel_koltuk_kemer, gorsel_arac_govdeli):
        print(f.__name__, f().id)
