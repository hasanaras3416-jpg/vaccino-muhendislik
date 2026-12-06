import json, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("t", "src/suspansiyon_tasarim.py")
src = open("src/suspansiyon_tasarim.py").read().split("sonuc = {}")[0]
ns = {"__name__": "x"}; exec(compile(src, "t", "exec"), ns)
S = ns["S"]; L, T = 2000., 1010.
for fac in (1.0, 1.6, 2.0, 2.4, 2.8, 3.2):
    hp = ns["kose_noktalari"](475., True); hp["TRo"] = ns["direksiyon_kolu"](hp, 475., True, fac).tolist()
    hp["TRi"], bs = ns["bump_steer_opt"](hp, "on"); k = S.Kose(hp, "on")
    ang = lambda rk: k.poz(k.alfa_for(0, rk), rk)["toe"]
    # dış 19.8 için rack bul
    from scipy.optimize import brentq
    rk = brentq(lambda r: -ang(-r) - 19.8, 5, 60)   # sağ teker (dış, sola dönüş)
    inner = ang(rk); ideal = np.degrees(np.arctan(1/(1/np.tan(np.radians(19.8)) - T/L)))
    print(f"fak {fac}: TRo={np.round(hp['TRo'],1)} TRi={np.round(hp['TRi'],1)} rack {rk:.1f} mm  iç {inner:.2f}° ideal {ideal:.2f}° Ackermann %{100*(inner-19.8)/(ideal-19.8):.0f}  bump {bs:.4f}")
