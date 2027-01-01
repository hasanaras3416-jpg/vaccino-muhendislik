"""Porya Rev H yükleri (27 Ara). Dikme dengesi, out/susp_kinematik_v5.json (iz 1080), rot gözü TRo'da. Yük durumları araclar/v13_pivot_yuk.py ile aynı tanım.
Kuvvetler PORYAYA etkiyen, teker yarı-uzayı z>0 (sol köşe), N. Fren torku: kaliper arayüz cıvata yarıçapı 56 mm (Rev H2; muhafazakâr, balata 68–72). Çıktı out/v13/porya/yukler.json"""
import sys, json, numpy as np
sys.path.insert(0, "src"); import suspansiyon as S
D = json.load(open("out/susp_kinematik_v5.json")); K = json.load(open("out/kutle_v11.json"))
sn = next(x for x in K["senaryolar"] if "monolitik" in x["senaryo"]); g = 9.81; arka, on = sn["arka_aks_kg"], sn["on_aks_kg"] if "on_aks_kg" in sn else None
P = json.load(open("out/v13/pivot_yukleri.json")); Fy = lambda ad: np.array([sum(v[i] for v in P[f"{ad}|3g_cukur"].values()) for i in range(3)])[1] / 3
out = {}
for ad in ("on", "arka"):
    F0 = Fy(ad); tr = 0.0; h = {k: np.array(v, float) for k, v in D[ad]["hardpoint"].items()}; CP = S.Kose(D[ad]["hardpoint"], ad).poz(0.0)["CP"]
    bi = lambda v: v / np.linalg.norm(v); I = np.eye(3); u = [bi(h["UF"] - h["UBJ"]), bi(h["UR"] - h["UBJ"]), bi(h["TRi"] - h["TRo"])]; M = np.zeros((6, 6))
    for j, (p, d) in enumerate([(h["LBJ"], I[0]), (h["LBJ"], I[1]), (h["LBJ"], I[2]), (h["UBJ"], u[0]), (h["UBJ"], u[1]), (h["TRo"], u[2])]): M[:3, j] = d; M[3:, j] = np.cross(p - h["LBJ"], d)
    fr = sum(np.array(v) for v in P[f"{ad}|3g_cukur+0.8g_fren"].values()); f1 = sum(np.array(v) for v in P[f"{ad}|1g_fren"].values()); vd = sum(np.array(v) for v in P[f"{ad}|1.2g_viraj_dis"].values())
    for dn, F in {"3g_cukur": [0, 3 * F0, 0], "3g_cukur+0.8g_fren": fr, "1g_fren": f1, "1.2g_viraj_dis": vd, "3g+1.2g_yanal": [0, 3 * F0, vd[2]]}.items():
        F = np.array(F, float); x = np.linalg.solve(M, np.r_[-F, -np.cross(CP - h["LBJ"], F)]); wc = h["WC"]; T = abs(F[0]) * (wc[1] - CP[1])
        r = dict(CP=F, LBJ=x[:3], UBJ=x[3] * u[0] + x[4] * u[1], TRo=x[5] * u[2], kaliper=np.array([0, (1 if ad == "on" else -1) * T / 56.0, 0]))
        out[f"{ad}|{dn}"] = {k: v.round(1).tolist() for k, v in r.items()}; print(ad, dn, {k: v.round(0).tolist() for k, v in r.items()}, "teker R", round(wc[1] - CP[1], 1))
    # ek durumlar (1 Oca 2027): kaldırım = teker merkezinden 3 × dingil payı geriye + 3 × yukarı; rot_darbe = rotta 2,1 kN verecek kingpin torku (DEVIR/15); cekis = aks torku 130 N·m (teker merkezinde itme) + 1 g
    wc = h["WC"]; Fc = np.array([3 * F0, 3 * F0, 0.0]); K = bi(h["UBJ"] - h["LBJ"])
    def coz(F, p, Me=np.zeros(3)): return np.linalg.solve(M, np.r_[-F, -np.cross(p - h["LBJ"], F) - Me])
    L = {"kaldirim": (Fc, wc, np.zeros(3)), "cekis": (np.array([-130e3 / (wc[1] - CP[1]), F0, 0.0]), wc, np.zeros(3))}
    x1 = coz(np.array([0, F0, 0.0]), CP); xk = coz(np.zeros(3), CP, K); L["rot_darbe"] = (np.array([0, F0, 0.0]), CP, K * ((2100.0 - x1[5]) / xk[5]))
    for dn, (F, p, Me) in L.items():
        x = coz(F, p, Me); r = dict(CP=F, LBJ=x[:3], UBJ=x[3] * u[0] + x[4] * u[1], TRo=x[5] * u[2], kaliper=np.zeros(3)); out[f"{ad}|{dn}"] = {k: np.asarray(v).round(1).tolist() for k, v in r.items()}; print(ad, dn, out[f"{ad}|{dn}"])
json.dump(out, open("out/v13/porya/yukler.json", "w"), indent=1, ensure_ascii=False)
