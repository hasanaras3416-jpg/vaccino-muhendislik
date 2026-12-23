"""23 Ara 2026: salıncakları (Rev D iç pivot GE 10 E, ön kulak plakası 60 mm) dışa aktarır, köşe parçalarını şase borularıyla karşılaştırır, kütle farkını yazar.
Çıktı: out/pivot_v12/{alt,ust}_salincak_{on,arka}_sol.step, kontrol.json
Çalıştır: cad run araclar/salincak_v12.py"""
import json, sys
from pathlib import Path
import numpy as np
import build123d as bd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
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
    L = [(k, v) for k, v in parcalar.items() if k.startswith(("salincak_kulagi", "GE10E_ic_pivot", "civata_M10x70", "alt_salincak", "ust_salincak"))]
    bul = []
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if L[i][1].bounding_box().overlaps(L[j][1].bounding_box()) if hasattr(L[i][1].bounding_box(), "overlaps") else True:
                v = hacim(L[i][1], L[j][1])
                if abs(v) > 1.0: bul.append([L[i][0], L[j][0], round(v, 1)])
        for bn, bs in boru:
            if L[i][0].startswith(("alt_salincak", "ust_salincak")):
                v = hacim(L[i][1], bs)
                if abs(v) > 1.0: bul.append([L[i][0], "sase_" + bn, round(v, 1)])
    sonuc[grup] = bul
# kütle (23 Ara Rev D): yuva iç çapı Ø10,4 → Ø19 (−), GE 10 E 0,012 kg (+), ara burç 4 → 17,5 mm (+)
rho = 7.85e-6
yuva_eski = np.pi * (15**2 - 5.2**2) * 36 * rho; yuva_yeni = np.pi * (15**2 - 9.5**2) * 36 * rho
ara_eski = 2 * np.pi * (7**2 - 5.1**2) * 4 * rho; ara_yeni = 2 * np.pi * (7**2 - 5.1**2) * 17.5 * rho
sonuc["kutle_pivot_kg"] = {"eski": round(yuva_eski + ara_eski, 3), "yeni": round(yuva_yeni + 0.012 + ara_yeni, 3),
                           "fark_16_pivot": round(16 * (yuva_yeni + 0.012 + ara_yeni - yuva_eski - ara_eski), 3)}
sonuc["salincak_kutle_kg"] = {k: round(v.volume * rho, 3) for k, v in P.items()}
(OUT / "kontrol.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1))
print(json.dumps(sonuc, ensure_ascii=False, indent=1))
