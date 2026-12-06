"""Vaccino şase v3 — Ø30x2 6061-T6 kiriş FEM, tam araç yük durumları.
Akma: ana malzeme 241 MPa (ADM min. Fty 35 ksi), kaynak bölgesi 103 MPa (ADM welded Ftyw 15 ksi).
Kaynaklı düğüm: birden çok doğrultudan çubuk birleşen düğüm; yük/kesişim için bölünmüş düz çubuk düğümü kaynaksızdır.
Kabul ölçütleri (bu çalışmada önerilen): 1g işletme SF_kaynak ≥ 2.0; Madde 26d 700 N ve Madde 29 200 N SF ≥ 1.5;
3g çukur / birleşik sınır yükler SF ≥ 1.0 (kalıcı şekil değişimi yok); burulma ≥ 3 × yay roll rijitliği."""
import json, sys
import numpy as np
E, NU = 68_900.0, 0.33; G_MOD = E / (2 * (1 + NU)); RHO = 2.70e-6
SY_ANA, SY_KAYNAK = 241.0, 103.0
g = 9.81

def kesit(tip="boru", a=30.0, t=2.0):
    if tip == "kare":
        b = a - 2*t; A = a*a - b*b; I = (a**4 - b**4)/12; Am = (a-t)**2; J = 4*Am**2*t/(4*(a-t))
        return dict(tip=tip, A=A, I=I, J=J, c=a/2, Am=Am, t=t)
    ro, ri = a/2, a/2 - t; A = np.pi*(ro**2 - ri**2); I = np.pi/4*(ro**4 - ri**4)
    return dict(tip=tip, A=A, I=I, J=2*I, c=ro, t=t)

class Model:
    def __init__(self, graph, groups=None):
        G = json.load(open(graph)) if isinstance(graph, str) else graph
        keep = [i for i, gname in enumerate(G.get("groups", ["mevcut"]*len(G["members"])))
                if groups is None or any(gname.startswith(p) for p in groups)]
        self.X = np.array(G["nodes"], float); self.M = [tuple(G["members"][i]) for i in keep]
        self.grp = [G.get("groups", ["mevcut"]*len(G["members"]))[i] for i in keep]
        self.n = len(self.X)
        # kaynaklı düğüm tespiti
        dirs = {i: [] for i in range(self.n)}
        for a, b in self.M:
            d = (self.X[b]-self.X[a]); d /= np.linalg.norm(d); dirs[a].append(d); dirs[b].append(-d)
        self.weld = {}
        for i, ds in dirs.items():
            straight = len(ds) == 2 and ds[0] @ ds[1] < -0.999
            self.weld[i] = len(ds) >= 2 and not straight
    def nid(self, p, tol=3.0):
        d = np.linalg.norm(self.X - np.asarray(p, float), axis=1); i = int(np.argmin(d))
        assert d[i] < tol, (p, d[i]); return i
    def ensure_node(self, p, tol=1.0):
        """p bir çubuğun üstündeyse orada düğüm açar (yük uygulama noktası, kaynaksız)."""
        p = np.asarray(p, float); d = np.linalg.norm(self.X - p, axis=1)
        if d.min() < 3: return int(np.argmin(d))
        for k, (a, b) in enumerate(self.M):
            A, B = self.X[a], self.X[b]; v = B - A; t = (p - A) @ v / (v @ v)
            if 0 < t < 1 and np.linalg.norm(A + t*v - p) < tol:
                self.X = np.vstack([self.X, p]); i = self.n; self.n += 1
                self.M[k] = (a, i); self.M.append((i, b)); self.grp.append(self.grp[k]); self.weld[i] = False
                return i
        raise AssertionError(f"{p} çubuk üstünde değil")
    def length(self): return sum(np.linalg.norm(self.X[b]-self.X[a]) for a, b in self.M)

def local_frame(a, b):
    d = (b - a)/np.linalg.norm(b - a); up = np.array([0, 1., 0]) if abs(d[1]) < 0.95 else np.array([1., 0, 0])
    y = up - d*(up @ d); y /= np.linalg.norm(y); return np.vstack([d, y, np.cross(d, y)])

def k_local(L, s):
    A, I, J = s["A"], s["I"], s["J"]; k = np.zeros((12, 12)); ea = E*A/L; gj = G_MOD*J/L
    k[0,0]=k[6,6]=ea; k[0,6]=k[6,0]=-ea; k[3,3]=k[9,9]=gj; k[3,9]=k[9,3]=-gj
    for v, th, sg in ((1, 5, 1), (2, 4, -1)):
        c1=12*E*I/L**3; c2=6*E*I/L**2; c3=4*E*I/L; c4=2*E*I/L
        k[v,v]=k[v+6,v+6]=c1; k[v,v+6]=k[v+6,v]=-c1
        k[v,th]=k[th,v]=sg*c2; k[v,th+6]=k[th+6,v]=sg*c2; k[v+6,th]=k[th,v+6]=-sg*c2; k[v+6,th+6]=k[th+6,v+6]=-sg*c2
        k[th,th]=k[th+6,th+6]=c3; k[th,th+6]=k[th+6,th]=c4
    return k

def solve(m, s, loads, fixed):
    n = m.n; X = m.X; K = np.zeros((6*n, 6*n)); F = np.zeros(6*n); cache = []
    for a, b in m.M:
        L = np.linalg.norm(X[b]-X[a]); T = np.kron(np.eye(4), local_frame(X[a], X[b])); kl = k_local(L, s)
        idx = np.r_[6*a:6*a+6, 6*b:6*b+6]; K[np.ix_(idx, idx)] += T.T @ kl @ T; cache.append((idx, T, kl))
    for nd, f in loads.items(): F[6*nd:6*nd+3] += f
    fix = [6*nd + "xyz".index(c) for nd, ds in fixed.items() for c in ds]
    used = sorted({a for a, b in m.M} | {b for a, b in m.M})
    unused = [6*i + k for i in range(n) if i not in used for k in range(6)]
    free = np.setdiff1d(np.arange(6*n), fix + unused)
    U = np.zeros(6*n); U[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])
    res = []
    for (idx, T, kl), (a, b), gname in zip(cache, m.M, m.grp):
        f = kl @ (T @ U[idx])
        for e, nd in ((0, a), (6, b)):
            N_, Vy, Vz, Tx, My, Mz = f[e:e+6]
            sig = abs(N_)/s["A"] + np.hypot(My, Mz)*s["c"]/s["I"]
            tau = abs(Tx)*s["c"]/s["J"] + 2*np.hypot(Vy, Vz)/s["A"]
            vm = float(np.sqrt(sig**2 + 3*tau**2)); w = m.weld[nd]
            res.append(dict(m=(a, b), node=nd, vm=vm, weld=w, SF=(SY_KAYNAK if w else SY_ANA)/max(vm, 1e-9), grup=gname))
    return U, res

def disp(U, i): return U[6*i:6*i+3]

# ---------------- kütle dağılımı (tam araç) ----------------
def mass_loads(m, s, extra_g=(0, -1, 0), with_frame=True):
    """Kütleleri düğümlere yayar. extra_g: ivme vektörü g cinsinden (araç ivmesine ters atalet dahil)."""
    a = np.array(extra_g, float) * g
    L = {}
    def put(p_list, kg):
        for p in p_list:
            i = m.nid(p); L[i] = L.get(i, 0) + kg / len(p_list) * a
    seat = [[1450, 0, 240], [1450, 0, -240], [1850, 0, 240], [1850, 0, -240]]
    put(seat, 850 / g)                                             # koltuk+sürücü 850 N (Aras)
    put([[175, 0, 250], [175, 0, -250]], 10)                       # balast (Madde 20, VARSAYIM yer)
    put([[395, 246, 0]] if False else [[395, 246, 250], [395, 246, -250]], 6.1)   # direksiyon kutusu
    put([[2385, 246, 250], [2385, 246, -250], [2565, 246, 250], [2565, 246, -250]], 7.5 + 0.9)  # motor+dif+sürücü
    put([[2600, 0, 250], [2600, 0, -250], [2800, 0, 250], [2800, 0, -250]], 11)   # akü + çelik tepsi
    put([[1150, 0, 600], [1150, 0, -600], [2150, 0, 600], [2150, 0, -600], [1650, 0, 0]], 13)  # taban+bölme sacı
    put([[1255, 945, 315], [1255, 945, -315], [2150, 950, 320], [2150, 950, -320],
         [1150, 556, 600], [1150, 556, -600], [2150, 550, 600], [2150, 550, -600]], 28)  # gövde 20 + elektronik 8
    if with_frame:
        for (p, q) in m.M:
            mm = s["A"]*np.linalg.norm(m.X[q]-m.X[p])*RHO
            for i in (p, q): L[i] = L.get(i, 0) + mm/2*a
    return L

def supports(m, xf=475, xr=2475):
    F = [m.nid([xf-80, 0, 250]), m.nid([xf-80, 0, -250]), m.nid([xf+50, 0, 250]), m.nid([xf+50, 0, -250])]
    R = [m.nid([xr-90, 0, 250]), m.nid([xr-90, 0, -250]), m.nid([xr+90, 0, 250]), m.nid([xr+90, 0, -250])]
    return F, R

def report(name, m, U, res, extra=None):
    worst = min(res, key=lambda r: r["SF"]); wv = max(res, key=lambda r: r["vm"])
    p = m.X[worst["node"]].round(0).tolist(); a, b = worst["m"]
    d = dict(durum=name, vm_maks=round(wv["vm"], 1), SF_min=round(worst["SF"], 2),
             kritik=f"{'kaynak' if worst['weld'] else 'boru gövdesi'} @ {p} ({m.X[a].round(0).tolist()}→{m.X[b].round(0).tolist()})",
             kritik_grup=worst["grup"], vm_kritik=round(worst["vm"], 1),
             u_maks=round(max(np.linalg.norm(disp(U, i)) for i in range(m.n)), 2))
    if extra: d.update(extra)
    return d

def run_all(m, s, xf=475, xr=2475):
    F4, R4 = supports(m, xf, xr); out = []
    vert = {F4[0]: "xyz", F4[1]: "y", F4[2]: "y", F4[3]: "y", R4[0]: "yz", R4[1]: "y", R4[2]: "y", R4[3]: "y"}
    W = None
    for name, acc in (("Tam araç 1g statik", (0, -1, 0)), ("Tam araç 3g çukur", (0, -3, 0))):
        U, res = solve(m, s, mass_loads(m, s, acc), vert)
        seat = [m.nid(p) for p in ([1450, 0, 240], [1450, 0, -240], [1850, 0, 240], [1850, 0, -240])]
        out.append(report(name, m, U, res, dict(koltuk_cokme=round(-min(disp(U, i)[1] for i in seat), 2))))
    # fren 1g dikey + 0.8 g fren (atalet +x yönünde, öne doğru = -x? X burundan arkaya artar; fren ataleti öne = -x)
    # tepkiler: x tüm teker düğümlerinde
    allx = {i: "xyz" if i in (F4[0], R4[0]) else "xy" for i in F4 + R4}
    U, res = solve(m, s, mass_loads(m, s, (-0.8, -1, 0)), allx); out.append(report("1g + 0.8g fren", m, U, res))
    allz = {i: "yz" if i not in (F4[0],) else "xyz" for i in F4 + R4}
    U, res = solve(m, s, mass_loads(m, s, (0, -1, 0.8)), allz); out.append(report("1g + 0.8g viraj", m, U, res))
    # burulma: arka 4 sabit, ön sağ +F sol -F (iki düğüme bölünür)
    F = 1000.0; loads = {F4[0]: np.array([0, F/2, 0]), F4[2]: np.array([0, F/2, 0]),
                         F4[1]: np.array([0, -F/2, 0]), F4[3]: np.array([0, -F/2, 0])}
    U, res = solve(m, s, loads, {i: "xyz" for i in R4})
    dy = np.mean([disp(U, F4[0])[1], disp(U, F4[2])[1]]) - np.mean([disp(U, F4[1])[1], disp(U, F4[3])[1]])
    th = np.degrees(np.arctan(dy/500)); T = F*0.5
    out.append(report("Burulma 500 N·m (tek teker kalkması ≈ ön aks yükü × iz/2)", m, U, res,
                      dict(K_burulma=round(T/th), aci=round(th, 3))))
    # eğilme rijitliği: koltuk noktalarına 1000 N
    seat = [m.nid(p) for p in ([1450, 0, 240], [1450, 0, -240], [1850, 0, 240], [1850, 0, -240])]
    U, res = solve(m, s, {i: np.array([0, -250., 0]) for i in seat}, vert)
    out.append(report("Eğilme 1000 N koltukta", m, U, res, dict(K_egilme=round(1000/-np.mean([disp(U, i)[1] for i in seat])))))
    # Madde 26d: 700 N devrilme
    fix8 = {i: "xyz" for i in F4 + R4}
    for name, p, f in (("700 N arka halka tepe ortası ↓", [2150, 950, 0], [0, -700, 0]),
                       ("700 N ön halka tepe ortası ↓", [1255, 945, 0], [0, -700, 0]),
                       ("700 N çatı X düğümü ↓", [1478.75, 946.25, 0], [0, -700, 0]),
                       ("700 N çatı ortası (X yok) ↓", [1702.5, 947.5, 318], [0, -700, 0]),
                       ("700 N çatı yan rayı ortası ↓", [1702.5, 947.5, 318], [0, -700, 0]),
                       ("700 N arka halka köşe → yanal", [2150, 950, 320], [0, 0, -700]),
                       ("700 N ön halka köşe → yanal", [1255, 945, 315], [0, 0, -700]),
                       ("700 N arka halka köşe → boyuna", [2150, 950, 320], [700, 0, 0]),
                       ("700 N ön halka köşe → boyuna", [1255, 945, 315], [700, 0, 0])):
        i = m.ensure_node(p, 2.0)
        U, res = solve(m, s, {i: np.array(f, float)}, fix8)
        out.append(report("Madde 26d " + name, m, U, res, dict(yuk_sehim=round(np.linalg.norm(disp(U, i)), 2))))
    # Madde 29: 5 kemer bağlantısı, her biri 200 N her yönde -> omuz borusunda 2x200 N ileri + kasık/bel
    try:
        sh = [m.nid([2150, 550, 150], 200)] if False else None
    except AssertionError: sh = None
    return out

GRAPH = __import__("os").environ.get("GRAPH", "out/v3_graph.json")
if __name__ == "__main__":
    s = kesit("boru")
    only = sys.argv[1:] 
    for label, groups in (("STEP (mevcut), Ø30x2", ["mevcut"]),
                          ("STEP + D3/D4 çemberler (karşılaştırma tabanı)", ["mevcut", "D3", "D4"]),
                          ("v3 tam", None),
                          ("v3, koltuk rayları hariç", ["mevcut", "D3", "D4", "D5", "D6", "D7", "D8", "D10", "D12", "D13"])):
        if only and not any(o in label for o in only): continue
        m = Model(GRAPH, groups)
        print(f"\n### {label}: {m.length()/1000:.2f} m boru, {m.length()*s['A']*RHO:.2f} kg (eksen boyu)")
        try:
            for r in run_all(m, s): print(json.dumps(r, ensure_ascii=False))
        except AssertionError as e: print("  atlandı (düğüm yok):", e)
