"""Tahrik birimi asma kulak yükleri → arka çember enine boruları (Ø30×2, y=246, x 2385/2565) — şase kiriş FEM (fem_v3, B paketi).
Kulak başına düşey yük: 3 g birim ağırlığı (7,5 kg) / 4 + tork tepkisi T/(0,18 m)/2 (ön kulaklar +, arka −; tersi de)."""
import json, importlib.util, numpy as np
spec = importlib.util.spec_from_file_location("f", "src/fem_v3.py"); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
s = f.kesit("boru")
sonuc = {}
for ad, T in (("tepe 96 N·m (motor tepe ×1,5)", 96.0), ("kayma sınırı 298 N·m (bilgi)", 298.0)):
    for isaret in (1, -1):
        m = f.Model("out/v31_graph.json", None); F4, R4 = f.supports(m)
        yuk = {}
        for x, sx in ((2385, 1), (2565, -1)):
            for z in (64.0, -64.0):
                i = m.ensure_node([x, 246, z], 2.0)
                Fy = -7.5 * 9.81 * 3 / 4 + isaret * sx * T / 0.18 / 2
                yuk[i] = np.array([0.0, Fy, 0.0])
        U, res = f.solve(m, s, yuk, {j: "xyz" for j in F4 + R4})
        r = f.report(ad, m, U, res)
        k = f"{ad}, yön {'+' if isaret > 0 else '−'}"
        sonuc[k] = dict(SF_min=r["SF_min"], kritik=r["kritik"], vm_maks=r["vm_maks"],
                        kulak_sehim_mm=round(max(abs(f.disp(U, i)[1]) for i in yuk), 3))
        print(k, sonuc[k])
json.dump(sonuc, open("out/tahrik_sase_kontrol.json", "w"), ensure_ascii=False, indent=1)
