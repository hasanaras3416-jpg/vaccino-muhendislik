"""Mevcut (B paketi) şase ile B planı (kavisli üst yapı) karşılaştırması — aynı FEM, aynı yük durumları."""
import json, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("f", "src/fem_v3.py"); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
s = f.kesit("boru")
_orj = f.Model.ensure_node
def _ensure(self, p, tol=1.0):
    """Kavisli boruda yük noktası artık düz çizgide değil: aynı yük, kavisin o noktaya EN YAKIN yerine (≤80 mm) uygulanır."""
    try: return _orj(self, p, tol)
    except AssertionError:
        p = np.asarray(p, float); best = None
        for k, (a, b) in enumerate(self.M):
            A, B = self.X[a], self.X[b]; v = B - A; t = np.clip((p - A) @ v / (v @ v), 0.05, 0.95); q = A + t*v; d = np.linalg.norm(q - p)
            if best is None or d < best[0]: best = (d, q)
        assert best[0] < 80, (p, best[0]); YAKIN.append((list(p), round(float(best[0]), 1)))
        return _orj(self, best[1], 0.5)
f.Model.ensure_node = _ensure; YAKIN = []
_onid = f.Model.nid
def _nid(self, p, tol=3.0):
    """Büküm yayına taşınan köşe düğümü (≤50 mm): aynı düğüm, yeni yeri."""
    try: return _onid(self, p, tol)
    except AssertionError:
        i = _onid(self, p, 50.0); YAKIN.append((list(map(float, p)), round(float(np.linalg.norm(self.X[i] - np.asarray(p, float))), 1))); return i
f.Model.nid = _nid
MRS = json.load(open("out/susp_kinematik.json")); lb = 0.17513
Kwf = 250*lb*MRS["on"]["MR"]["0"]**2; Kwr = 350*lb*MRS["arka"]["MR"]["0"]**2
K_roll = 0.5*(Kwf + Kwr)*1010**2/1000*np.pi/180
SRC = open("src/kutle_v3.py").read().split("res = {}")[0]
def kutle(graf):
    ns = {"__name__": "k"}
    exec(compile(SRC.replace('G = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "out/v3_graph.json"))', f'G = json.load(open("{graf}"))'), "k", "exec"), ns)
    v, c = ns["props"](ns["frame"](lambda g: True, False)); return v*ns["corr"]*ns["RHO"], c
out = {}
for ad, graf in (("Mevcut (B paketi)", "out/v31_graph.json"), ("Plan B kavisli", "out/v31_graph_B.json")):
    m = f.Model(graf, None); r = {o["durum"]: o for o in f.run_all(m, s)}
    m2 = f.Model(graf, None); F4, R4 = f.supports(m2); i = m2.nid([0, 0, 0])
    U, res = f.solve(m2, s, {i: np.array([-2900., 0, 0])}, {j: "xyz" for j in F4+R4}); tow = f.report("t", m2, U, res)["SF_min"]
    kg, cg = kutle(graf)
    rule = {k: o for k, o in r.items() if k.startswith("Madde")}; wr = min(rule.values(), key=lambda o: o["SF_min"])
    Kt = [o["K_burulma"] for k, o in r.items() if k.startswith("Burulma")][0]
    out[ad] = dict(kutle_kg=round(kg, 2), AM=[round(x) for x in cg], burulma_Nm_derece=Kt, burulma_roll_orani=round(Kt/K_roll, 2),
                   egilme_N_mm=r["Eğilme 1000 N koltukta"]["K_egilme"], SF_1g=r["Tam araç 1g statik"]["SF_min"],
                   SF_3g=r["Tam araç 3g çukur"]["SF_min"], SF_fren=r["1g + 0.8g fren"]["SF_min"], SF_viraj=r["1g + 0.8g viraj"]["SF_min"],
                   SF_700N_min=wr["SF_min"], SF_700N_durum=wr["durum"], cekme_SF=tow,
                   devrilme_sehim_maks_mm=max(o.get("yuk_sehim", 0) for o in rule.values()),
                   madde_700N={k: dict(SF=o["SF_min"], sehim=o.get("yuk_sehim")) for k, o in rule.items()})
    print(ad, {k: v for k, v in out[ad].items() if k != "madde_700N"})
out['yuk_noktasi_kaydirma_mm'] = YAKIN
json.dump(out, open("out/sase_planB_karsilastirma.json", "w"), ensure_ascii=False, indent=1)
