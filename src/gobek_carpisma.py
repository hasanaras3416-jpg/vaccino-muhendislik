"""Göbek köşesi ↔ süspansiyon parçaları çakışma taraması (porya çerçevesinde).
Porya: STL yüzey noktaları. Disk: halka R80/R27, kaliper: kutu, kollu merkez: z≥552 (r≤185), jant/lastik."""
import json, struct, numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location("s", "src/suspansiyon.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
D = json.load(open("out/susp_kinematik.json"))
def stl_pts(f):
    b = open(f, "rb").read()
    if b[:5] == b"solid" and b"facet" in b[:400]:
        import re; return np.array(re.findall(rb"vertex\s+(\S+)\s+(\S+)\s+(\S+)", b), float)
    n = struct.unpack("<I", b[80:84])[0]; a = np.frombuffer(b[84:84+n*50], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))
    v = a["v"].reshape(-1, 3).astype(float); c = a["v"].reshape(-1, 3, 3).mean(1)
    return np.vstack([v, c])
def seg(a, b, skip_a=0, skip_b=0, step=2):
    a, b = np.asarray(a, float), np.asarray(b, float); L = np.linalg.norm(b - a)
    t = np.linspace(skip_a/L, 1 - skip_b/L, max(2, int(L/step))); return a + np.outer(t, b - a)
out = {}
for ad in ("on", "arka"):
    hp = D[ad]["hardpoint"]; h = {k: np.array(v) for k, v in hp.items()}; k = S.Kose(hp, ad)
    PP = stl_pts(f"out/porya_{ad}.stl"); wc = h["WC"]
    eyes = [h["LBJ"], h["UBJ"], h["TRo"]]
    racks = (-50.5, 0.0, 50.5) if ad == "on" else (0.0,)
    worst = {}
    for dy in (-25, 0, 20):
        for rk in racks:
            p = k.poz(k.alfa_for(dy, rk), rk); R, T = p["R"], p["T"]
            inv = lambda X: (np.asarray(X) - p["LBJ"]) @ R + h["LBJ"]     # dünya → porya (statik) çerçevesi
            TRi = h["TRi"] + np.array([0, 0, rk])
            parts = {"alt ön bacak": (seg(h["LF"], p["LBJ"]), 12.5, 20), "alt arka bacak": (seg(h["LR"], p["LBJ"]), 12.5, 20),
                     "üst ön bacak": (seg(h["UF"], p["UBJ"]), 10, 20), "üst arka bacak": (seg(h["UR"], p["UBJ"]), 10, 20),
                     "rot/toe kolu": (seg(TRi, p["TRo"]), 8, 14), "amortisör": (seg(p["SH_L"], h["SH_U"]), 30, 0)}
            for nm, (Pw, r, skip) in parts.items():
                Pl = inv(Pw)
                # göze yakın noktaları (mafsal bölgesi) hariç tut
                keep = np.all([np.linalg.norm(Pl - e, axis=1) > 16 + skip for e in eyes], axis=0)
                Pl = Pl[keep]
                if not len(Pl): continue
                d = np.min(np.linalg.norm(Pl[:, None, :] - PP[None, ::4, :], axis=2)) - r
                v = Pl - wc; rr = np.hypot(v[:, 0], v[:, 1]); z = Pl[:, 2]
                dz_disk = np.maximum(np.abs(z - 456.25) - 1.75, 0); dr_disk = np.maximum(rr - 80, 0)
                d_disk = float(np.min(np.hypot(dz_disk, dr_disk)) - r)
                # kaliper kutusu (porya çerçevesi): x 527..571, y ±30, z 436.25..476.25
                sx = 1 if ad == "on" else -1
                xa, xb = sorted([wc[0] + sx * 52, wc[0] + sx * 96])
                lo = np.array([xa, wc[1] - 30, 436.25]); hi = np.array([xb, wc[1] + 30, 476.25])
                # kollu merkez v2 iç yüzü z=552 (değişmedi)
                d_kal = float(np.min(np.linalg.norm(np.maximum(np.maximum(lo - Pl, Pl - hi), 0), axis=1)) - r)
                d_km = float(np.min(np.where(rr <= 185, 552 - z, 1e9)) - r)        # kollu merkez iç yüzü z=552
                for key, val in ((f"{nm} ↔ porya", d), (f"{nm} ↔ disk", d_disk), (f"{nm} ↔ kaliper", d_kal), (f"{nm} ↔ kollu merkez", d_km)):
                    if val < worst.get(key, (1e9,))[0]: worst[key] = (round(val, 1), dy, rk)
    out[ad] = worst
    print("==", ad)
    for kk, v in sorted(worst.items(), key=lambda x: x[1][0]): print(f"  {kk:34s} {v}")
json.dump(out, open("out/gobek_carpisma.json", "w"), ensure_ascii=False, indent=1)
