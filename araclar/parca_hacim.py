"""Eksik parça kontrolü (12 Ara 2026, 07 ders 14): çakışma ve boşta parça kontrolleri boolean'da düşen parçayı bulmaz.
Süspansiyon ve köşe parçalarının GLB hacmini alt sınırla karşılaştırır, sağ/sol eşleşmesine bakar.
Kullanım: python3 -I araclar/parca_hacim.py arac.glb out/parca_hacim_v11.json   (çıkış 1 = eksik/şüpheli parça)"""
import sys, json, re
import numpy as np, trimesh
ALT_SINIR_CM3 = {"alt_salincak": 100, "ust_salincak": 70, "porya": 150, "rot_on": 25, "toe_kolu": 25, "coilover_": 60, "jant_": 300, "lastik_": 1000}
G = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])
sc = trimesh.load(sys.argv[1]); P = {}
for node in sc.graph.nodes_geometry:
    a = node.split("#")[0]
    if not a.startswith(tuple(ALT_SINIR_CM3)) or "yay" in a: continue
    T, g = sc.graph[node]; m = sc.geometry[g].copy(); m.apply_transform(T); m.apply_scale(1000.0); m.apply_transform(G)
    P[a] = trimesh.util.concatenate([P[a], m]) if a in P else m
out, hata = {}, False
for a, m in sorted(P.items()):
    m.merge_vertices(); v = abs(m.volume) / 1000.0
    sinir = next(s for k, s in ALT_SINIR_CM3.items() if a.startswith(k))
    out[a] = dict(hacim_cm3=round(v, 1), alt_sinir_cm3=sinir, gecti=bool(v >= sinir))
    hata |= bool(v < sinir)
# sağ/sol eşleşmesi (±%5)
for a in list(out):
    b = re.sub(r"_sol$", "_sag", a) if a.endswith("_sol") else (a + "_sag" if not a.endswith("_sag") else None)
    if b and b in out and b != a:
        f = out[b]["hacim_cm3"] / max(out[a]["hacim_cm3"], 1e-6)
        out[a]["sag_sol_orani"] = round(f, 3)
        if abs(f - 1) > 0.05: out[a]["gecti"] = False; hata = True
json.dump(dict(aciklama=__doc__.split("\n")[0], parcalar=out, gecti=not hata), open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
for a, v in out.items(): print(f"{a:40s} {v['hacim_cm3']:8.1f} cm³  {'✓' if v['gecti'] else '✗'}  {v.get('sag_sol_orani', '')}")
sys.exit(1 if hata else 0)
