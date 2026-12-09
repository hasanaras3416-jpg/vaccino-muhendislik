"""Vaccino v10 STEP paketi → export/vaccino_v10/Vaccino_v10_STEP.zip (01 mekanik + 02 kabuk ve camlar; aynı koordinat).
Büyük kabuk/cam parçalarında ofset (iç) yüzler atılır → dış yüzey + kenar şeridi (DEVIR/07 madde 12); diğer parçalardaki ofset
yüzler B-spline'a çevrilir. Her iki dosyada OFFSET_SURFACE = 0 hedeflenir. Çalıştır: cad run src/step_v10.py"""
import sys, zipfile
from pathlib import Path
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_v10 as A10
GK = A10.GK
OUT = Path(__file__).resolve().parent.parent / "export/vaccino_v10"
BUYUK = ("kabuk_", "cam_", "bagaj_paneli", "ic_camurluk")

def _donustur(P):
    out = []
    for p in P:
        GK.YUZEY_MODU = A10.L(p).startswith(BUYUK)
        try: out.append(GK.nurbsla(p))
        finally: GK.YUZEY_MODU = False
    return out

def _ayir():
    P = A10.tum_parcalar_v10()
    kab = set(A10.L(k) for k in GK.parcalar_ham()) | {"bagaj_paneli_cam_arka"}
    return [p for p in P if A10.L(p) not in kab], [p for p in P if A10.L(p) in kab]

@model
def vaccino_v10_step_mekanik():
    m, _ = _ayir(); return bd.Compound(children=_donustur(m), label="Vaccino_v10_mekanik_kabuksuz")

@model
def vaccino_v10_step_kabuk():
    _, k = _ayir(); return bd.Compound(children=_donustur(k), label="Vaccino_v10_kabuk_ve_camlar")

if __name__ == "__main__":
    # Bellek: her dosya ayrı süreçte yazılır → `cad run src/step_v10.py mekanik`, sonra `... kabuk`, sonra `... zip`
    OUT.mkdir(parents=True, exist_ok=True)
    f1, f2 = "Vaccino_v10_01_mekanik_kabuksuz.step", "Vaccino_v10_02_kabuk_ve_camlar.step"
    if "mekanik" in sys.argv:
        m = vaccino_v10_step_mekanik(); print("mekanik", m.id); m.export(str(OUT / f1))
    if "kabuk" in sys.argv:
        k = vaccino_v10_step_kabuk(); print("kabuk", k.id); k.export(str(OUT / f2))
    if "zip" in sys.argv:
        with zipfile.ZipFile(OUT / "Vaccino_v10_STEP.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for f in (f1, f2): z.write(OUT / f, f)
        for f in (f1, f2): (OUT / f).unlink()
        print("STEP_ZIP", (OUT / "Vaccino_v10_STEP.zip").stat().st_size // 1_000_000, "MB")
