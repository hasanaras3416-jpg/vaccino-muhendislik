"""Kısa porya kolu varyantlarının CAD'i (13 Ara 2026): FEA için porya ve köşe taraması için ön köşe (düz).

Varyant sert noktaları out/kol_yama_{kaz,pegasus}.json (araclar/kol_kisalt_v11.py). Model gövdesi json'u kendisi okur
(cad motoru okunan dosyayı anahtara katar) ve modül durumunu iş bitince geri alır; @memo'lu köşe parçaları .function ile
doğrudan çalıştırılır (ortam değişkeni memo anahtarında yok → eski geometri oynatılmasın).
Çalıştır: cad run araclar/kol_varyant_cad.py → modeller: kol_{taban,kaz,pegasus}_porya, kol_{kaz,pegasus}_kose_duz"""
import json, sys
from contextlib import contextmanager
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "araclar"))
import on_kose_v11 as OK
import gobek as GB
import mafsal_aci as MA

@contextmanager
def varyant(ad):
    if ad == "taban":
        yield None; return
    Y = json.loads((ROOT / f"out/kol_yama_{ad}.json").read_text())
    eski = (OK.H["TRo"].copy(), list(OK.SC.D["on"]["hardpoint"]["TRo"]), list(GB.HP["on"]["hardpoint"]["TRo"]),
            list(MA.D["on"]["hardpoint"]["TRo"]), MA.DONUS_IC, getattr(MA, "KREMAYER_YARIM", None))
    tro = np.array(Y["on"]["TRo"], float)
    try:
        OK.H["TRo"] = tro.copy(); OK.SC.D["on"]["hardpoint"]["TRo"] = tro.tolist()
        GB.HP["on"]["hardpoint"]["TRo"] = (tro - [0, 0, OK.IZ_EK]).tolist(); MA.D["on"]["hardpoint"]["TRo"] = tro.tolist()
        MA.DONUS_IC = Y["donus_ic"]; MA.KREMAYER_YARIM = Y["kremayer_yarim"]
        yield Y
    finally:
        OK.H["TRo"] = eski[0]; OK.SC.D["on"]["hardpoint"]["TRo"] = eski[1]; GB.HP["on"]["hardpoint"]["TRo"] = eski[2]
        MA.D["on"]["hardpoint"]["TRo"] = eski[3]; MA.DONUS_IC = eski[4]; MA.KREMAYER_YARIM = eski[5]

def porya(ad):
    with varyant(ad):
        p = OK.porya_v11(); p.label = "porya_v11"; return p

def kose_duz(ad):
    with varyant(ad):
        parts = list(OK.sabit_parcalar.function())
        for q in OK.donen_parcalar.function(): parts.append(q)
        parts += OK.rot(0.0)
        return bd.Compound(children=parts)

@model
def kol_taban_porya(): return porya("taban")
@model
def kol_kaz_porya(): return porya("kaz")
@model
def kol_pegasus_porya(): return porya("pegasus")
@model
def kol_kaz_kose_duz(): return kose_duz("kaz")
@model
def kol_pegasus_kose_duz(): return kose_duz("pegasus")

if __name__ == "__main__":
    for f in (kol_taban_porya, kol_kaz_porya, kol_pegasus_porya, kol_kaz_kose_duz, kol_pegasus_kose_duz):
        print(f.name if hasattr(f, "name") else f.__name__, f(), flush=True)
