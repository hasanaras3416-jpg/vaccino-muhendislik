"""Süspansiyon parçaları ↔ şase boruları ↔ teker çakışma taraması (tüm hareket ve direksiyon aralığında).
Parça yarıçapları: alt bacak 12.5, üst bacak 10, rot 8, amortisör yay dış Ø60 → 30 (gövde dahil), kremayer gövdesi 22.
Mafsal kulakçıkları bölgesinde (parça ucundan 25 mm) şase borusuyla temas beklenir → hariç."""
import json, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("s", "src/suspansiyon.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
D = json.load(open("out/susp_kinematik.json")); G = json.load(open("out/v31_graph.json"))
N = np.array(G["nodes"]); M = G["members"]
TP = np.vstack([N[a] + np.outer(np.linspace(0, 1, max(2, int(np.linalg.norm(N[b]-N[a])/4))), N[b]-N[a]) for a, b in M])
def seg_pts(a, b, skip_a=25, skip_b=25, step=3):
    a, b = np.asarray(a, float), np.asarray(b, float); L = np.linalg.norm(b-a)
    if L <= skip_a + skip_b: return np.empty((0, 3))
    t = np.linspace(skip_a/L, 1 - skip_b/L, max(2, int((L-skip_a-skip_b)/step))); return a + np.outer(t, b-a)
def min_to_tubes(P, r):
    if len(P) == 0: return 1e9
    d = np.min(np.linalg.norm(P[:, None, :] - TP[None, ::3, :], axis=2), axis=1)
    return float(d.min() - 15 - r)
def tire_clear(p, P, r):
    """teker silindiri (R250, genişlik 90) ile noktalar arası boşluk"""
    if len(P) == 0: return 1e9
    ax = p["R"] @ np.array([0, 0, 1.0]); v = P - p["WC"]; t = v @ ax
    rr = np.linalg.norm(v - np.outer(t, ax), axis=1)
    dr = np.maximum(rr - 250, 0); dt = np.maximum(np.abs(t) - 45, 0)
    # teker hacmi içinde ama jant boşluğunda (r<185, |t|<45) olanlar jant içi sayılır → lastik değil
    inside_rim = (rr < 185) & (np.abs(t) < 45)
    d = np.where(inside_rim, 1e9, np.hypot(dr, dt) - 0) 
    # lastik bölgesi 185<r<250: çakışma = negatif
    in_tire = (rr >= 185) & (rr <= 250) & (np.abs(t) <= 45)
    d = np.where(in_tire, -np.minimum(rr - 185, 250 - rr), d)
    return float(d.min() - r)
rapor = {}
for ad in ("on", "arka"):
    hp = D[ad]["hardpoint"]; k = S.Kose(hp, ad); h = {kk: np.array(v) for kk, v in hp.items()}
    racks = (-50.5, 0.0, 50.5) if ad == "on" else (0.0,)
    worst = {}
    for dy in (-25, 0, 20):   # +20 = tümsek takozu (tasarım sınırı)
        for rk in racks:
            a = k.alfa_for(dy, rk); p = k.poz(a, rk)
            LBJ, UBJ, SHL = p["LBJ"], p["UBJ"], p["SH_L"]
            TRi = h["TRi"] + np.array([0, 0, rk]); TRo = p["TRo"]
            parts = {
              "alt ön bacak": (seg_pts(h["LF"], LBJ), 12.5), "alt arka bacak": (seg_pts(h["LR"], LBJ), 12.5),
              "üst ön bacak": (seg_pts(h["UF"], UBJ), 10), "üst arka bacak": (seg_pts(h["UR"], UBJ), 10),
              "rot / toe kolu": (seg_pts(TRi, TRo, 20, 20), 8),
              "amortisör gövde/göz": (seg_pts(SHL, h["SH_U"], 12, 12), 20),
              "amortisör yayı": (seg_pts(SHL, h["SH_U"], 45, 45), 30)}
            for nm, (P, r) in parts.items():
                c = min_to_tubes(P, r); key = f"{nm} ↔ şase"
                if c < worst.get(key, (1e9,))[0]: worst[key] = (round(c, 1), dy, rk)
                if nm in ("amortisör yayı", "üst ön bacak", "üst arka bacak", "rot / toe kolu"):
                    ct = tire_clear(p, P, r); key2 = f"{nm} ↔ lastik"
                    if ct < worst.get(key2, (1e9,))[0]: worst[key2] = (round(ct, 1), dy, rk)
            # amortisör ↔ üst salıncak / alt bacaklar
            Psh = seg_pts(SHL, h["SH_U"], 20, 10)
            for nm2, (a2, b2, r2) in {"amortisör ↔ üst salıncak": (h["UR"] if ad == "on" else h["UF"], UBJ, 10)}.items():
                P2 = seg_pts(a2, b2, 0, 0); dd = np.min(np.linalg.norm(Psh[:, None] - P2[None], axis=2)) - 30 - r2
                if dd < worst.get(nm2, (1e9,))[0]: worst[nm2] = (round(float(dd), 1), dy, rk)
            if ad == "arka":   # aks mili (diferansiyel çıkışı z≈120 [VARSAYIM] → teker merkezi), CV körük yarıçapı 40
                Psf = seg_pts(np.array([2475, 115, 120.0]), p["WC"] - (p["R"] @ np.array([0, 0, 1.0]))*60, 0, 0)
                dd = np.min(np.linalg.norm(Psh[:, None] - Psf[None], axis=2)) - 30 - 40
                if dd < worst.get("amortisör ↔ aks mili+körük", (1e9,))[0]: worst["amortisör ↔ aks mili+körük"] = (round(float(dd), 1), dy, rk)
    rapor[ad] = {kk: dict(bosluk_mm=v[0], hareket=v[1], kremayer=v[2]) for kk, v in worst.items()}
    print(f"== {ad}"); [print(f"  {kk:32s} {v}") for kk, v in worst.items()]
json.dump(rapor, open("out/susp_carpisma.json", "w"), ensure_ascii=False, indent=1)
