"""23 Ara 2026: iç pivotlar Fiat 124 kauçuk-metal burcu (kaptan kararı). Salıncakları dışa aktarır ve köşe çakışmasını kontrol eder.
Çıktı: out/pivot_v12/{alt,ust}_salincak_{on,arka}_sol.step, kontrol.json
Çalıştır: cad run araclar/salincak_v12.py"""
import json, sys
from pathlib import Path
import numpy as np
import build123d as bd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import os; os.environ.setdefault("VACCINO_IC_PIVOT", "FIAT124")
import sase_v3 as SV                 # şase v4 düğümleri (arac_v7 ile aynı düzen; kulaklar bu borulara kaynar)
G4 = json.loads((ROOT / "out/v4_graph.json").read_text()); SV.X = np.array(G4["nodes"], float); _y = []
for p in SV.BORULAR:
    a, b = SV.X[p["a"]], SV.X[p["b"]]
    duz = all(np.linalg.norm(np.cross(SV.X[SV.MEM[k][1]] - SV.X[SV.MEM[k][0]], b - a)) / (np.linalg.norm(b - a) * np.linalg.norm(SV.X[SV.MEM[k][1]] - SV.X[SV.MEM[k][0]])) < 1e-3 for k in p["uyeler"])
    _y += [p] if duz else [dict(uyeler=[k], a=SV.MEM[k][0], b=SV.MEM[k][1], grup=p["grup"]) for k in p["uyeler"]]
SV.BORULAR = _y
import on_kose_v11 as OK            # ön köşe (salıncak uçları kingpin yönünde)
import suspansiyon_cad as SC

import os
OUT = ROOT / "out/pivot_v12"; OUT.mkdir(parents=True, exist_ok=True)
if os.environ.get("ESKI"):                     # karşılaştırma: eski yuva boyutu (Ø30×36, M10 delik)
    SC.KOVAN_R, SC.H_YUVA = 15.0, 18.0; SC.BURC = dict(SC.BURC, D=10.55, pres=0.15, L_dis=36.0); OUT = OUT / "eski"; OUT.mkdir(exist_ok=True)
on = {p.label: p for p in OK.sabit_parcalar()}
arka = {p.label: p for p in SC.corner("arka", 1, teker=False)}

def yaz(s, ad):
    s = s.solids()[0] if len(s.solids()) == 1 else s
    s.label = ad; bd.export_step(s, str(OUT / f"{ad}.step")); return s
P = {"alt_salincak_on_sol": on["alt_salincak_v11"], "ust_salincak_on_sol": on["ust_salincak_v11"],
     "alt_salincak_arka_sol": arka["alt_salincak_arka_sol"], "ust_salincak_arka_sol": arka["ust_salincak_arka_sol"]}
for ad, s in P.items(): yaz(s, ad)
ornek = {k: v for k, v in on.items() if k.endswith("_LF_sol")}
for k, v in ornek.items(): yaz(v, k.replace("_on_LF_sol", "_ornek"))

# çakışma: köşe parçaları kendi aralarında + şase boruları (Ø30, eksen grafı)
def hacim(a, b):
    try:
        r = a.intersect(b)
        if r is None: return 0.0
        return float(sum(x.volume for x in (r.solids() if hasattr(r, "solids") else [])))
    except Exception: return -1.0
boru = []
for b in SV.BORULAR:
    a_, b_ = SV.X[b["a"]].astype(float), SV.X[b["b"]].astype(float)
    if a_[2] < -50 and b_[2] < -50: continue                     # yalnız sol yarı (köşeler sol)
    boru.append((f"{b['a']}-{b['b']}", SC.cyl(a_, b_, 15.0)))
sonuc = {}
for grup, parcalar in (("on", on), ("arka", arka)):
    L = [(k, v) for k, v in parcalar.items() if k.startswith(("salincak_kulagi", "salincak_burcu", "civata_M12", "alt_salincak", "ust_salincak"))]
    bul = []
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if L[i][1].bounding_box().overlaps(L[j][1].bounding_box()) if hasattr(L[i][1].bounding_box(), "overlaps") else True:
                v = hacim(L[i][1], L[j][1])
                if abs(v) > 1.0: bul.append([L[i][0], L[j][0], round(v, 1)])
        for bn, bs in boru:
            if L[i][0].startswith(("alt_salincak", "ust_salincak", "salincak_burcu")):
                v = hacim(L[i][1], bs)
                if abs(v) > 1.0: bul.append([L[i][0], "sase_" + bn, round(v, 1)])
    sonuc[grup] = bul
# kütle: eski (GE 10 E yuvası Ø30×36 + yatak + 2 ara burç + M10×70) ↔ yeni (kovan Ø42×44 + burç + M12×80)
rho = 7.85e-6
eski = (np.pi * (15**2 - 9.5**2) * 36 * rho + 0.012 + 2 * np.pi * (7**2 - 5.1**2) * 4 * rho + 0.085)
yeni = (np.pi * (21**2 - ((SC.BURC["D"] - SC.BURC["pres"]) / 2)**2) * SC.BURC["L_dis"] * rho + 0.13 + 0.115)
sonuc["kutle_pivot_kg"] = {"eski_GE10E": round(eski, 3), "yeni_fiat124": round(yeni, 3), "fark_16_pivot": round(16 * (yeni - eski), 2),
                           "not_": "burç 0,13 kg [VARSAYIM, tartılacak]; kulak kütlesi farkı ihmal (5 mm 6061, +1 mm yarıçap)"}
sonuc["salincak_kutle_kg"] = {k: round(v.volume * rho, 3) for k, v in P.items()}
(OUT / "kontrol.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1))
print(json.dumps(sonuc, ensure_ascii=False, indent=1))
