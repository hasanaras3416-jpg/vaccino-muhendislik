"""Tahrik detay parçalarının kütlesi: CAD hacmi × yoğunluk (kg). Katalog parçalarda (mafsal, körük) hacim temsili → [tahmin]."""
import sys, json
sys.path.insert(0, "src")
import tahrik_detay as TD
RHO = {"P1": 2.70e-6, "P2": 2.70e-6, "P3": 2.70e-6, "P4": 7.85e-6, "P5": 7.85e-6 * 0.7, "P6": 7.85e-6, "P7": 7.85e-6,
       "P8": 7.85e-6, "P9": 7.85e-6, "P10": 1.2e-6 * 0.1, "P11": 2.70e-6, "P12": 3.2e-6 * 0.5}
NOT = {"P5": "katalog parçası, dolu temsil ×0,7 [tahmin]", "P10": "neopren körük ince cidar [tahmin]", "P12": "4 mm² bakır+yalıtım ≈ 45 g/m"}
rows, toplam = [], 0.0
for s in TD.detay_parcalari():
    lab = s.label or ""
    if not lab.startswith("P"): continue
    kod = lab.split("_")[0]
    kg = s.volume * RHO[kod]
    if kod == "P12":
        import numpy as np
        L = s.volume / (np.pi * 4.5 ** 2); kg = L / 1000 * 0.045
    rows.append(dict(parca=lab, kg=round(kg, 3), not_=NOT.get(kod, "")))
    toplam += kg
yay = sum(r["kg"] for r in rows if r["parca"].split("_")[0] in ("P1", "P2", "P3", "P11", "P12"))
mil = sum(r["kg"] for r in rows if r["parca"].split("_")[0] in ("P4", "P5", "P6", "P7", "P8", "P9", "P10"))
out = dict(parcalar=rows, toplam_kg=round(toplam, 2), yuva_muhafaza_kablo_kg=round(yay, 2), mil_zinciri_iki_taraf_kg=round(mil, 2))
json.dump(out, open("out/tahrik_kutle.json", "w"), ensure_ascii=False, indent=1)
for r in rows: print(f"{r['kg']:7.3f}  {r['parca']}  {r['not_']}")
print("TOPLAM", out["toplam_kg"], "| yuva+muhafaza+kablo", out["yuva_muhafaza_kablo_kg"], "| mil zinciri (2 taraf)", out["mil_zinciri_iki_taraf_kg"])
