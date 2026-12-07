"""Vaccino v9 STEP paketi → export/vaccino_v9/ (iki dosya, aynı koordinat; DEVIR/07 madde 12):
01 mekanik (kabuksuz: şase, süspansiyon, tahrik, iç donanım, sürücü, bağlantılar, bagaj mandalları, sensörler) · 02 kabuk ve camlar (dış yüzey + kenar şeridi).
Çalıştır: cad run src/step_v9.py"""
import sys, zipfile
from pathlib import Path
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_v9 as A9
GK = A9.GK
OUT = Path(__file__).resolve().parent.parent / "export/vaccino_v9"

@model
def vaccino_v9_kabuk_yuzey():
    GK.YUZEY_MODU = True                                   # işçide: ofset yüzlü parçalar dış yüzey + kenar şeridi
    try: p = A9.mandal_delikleri(GK.parcalar_ham())
    finally: GK.YUZEY_MODU = False
    return bd.Compound(children=p, label="Vaccino_v9_kabuk_ve_camlar")

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    m = A9.vaccino_v9_mekanik(); print("mekanik", m.id); m.export(str(OUT / "Vaccino_v9_01_mekanik_kabuksuz.step"))
    k = vaccino_v9_kabuk_yuzey(); print("kabuk", k.id); k.export(str(OUT / "Vaccino_v9_02_kabuk_ve_camlar.step"))
    with zipfile.ZipFile(OUT / "Vaccino_v9_STEP.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in ("Vaccino_v9_01_mekanik_kabuksuz.step", "Vaccino_v9_02_kabuk_ve_camlar.step"): z.write(OUT / f, f)
    for f in ("Vaccino_v9_01_mekanik_kabuksuz.step", "Vaccino_v9_02_kabuk_ve_camlar.step"): (OUT / f).unlink()
    print("STEP_ZIP", (OUT / "Vaccino_v9_STEP.zip").stat().st_size // 1_000_000, "MB")
