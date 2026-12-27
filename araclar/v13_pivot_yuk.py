"""V13: şaseye gelen salıncak/amortisör/rot kuvvetleri (27 Ara). Dikme dengesi arka_alt_salincak_fea_v12 yöntemi; alt salıncağın iki
pivotu ayrı ayrı moment dengesinden (26 Ara'daki 'iki pivota eşit' varsayımı YANLIŞTI). Eksenel (x) pay iki pivota eşit [VARSAYIM].
Çıktı out/v13/pivot_yukleri.json (şaseye etkiyen kuvvetler, sol köşe)."""
import sys, json, numpy as np
sys.path.insert(0, "src"); import suspansiyon as S
D = json.load(open("out/susp_kinematik_v5.json")); K = json.load(open("out/kutle_v11.json"))
sn = next(x for x in K["senaryolar"] if "monolitik" in x["senaryo"]); g = 9.81
top = next(v for k, v in sn.items() if k.startswith("toplam")) if any(k.startswith("toplam") for k in sn) else None
arka = sn["arka_aks_kg"]; on = sn.get("on_aks_kg", (top or 250.1) - arka); m = on + arka
hcg = sn.get("AM_mm", [0, 300 - 164, 0])[1] + 164 if isinstance(sn.get("AM_mm"), list) else 400.0
print("ön/arka aks kg", on, arka, "AM yüksekliği", hcg, {k: sn[k] for k in sn if not isinstance(sn[k], (dict, list))})
dT = 0.8 * m * g * hcg / 2000
dL = lambda f: f                      # yanal: tek teker aks yükünün tamamı (zarf)
out = {}
for ad, aks in (("on", on), ("arka", arka)):
    h = {k: np.array(v, float) for k, v in D[ad]["hardpoint"].items()}; F0 = aks * g / 2; tr = dT / 2 if ad == "on" else 0.0
    DUR = {"3g_cukur": [0, 3 * F0, 0], "3g_cukur+0.8g_fren": [0.8 * (F0 + tr), 3 * F0 + tr, 0], "1g_fren": [1.0 * (F0 + tr * 1.25), F0 + tr * 1.25, 0],
           "1.2g_viraj_dis": [0, 1.7 * F0, -1.2 * 1.7 * F0], "1.2g_viraj_ic": [0, 0.3 * F0, 1.2 * 0.3 * F0]}
    CP = S.Kose(D[ad]["hardpoint"], ad).poz(0.0)["CP"]; re = h["TRo"] - [0, 13.0, 0]; bi = lambda v: v / np.linalg.norm(v)
    u1, u2, ut = bi(h["UF"] - h["UBJ"]), bi(h["UR"] - h["UBJ"]), bi(h["TRi"] - re); ush = bi(h["SH_U"] - h["SH_L"]); I = np.eye(3)
    M = np.zeros((6, 6))
    for j, (p, d) in enumerate([(h["LBJ"], I[0]), (h["LBJ"], I[1]), (h["LBJ"], I[2]), (h["UBJ"], u1), (h["UBJ"], u2), (re, ut)]): M[:3, j] = d; M[3:, j] = np.cross(p - h["LBJ"], d)
    for dn, F in DUR.items():
        F = np.array(F, float); x = np.linalg.solve(M, np.r_[-F, -np.cross(CP - h["LBJ"], F)])   # dikmeye gelen kuvvetler
        Fk = -x[:3]                                                                              # dikmeden alt salıncağa
        # alt salıncak dengesi: bilinmeyen LF(x,y,z), LR(x,y,z), amortisör c (salıncağa c*ush); LFx = LRx
        A = np.zeros((7, 7)); b = np.zeros(7)
        for j in range(3):
            A[j, j] = A[j, 3 + j] = 1; A[3:6, j] = np.cross(h["LF"], I[j]); A[3:6, 3 + j] = np.cross(h["LR"], I[j])
        A[:3, 6] = ush; A[3:6, 6] = np.cross(h["SH_L"], ush); b[:3] = -Fk; b[3:6] = -np.cross(h["LBJ"], Fk); A[6, 0] = 1; A[6, 3] = -1
        y, res, rk, sv = np.linalg.lstsq(A, b, rcond=None); assert np.allclose(A @ y, b, atol=1e-6 * abs(b).max() + 1e-3), (ad, dn)
        # şaseye: salıncağa etkiyenin tersi; üst kol çubuğunda x = dikmeye u yönünde kuvvet → şasede −x·u
        r = dict(LF=-y[:3], LR=-y[3:6], SH_U=-y[6] * ush, UF=-x[3] * u1, UR=-x[4] * u2, TRi=-x[5] * ut)
        T = sum(r.values()); assert np.allclose(T, F, atol=1e-3), (T, F)
        out[f"{ad}|{dn}"] = {k: v.round(1).tolist() for k, v in r.items()}
        print(ad, dn, {k: (v.round(0).tolist(), round(float(np.linalg.norm(v)))) for k, v in r.items()})
json.dump(out, open("out/v13/pivot_yukleri.json", "w"), indent=1)
