"""Kapı açıklığı: D6 yan eşik (y=300 + V) yerine seçenekler. Aynı FEM + yan yük durumları."""
import json, copy, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("f", "src/fem_v3.py"); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
s = f.kesit("boru"); G0 = json.load(open("out/v31_graph.json"))
K_roll = json.load(open("out/konfig_karsilastirma.json"))["K_roll_yaylar_Nm_derece"]

def varyant(ekle):
    G = copy.deepcopy(G0)
    keep = [i for i, g in enumerate(G["groups"]) if not g.startswith("D6")]
    G["members"] = [G["members"][i] for i in keep]; G["groups"] = [G["groups"][i] for i in keep]
    def nd(p):
        d = np.linalg.norm(np.array(G["nodes"]) - p, axis=1)
        if d.min() < 2: return int(np.argmin(d))
        G["nodes"].append(list(map(float, p))); i = len(G["nodes"]) - 1
        X = np.array(G["nodes"])
        for k, (a, b) in enumerate(list(G["members"])):
            v = X[b] - X[a]; t = (p - X[a]) @ v / (v @ v)
            if 0.01 < t < 0.99 and np.linalg.norm(X[a] + t * v - p) < 1.0:
                G["members"][k] = [a, i]; G["members"].append([i, b]); G["groups"].append(G["groups"][k]); break
        return i
    for p, q, g in ekle:
        for sg in (1, -1):
            P = np.array(p, float); Q = np.array(q, float); P[2] *= sg; Q[2] *= sg
            G["members"].append([nd(P), nd(Q)]); G["groups"].append(g)
    return G

def esik(h, v=True):
    e = [([1150, h, 600], [2150, h, 600], "K eşik")]
    if v: e += [([1150, 0, 600], [1650, h, 600], "K eşik"), ([1650, h, 600], [2150, 0, 600], "K eşik")]
    return e

V = {"V0 mevcut (D6: y=300 + V)": None,
     "V1 D6 tamamen yok": [],
     "V2 alçak eşik y=150 + V": esik(150),
     "V3 alçak eşik y=120 + V": esik(120),
     "V4 alçak eşik y=120, düz": esik(120, False),
     "V5 D6 yok + ayak bölgesi yan çaprazı A": [([1150, 0, 600], [960, 453, 422], "K ayak yan çaprazı")],
     "V6 D6 yok + ayak bölgesi yan çaprazı B": [([838, 0, 313], [960, 453, 422], "K ayak yan çaprazı")],
     "V7 D6 yok + ayak yanı X": [([1150, 0, 600], [770, 350, 250], "K ayak yan çaprazı"), ([838, 0, 313], [1150, 557, 600], "K ayak yan çaprazı")]}
out = {}
for ad, e in V.items():
    print("..", ad, flush=True); G = G0 if e is None else varyant(e)
    m = f.Model(G); r = {o["durum"]: o for o in f.run_all(m, s)}
    Kt = [o["K_burulma"] for k, o in r.items() if k.startswith("Burulma")][0]
    rule = [o for k, o in r.items() if k.startswith("Madde")]
    # yan yük: kapı ortası (x=1650) kalça hizası; eşik yoksa taban rayına
    m2 = f.Model(G); F4, R4 = f.supports(m2)
    yan = {}
    for nm, p in (("yan 2 kN taban rayı ortası", [1650, 0, 600]), ("yan 700 N B direği y=550", [2150, 550, 600])):
        i = m2.ensure_node(p, 2.0); U, res = f.solve(m2, s, {i: np.array([0, 0, -2000. if "2 kN" in nm else -700.])}, {j: "xyz" for j in F4 + R4})
        o = f.report(nm, m2, U, res); yan[nm] = dict(SF=o["SF_min"], sehim=round(float(abs(f.disp(U, i)[2])), 2))
    L = sum(np.linalg.norm(np.array(G["nodes"][b]) - G["nodes"][a]) for a, b in G["members"])
    out[ad] = dict(boru_m=round(L / 1000, 2), kutle_fark_kg=None, burulma=Kt, roll_orani=round(Kt / K_roll, 2),
                   SF_1g=r["Tam araç 1g statik"]["SF_min"], SF_3g=r["Tam araç 3g çukur"]["SF_min"],
                   SF_fren=r["1g + 0.8g fren"]["SF_min"], SF_viraj=r["1g + 0.8g viraj"]["SF_min"],
                   SF_26d=min(o["SF_min"] for o in rule), koltuk_1g=r["Tam araç 1g statik"]["koltuk_cokme"], yan=yan)
L0 = out["V0 mevcut (D6: y=300 + V)"]["boru_m"]
for k, o in out.items():
    o["kutle_fark_kg"] = round((o["boru_m"] - L0) * 0.475, 2); print(k, json.dumps(o, ensure_ascii=False))
json.dump(out, open("out/kapi_varyant.json", "w"), ensure_ascii=False, indent=1)
