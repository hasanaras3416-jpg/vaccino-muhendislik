"""Arka aks mili geometrisi: iç mafsal (diferansiyel çıkışı) ↔ dış mafsal (porya içinde) boy, açı, dalma.
Diferansiyel: keçe yüzleri arası 122 mm (Aras ölçümü), çıkış ekseni teker merkezi yüksekliğinde (y=115) [VARSAYIM].
İç mafsal merkezi keçe yüzünden 35 mm dışarıda [VARSAYIM: kayar tripod/çift ofset mafsal].
Dış mafsal merkezi porya içinde z=450 (teker merkez düzlemi 505'ten 55 mm içeride) [VARSAYIM, porya tasarımında kesinleşecek]."""
import json, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("s", "src/suspansiyon.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
D = json.load(open("out/susp_kinematik.json")); hp = D["arka"]["hardpoint"]; k = S.Kose(hp, "arka")
XA, YD, YARI_GEN, IC_OFS, Z_OUT = 2475.0, 115.0, 61.0, 35.0, 425.0   # dış mafsal: göbek v2 içinde, diskin içeri tarafı
def senaryo(ofset):
    """ofset: diferansiyel merkezinin z kayması (+ sola). Sol ve sağ milleri hesaplar."""
    out = {}
    for taraf, s in (("sol", 1), ("sag", -1)):
        zi = s*(YARI_GEN + IC_OFS) + ofset
        I = np.array([XA, YD, zi]); rows = []
        for dy in (-25, -10, 0, 10, 20):
            p = k.poz(k.alfa_for(dy))
            O = p["T"](np.array([XA, 115.0, Z_OUT])); O[2] *= 1  # sol köşe geometrisi
            Oz = O.copy(); Oz[2] = s*O[2]
            v = Oz - I; L = np.linalg.norm(v); u = v/L
            sp = p["R"] @ np.array([0, 0, 1.0]); sp[2] *= 1; sp_s = sp.copy(); sp_s[2] = s*sp[2]; sp_s[1] = sp[1]
            ic_aci = np.degrees(np.arccos(abs(u[2])))
            dis_aci = np.degrees(np.arccos(abs(u @ sp_s/np.linalg.norm(sp_s))))
            rows.append(dict(hareket=dy, boy_mm=round(L, 1), ic_aci=round(ic_aci, 2), dis_aci=round(dis_aci, 2)))
        L0 = [r for r in rows if r["hareket"] == 0][0]["boy_mm"]
        for r in rows: r["dalma_mm"] = round(r["boy_mm"] - L0, 2)
        out[taraf] = dict(ic_mafsal_z=round(zi, 1), mafsal_merkezleri_arasi_mm=L0, satirlar=rows)
    return out
res = {"diferansiyel_ortada": senaryo(0.0), "diferansiyel_30mm_sola": senaryo(30.0)}
for sc, v in res.items():
    print("==", sc)
    for t, d in v.items():
        print(" ", t, "iç mafsal z", d["ic_mafsal_z"], "mafsal arası", d["mafsal_merkezleri_arasi_mm"])
        for r in d["satirlar"]: print("    ", r)
# tork / mil
T_nom = 1000/(450*2*np.pi/60)          # N·m toplam çıkış (etiket: 1000 W, 450 dev/dk)
T_kayma = 1.0*(116.7/2*9.81)*0.25        # tek teker kayma sınırı μ=1.0, statik arka teker yükü, R 0.25
d_kok = 17.0                             # 20 mm kamalı milin kök çapı [VARSAYIM]
tau = 16*T_kayma*1000/(np.pi*d_kok**3)
res["tork"] = dict(cikis_nominal_Nm=round(T_nom, 1), mil_basina_nominal_Nm=round(T_nom/2, 1),
                   teker_kayma_siniri_Nm=round(T_kayma, 1), kayma_torkunda_mil_kayma_gerilmesi_MPa=round(tau, 1),
                   hiz_kmh_450rpm=round(450*np.pi*0.5*60/1000, 1))
print(res["tork"])
json.dump(res, open("out/aks_mili.json", "w"), ensure_ascii=False, indent=1)
