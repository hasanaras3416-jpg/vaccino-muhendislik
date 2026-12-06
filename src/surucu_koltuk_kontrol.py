"""Sürücü mesh'i ↔ koltuk/simit/pedal/şase: koltuk katılarının içine giren sürücü noktaları ve derinlikleri (görsel 'iç içe' kontrolü)."""
import sys, json, numpy as np
sys.path.insert(0, "src")
import build123d as bd
import koltuk as KL, ic_donanim as ID
kat = {s.label: s for s in KL.parcalar()}
cad = {s.label: s for s in ID.cad_parcalar()}
hedef = {**{k: v for k, v in kat.items()}, "direksiyon_simidi": cad["direksiyon_simidi"], "direksiyon_kolonu": cad["direksiyon_kolonu"],
         "fren_pedal_kutusu_ana_silindir": cad["fren_pedal_kutusu_ana_silindir"]}
sonuc = {}
for surum in ("adc", "mileage", "adc_hafif"):
    d = np.load(f"input/surucu/surucu_{surum}.npz")
    V = np.vstack([d[k] for k in d.files if k.endswith("__v") and not k.startswith(("base.002",) if surum != "adc" else ("__",))])
    V = V[::2]
    r = {}
    for ad, sh in hedef.items():
        bb = sh.bounding_box()
        m = (V[:, 0] > bb.min.X) & (V[:, 0] < bb.max.X) & (V[:, 1] > bb.min.Y) & (V[:, 1] < bb.max.Y) & (V[:, 2] > bb.min.Z) & (V[:, 2] < bb.max.Z)
        ic = [p for p in V[m] if sh.is_inside(bd.Vector(*p))]
        if ic:
            derin = max(sh.distance_to(bd.Vertex(*p)) if False else min(f.distance_to(bd.Vertex(*p)) for f in sh.faces()) for p in ic[:200])
            r[ad] = dict(nokta=len(ic), maks_derinlik_mm=round(float(derin), 1))
    sonuc[surum] = r; print(surum, r)
json.dump(sonuc, open("out/surucu_koltuk_kontrol.json", "w"), ensure_ascii=False, indent=1)
