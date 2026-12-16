"""V12 (16 Ara): v11 kopyası, çıktı _v12. Mesh kontrolünün bulduğu çakışma çiftlerini B-rep (gerçek CAD geometrisi) ile doğrular. Mesh, ince kabuklarda üçgenleme sapması
(~1 mm) yüzünden temas yüzeylerinde sahte hacim üretir; gerçek hacim burada ölçülür. İşçide çalışır (tek kopya).
Girdi: out/mesh_kontrol_v12.json · Çıktı: out/cakisma_brep_v12.json · Çalıştır: cad run src/cakisma_dogrula.py"""
import sys, json
from pathlib import Path
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_v11 as A10
ROOT = Path(__file__).parent.parent

@model
def cakisma_brep_v12():
    P = A10.tum_parcalar_v11()
    sase = next(p for p in P if A10.L(p).startswith("sase"))
    ad = {A10.L(p): p for p in P}
    for k in sase.children if hasattr(sase, "children") else []:
        ad["sase/" + (k.label or "")] = k
    M = json.loads((ROOT / "out/mesh_kontrol_v12.json").read_text())
    out = []
    for r in M["cakismalar"]:
        a, b = ad.get(r["a"]), ad.get(r["b"])
        if a is None or b is None: out.append(dict(r, brep_mm3=None, not_="parça bulunamadı (alt gövde)")); continue
        try: v = (a & b).volume
        except Exception as e: v = None
        out.append(dict(r, brep_mm3=None if v is None else round(v, 1)))
    gercek = [o for o in out if o["brep_mm3"] is not None and o["brep_mm3"] > 1.0]
    (ROOT / "out/cakisma_brep_v12.json").write_text(json.dumps(dict(
        not_="mesh_mm3: GLB üçgen ağı kesişimi · brep_mm3: CAD katı kesişimi (gerçek). >1 mm³ gerçek çakışma sayılır.",
        cift=len(out), gercek_cakisma=len(gercek), gercekler=sorted(gercek, key=lambda o: -o["brep_mm3"]), hepsi=out), ensure_ascii=False, indent=1))
    print("çift", len(out), "gerçek", len(gercek))
    for o in sorted(gercek, key=lambda o: -o["brep_mm3"]): print(o["a"], "|", o["b"], o["brep_mm3"])
    return bd.Box(1, 1, 1)

if __name__ == "__main__":
    print("cakisma_brep_v12", cakisma_brep_v12().id)
