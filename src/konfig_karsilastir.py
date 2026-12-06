"""Temel ve B paketi şase konfigürasyonlarının tüm testlerle karşılaştırması."""
import json, numpy as np, importlib.util, sys
spec = importlib.util.spec_from_file_location("f", "src/fem_v3.py"); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
import manifold3d as mf
G = json.load(open("out/v31_graph.json")); s = f.kesit("boru")
groups = sorted(set(G["groups"])); temel = [g.split(" ")[0] for g in groups if "B paketi" not in g]
SP = json.load(open("out/susp_yukler.json"))["yay"]
MRS = json.load(open("out/susp_kinematik.json"))
lb = 0.17513
Kwf = 250*lb*MRS["on"]["MR"]["0"]**2; Kwr = 350*lb*MRS["arka"]["MR"]["0"]**2   # 2 Ara: yaylar 250/350 lb/in
K_roll = 0.5*(Kwf + Kwr)*1010**2/1000*np.pi/180
# kütle (mesh birleşimi)
spec2 = importlib.util.spec_from_file_location("k", "src/kutle_v3.py")
src = open("src/kutle_v3.py").read().split("res = {}")[0].replace('G = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "out/v3_graph.json"))', 'G = json.load(open("out/v31_graph.json"))')
ns = {"__name__": "k"}; exec(compile(src, "k", "exec"), ns)
def kutle(sel):
    v, c = ns["props"](ns["frame"](sel, False)); return v*ns["corr"]*ns["RHO"], c
out = {}
for ad, sel, msel in (("Temel", temel, lambda g: "B paketi" not in g), ("B paketi", None, lambda g: True)):
    m = f.Model("out/v31_graph.json", sel); r = {o["durum"]: o for o in f.run_all(m, s)}
    m2 = f.Model("out/v31_graph.json", sel); F4, R4 = f.supports(m2); i = m2.nid([0, 0, 0])
    U, res = f.solve(m2, s, {i: np.array([-2900., 0, 0])}, {j: "xyz" for j in F4+R4}); tow = f.report("t", m2, U, res)["SF_min"]
    kg, cg = kutle(msel)
    rule = {k: o for k, o in r.items() if k.startswith("Madde")}
    wr = min(rule.values(), key=lambda o: o["SF_min"])
    Kt = [o["K_burulma"] for k, o in r.items() if k.startswith("Burulma")][0]
    phys = [p for p in json.load(open("out/v31_graph.json"))["groups"]]
    out[ad] = dict(kutle_kg=round(kg, 2), AM=[round(x) for x in cg], burulma_Nm_derece=Kt,
                   burulma_roll_orani=round(Kt/K_roll, 2), egilme_N_mm=r["Eğilme 1000 N koltukta"]["K_egilme"],
                   koltuk_cokme_1g_mm=r["Tam araç 1g statik"]["koltuk_cokme"],
                   SF_1g=r["Tam araç 1g statik"]["SF_min"], SF_3g=r["Tam araç 3g çukur"]["SF_min"],
                   SF_fren=r["1g + 0.8g fren"]["SF_min"], SF_viraj=r["1g + 0.8g viraj"]["SF_min"],
                   SF_700N_min=wr["SF_min"], SF_700N_durum=wr["durum"], cekme_SF=tow,
                   devrilme_sehim_maks_mm=max(o.get("yuk_sehim", 0) for o in rule.values()),
                   burulma_aci_500Nm=[o["aci"] for k, o in r.items() if k.startswith("Burulma")][0])
    print(ad, out[ad])
out["K_roll_yaylar_Nm_derece"] = round(K_roll)
json.dump(out, open("out/konfig_karsilastirma.json", "w"), ensure_ascii=False, indent=1)
