"""Her D grubunu v3'ten tek tek çıkarıp etkisini ölçer (Ø30x2)."""
import json, importlib.util, numpy as np
spec = importlib.util.spec_from_file_location("f", "src/fem_v3.py"); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
import os
GR = os.environ.get("GRAPH", "out/v3_graph.json")
G = json.load(open(GR)); groups = sorted(set(G["groups"]))
s = f.kesit("boru")
def metrics(sel):
    m = f.Model(GR, sel)
    r = {o["durum"]: o for o in f.run_all(m, s)}
    rule = [o for k, o in r.items() if k.startswith("Madde")]
    return dict(kg=round(m.length()*s["A"]*f.RHO, 2), K=r[[k for k in r if k.startswith("Burulma")][0]]["K_burulma"],
                SF_1g=r["Tam araç 1g statik"]["SF_min"], SF_3g=r["Tam araç 3g çukur"]["SF_min"],
                SF_700=min(o["SF_min"] for o in rule), cokme=r["Tam araç 1g statik"]["koltuk_cokme"])
rows = {"v3 tam": metrics(None)}
for g in groups:
    if g == "mevcut": continue
    pref = g.split()[0]
    rows[f"− {g}"] = metrics([x.split()[0] for x in groups if x.split()[0] != pref])
for k, v in rows.items(): print(f"{k:34s} {v}")
json.dump(rows, open(os.environ.get("OUT", "out/v3_ablation.json"), "w"), ensure_ascii=False, indent=1)
