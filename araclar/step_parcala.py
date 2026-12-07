"""Güncel montaj STEP'ini parça parça STL'e ayırır (render için). Her parça adı (STEP PRODUCT) ve sınır kutusu json'a yazılır.
Çalıştır (cad python'u): python araclar/step_parcala.py GIRIS.step CIKIS_KLASORU"""
import sys, json, re
from pathlib import Path
import build123d as bd

giris, cikis = Path(sys.argv[1]), Path(sys.argv[2]); cikis.mkdir(parents=True, exist_ok=True)
A = bd.import_step(str(giris))
yapraklar = []
def gez(s):
    ch = list(getattr(s, "children", []) or [])
    if ch:
        for c in ch: gez(c)
    else:
        yapraklar.append(s)
gez(A)
print("parça", len(yapraklar), flush=True)
kayit, say = [], {}
for i, p in enumerate(yapraklar):
    ad = (p.label or f"parca_{i}").strip() or f"parca_{i}"
    ad = re.sub(r"[^\w\-]", "_", ad)
    n = say.get(ad, 0); say[ad] = n + 1
    dosya = f"{ad}__{n}.stl" if n else f"{ad}.stl"
    try:
        bd.export_stl(p, str(cikis / dosya), tolerance=0.25, angular_tolerance=0.25)
        bb = p.bounding_box()
        renk = None
        try:
            c = p.color; renk = [round(float(x), 3) for x in c.to_tuple()] if c is not None else None
        except Exception: pass
        kayit.append(dict(ad=ad, dosya=dosya, min=[bb.min.X, bb.min.Y, bb.min.Z], max=[bb.max.X, bb.max.Y, bb.max.Z], renk=renk))
    except Exception as e:
        print("atlandı", ad, e, flush=True)
(cikis / "parcalar.json").write_text(json.dumps(kayit, ensure_ascii=False, indent=0))
print("bitti", len(kayit), flush=True)
