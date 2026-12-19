"""Arka aks mili kinematiği, ARAÇ çerçevesinde (iz 1080, v5 sert noktaları) — 19 Ara 2026.
src/aks_mili_v2.py eski (iz 1010) çerçevede hesaplıyor; araçta dış parçalar +35 mm (arac_v8.IZ_EK). Mafsal DIN 808 iğneli 20/42/82.
Çıktı: out/aks_mili_v12.json"""
import json, importlib.util, numpy as np
spec = importlib.util.spec_from_file_location("s", "src/suspansiyon.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
import sys; sys.path.insert(0, "src")
D = json.load(open("out/susp_kinematik_v5.json")); k = S.Kose(D["arka"]["hardpoint"], "arka")
XA, YA, IZ_EK = 2475.0, 115.0, 35.0
spec2 = importlib.util.spec_from_file_location("v2", "src/aks_mili_v2.py")
Z_IC, Z_DIS = 125.0, 396.0 + IZ_EK
I = np.array([XA, YA, Z_IC]); rows = []
for dy in (-25, -20, -10, 0, 10, 20, 25):
    p = k.poz(k.alfa_for(dy)); O = p["T"](np.array([XA, YA, Z_DIS])); ax = p["R"] @ np.array([0, 0, 1.0])
    v = O - I; L = np.linalg.norm(v); u = v / L
    rows.append(dict(hareket=dy, mafsal_arasi_mm=round(L, 2), ic_aci=round(float(np.degrees(np.arccos(abs(u[2])))), 2),
                     dis_aci=round(float(np.degrees(np.arccos(abs(u @ ax)))), 2)))
L0 = [r for r in rows if r["hareket"] == 0][0]["mafsal_arasi_mm"]
for r in rows: r["dalma_mm"] = round(r["mafsal_arasi_mm"] - L0, 2)
mx = max(max(r["ic_aci"], r["dis_aci"]) for r in rows)
out = dict(cerceve="araç (iz 1080)", ic_mafsal_z=Z_IC, dis_mafsal_z=Z_DIS, mafsal_merkezleri_arasi_mm=L0, mafsal="DIN 808 tekli iğneli 20/42/82",
           kinematik=rows, maks_aci_derece=mx, dalma_araligi_mm=[min(r["dalma_mm"] for r in rows), max(r["dalma_mm"] for r in rows)],
           hiz_dalgalanmasi_tek_mafsal_yuzde=round((1 / np.cos(np.radians(mx)) - 1) * 100, 2))
json.dump(out, open("out/aks_mili_v12.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({k_: v_ for k_, v_ in out.items() if k_ != "kinematik"}, ensure_ascii=False)); [print(r) for r in rows]
