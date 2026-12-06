"""v5 (iz 1080): hardpoint seçimi + kinematik — suspansiyon_tasarim.py ile aynı yöntem, bilyalı mafsallar teker merkezine göre. Çıktı: out/susp_kinematik_v5.json"""
import json, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("s", "src/suspansiyon.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
from scipy.optimize import minimize

import os
L_DINGIL, IZ = 2000.0, float(os.environ.get("VACCINO_IZ", "1080"))
KASTER = 4.0; ARM = 140.0           # direksiyon kolu boyu: kremayer x≈350'de, ön çember dikmesinden (x=395) uzak
ACK = 2.0                          # kol açısı = 2.0 × (dingil merkezine bakan çizgi açısı) → ≈%70 Ackermann
def kose_noktalari(xa, on):
    """Bir köşenin temel noktaları (sol taraf). xa: dingil x. Pivotlar çember düğümlerinin 22 mm dışında (braket)."""
    xF, xR = (xa - 80, xa + 50) if on else (xa - 90, xa + 90)
    dx_ubj = (270 - 15)*np.tan(np.radians(KASTER)) if on else 0.0
    xl = xa - 5 if on else xa                     # ön: alt rotil 5 mm önde → mekanik iz ≈15 mm
    ZP = 282.0   # pivot z: boru ekseninden 32 mm dışarıda (Ø30 yatak + Ø30 boru + 2 mm); 272 iken yataklar borulara giriyordu
    hp = dict(LF=[xF, 15, ZP], LR=[xR, 15, ZP], UF=[xF, 246, ZP], UR=[xR, 246, ZP],
              LBJ=[xl, 15, IZ/2 - 28], UBJ=[xl + dx_ubj, 270, IZ/2 - 60], WC=[xa, 115, IZ/2])
    return hp

def direksiyon_kolu(hp, xa, on, ackermann=1.0):
    """Kingpin ekseni üzerinde y=100'deki nokta + ön (ön köşe) / arka (arka köşe, toe kolu) yönünde ARM."""
    L, U = np.array(hp["LBJ"]), np.array(hp["UBJ"]); t = (100 - L[1])/(U[1] - L[1]); K = L + t*(U - L)
    if on:
        hedef = np.array([xa + L_DINGIL, 100, 0.0])          # arka dingil merkezi
        d = K - hedef; d[1] = 0; d /= np.linalg.norm(d)      # ileri ve dışa (Ackermann çizgisi)
        bet = np.arctan2(d[2], -d[0])*ackermann
        return K + ARM*np.array([-np.cos(bet), 0, np.sin(bet)])
    return K + ARM*np.array([1.0, 0, 0])                     # arka: toe kolu dingil arkasında

def bump_steer_opt(hp, ad):
    xo = hp["TRo"][0]
    def cost(v):
        y, z = v; h = dict(hp); h["TRi"] = [xo, y, z]
        try:
            k = S.Kose(h, ad); t = [k.poz(k.alfa_for(d))["toe"] for d in (-25, -12, 12, 25)]
            return max(abs(x) for x in t)
        except Exception: return 9.0
    best = None
    for y0 in (90,):
        for z0 in (280, 310):
            r = minimize(cost, [y0, z0], method="Nelder-Mead", options=dict(xatol=0.2, fatol=1e-5, maxiter=200))
            if best is None or r.fun < best.fun: best = r
    return [xo, float(best.x[0]), float(best.x[1])], best.fun

ZL = {True: 375.0, False: 395.0}     # amortisör alt kulak z (v3 ile aynı; MR ≈0,37 → yay ≈%38 sert, bkz. rapor)
def amortisor(hp, on):
    """Alt bağlantı alt salıncak arka (ön köşe) / ön (arka köşe) bacağında, y=41 (26 mm kulakçık: bacak r12,5 + göz r11 + 2,5;
    2 Ara 2026: y=30 / 15 mm'de göz bacağın içine giriyordu);
    üst bağlantı çember dikmesine kaynaklı kulakçık, z=258. Statik boy = 190 - 9 (sarkma payı) - 2 = 179 mm."""
    LR = np.array(hp["LR"] if on else hp["LF"]); LB = np.array(hp["LBJ"])
    zl = ZL[on]; t = (zl - LR[2])/(LB[2] - LR[2]); xl = LR[0] + t*(LB[0] - LR[0])
    xs = xl if on else hp["LF"][0] + 10.0              # arka: öne kulakçıkla x=2395 (aks milinden 80 mm)
    # üst kulak çember dikmesinin 40 mm önünde (dikme r15 + göz/gövde r20 + 5 mm): ön x=485, arka x=2345
    xu = (hp["LR"][0] - 40.0) if on else (hp["LF"][0] - 40.0)
    YL = 41.0
    lo = [xs, YL, zl]; L0 = 179.0; dz = zl - 258; dx = xs - xu
    up = [xu, YL + np.sqrt(L0**2 - dz**2 - dx**2), 258.0]
    return lo, up

sonuc = {}
for ad, xa, on in (("on", 475.0, True), ("arka", 2475.0, False)):
    hp = kose_noktalari(xa, on)
    # v5: göbek/porya v3 parçası +(IZ/2−505) kaydırılarak kullanıldığından rot dış ucu v3 noktasının aynı kaydırılmışı
    _v3 = json.load(open("out/susp_kinematik.json"))[ad]["hardpoint"]["TRo"]
    hp["TRo"] = [_v3[0], _v3[1], _v3[2] + (IZ / 2 - 505.0)]
    hp["TRi"], bs = bump_steer_opt(hp, ad)
    hp["SH_L"], hp["SH_U"] = amortisor(hp, on)
    k = S.Kose(hp, ad)
    kin = S.analiz(k)
    mrs = {d: round(S.mr(k, d), 4) for d in (-20, 0, 20)}
    res = dict(hardpoint={kk: np.round(v, 1).tolist() for kk, v in hp.items()}, kingpin=S.kingpin(k), bump_steer_maks_derece=round(bs, 4),
               kinematik=kin, MR=mrs, salincak_boy=dict(alt=round(float(np.linalg.norm(np.array(hp["LBJ"])[1:] - np.array(hp["LF"])[1:])), 1),
                                                       ust=round(float(np.linalg.norm(np.array(hp["UBJ"])[1:] - np.array(hp["UF"])[1:])), 1)))
    # direksiyon (ön)
    if on:
        st = []
        for rack in np.arange(-60, 60.1, 5):
            p = k.poz(k.alfa_for(0, rack), rack); st.append((rack, p["toe"]))
        res["direksiyon"] = [(round(r, 1), round(a, 2)) for r, a in st]
    sonuc[ad] = res
    print(f"\n=== {ad}: kingpin {res['kingpin']}  bump steer maks {res['bump_steer_maks_derece']}°  MR {mrs}  salıncak {res['salincak_boy']}")
    for r in kin: print("  ", r)
json.dump(sonuc, open(os.environ.get("VACCINO_KIN_OUT", "out/susp_kinematik_v5.json"), "w"), ensure_ascii=False, indent=1)
