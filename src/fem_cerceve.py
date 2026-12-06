"""Vaccino şase 3B kiriş (çerçeve) sonlu eleman analizi.
Her boru = Euler-Bernoulli 3B kiriş elemanı (12 SD), kaynaklı düğümler rijit.
Kesitler: 30x30x2 kare profil (ana) ve Ø30x2 boru (karşılaştırma). Malzeme Al 6061-T6.
Çıktı: out/fem_sonuc.json + konsol özeti."""
import json, sys
import numpy as np

E, NU = 68_900.0, 0.33          # MPa
G_MOD = E / (2 * (1 + NU))
RHO = 2.70e-6                   # kg/mm³
SY_ANA, SY_HAZ = 276.0, 110.0   # MPa: 6061-T6 akma / kaynaklı ısıdan etkilenen bölge (as-welded, tipik)

def kesit(tip, a=30.0, t=2.0):
    if tip == "kare":
        b = a - 2 * t; A = a * a - b * b; I = (a**4 - b**4) / 12
        Am = (a - t) ** 2; p = 4 * (a - t); J = 4 * Am**2 * t / p
        return dict(tip=tip, A=A, Iy=I, Iz=I, J=J, c=a / 2, Am=Am, t=t)
    ro, ri = a / 2, a / 2 - t
    A = np.pi * (ro**2 - ri**2); I = np.pi / 4 * (ro**4 - ri**4)
    return dict(tip=tip, A=A, Iy=I, Iz=I, J=2 * I, c=ro, t=t)

# ---------------- geometri ----------------
G = json.load(open("out/frame_graph_clean.json"))
NODES = [np.array(p, float) for p in G["nodes"]]
MEM = [tuple(m) for m in G["members"]]

def node_at(p, tol=1.0):
    for i, q in enumerate(NODES):
        if np.linalg.norm(q - p) < tol: return i
    return None

def split_at(p):
    """p noktasında (bir çubuğun üstünde) düğüm oluştur, çubuğu böl."""
    p = np.asarray(p, float)
    k = node_at(p)
    if k is not None: return k
    for idx, (a, b) in enumerate(MEM):
        A, B = NODES[a], NODES[b]; d = B - A; t = (p - A) @ d / (d @ d)
        if 0 < t < 1 and np.linalg.norm(A + t * d - p) < 1.0:
            NODES.append(p); k = len(NODES) - 1
            MEM[idx] = (a, k); MEM.append((k, b)); return k
    raise ValueError(f"{p} hiçbir çubuk üstünde değil")

# koltuk bağlantıları (VARSAYIM): X-çaprazlar üstünde x=1450/1850, z=±240 (400x480 mm taban)
SEAT = [split_at(p) for p in ([1450, 0, 240], [1450, 0, -240], [1850, 0, 240], [1850, 0, -240])]
ROOF_R_MID = split_at([2150, 950, 0])          # arka halka tepe ortası
ROOF_F_MID = split_at([1255, 945, 0])          # ön halka tepe ortası
ROOF_SIDE_MID = split_at([1702.5, 947.5, 318]) # çatı yan rayı ortası
def nid(p): k = node_at(np.array(p, float), 2.0); assert k is not None, p; return k
FRONT = [nid([475, 0, -250]), nid([475, 0, 250])]       # ön dingil bölgesi taban düğümleri
REAR_A = [nid([2300, 0, -250]), nid([2300, 0, 250])]
REAR_B = [nid([2600, 0, -250]), nid([2600, 0, 250])]
REAR = REAR_A + REAR_B
HOOP_R_TOP = [nid([2150, 950, -321.3]) if node_at(np.array([2150,950,-321.3]),3) is not None else None]

n = len(NODES); X = np.array(NODES)

def local_frame(a, b):
    d = (b - a) / np.linalg.norm(b - a)
    up = np.array([0, 1.0, 0]) if abs(d[1]) < 0.95 else np.array([1.0, 0, 0])
    y = up - d * (up @ d); y /= np.linalg.norm(y); z = np.cross(d, y)
    return np.vstack([d, y, z])

def k_local(L, s):
    A, Iy, Iz, J = s["A"], s["Iy"], s["Iz"], s["J"]
    k = np.zeros((12, 12))
    ea = E * A / L; gj = G_MOD * J / L
    k[0,0]=k[6,6]=ea; k[0,6]=k[6,0]=-ea
    k[3,3]=k[9,9]=gj; k[3,9]=k[9,3]=-gj
    for (v, th, I) in ((1, 5, Iz), (2, 4, Iy)):
        sg = 1 if v == 1 else -1
        c1=12*E*I/L**3; c2=6*E*I/L**2; c3=4*E*I/L; c4=2*E*I/L
        k[v,v]=k[v+6,v+6]=c1; k[v,v+6]=k[v+6,v]=-c1
        k[v,th]=k[th,v]=sg*c2; k[v,th+6]=k[th+6,v]=sg*c2
        k[v+6,th]=k[th,v+6]=-sg*c2; k[v+6,th+6]=k[th+6,v+6]=-sg*c2
        k[th,th]=k[th+6,th+6]=c3; k[th,th+6]=k[th+6,th]=c4
    return k

def solve(s, loads, fixed):
    """loads: {node: [Fx,Fy,Fz]} N ; fixed: {node: 'xyz' çevrilecek öteleme SD'leri}"""
    K = np.zeros((6 * n, 6 * n)); F = np.zeros(6 * n)
    cache = []
    for a, b in MEM:
        L = np.linalg.norm(X[b] - X[a]); R = local_frame(X[a], X[b])
        T = np.kron(np.eye(4), R); kl = k_local(L, s); kg = T.T @ kl @ T
        idx = np.r_[6*a:6*a+6, 6*b:6*b+6]; K[np.ix_(idx, idx)] += kg
        cache.append((idx, T, kl, L))
    for nd, f in loads.items(): F[6*nd:6*nd+3] += f
    fix = []
    for nd, dofs in fixed.items():
        for ch in dofs: fix.append(6*nd + "xyz".index(ch))
    free = np.setdiff1d(np.arange(6*n), fix)
    U = np.zeros(6*n)
    U[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])
    # eleman iç kuvvetleri ve gerilmeler
    res = []
    for (idx, T, kl, L), (a, b) in zip(cache, MEM):
        f = kl @ (T @ U[idx])  # yerel uç kuvvetleri
        worst = 0; worst_end = None
        for e in (0, 6):
            N_, Vy, Vz, Tx, My, Mz = f[e:e+6]
            if s["tip"] == "kare":
                sig = abs(N_)/s["A"] + (abs(My)+abs(Mz))*s["c"]/s["Iy"]
                tau = abs(Tx)/(2*s["Am"]*s["t"]) + (abs(Vy)+abs(Vz))/(2*(30-2)*2)  # Bredt + kesme (kabaca)
            else:
                sig = abs(N_)/s["A"] + np.hypot(My, Mz)*s["c"]/s["Iy"]
                tau = abs(Tx)*s["c"]/s["J"] + 2*np.hypot(Vy, Vz)/s["A"]
            vm = np.sqrt(sig**2 + 3*tau**2)
            if vm > worst: worst, worst_end = vm, (a if e == 0 else b)
        res.append(dict(m=(int(a), int(b)), vm=float(worst), N=float(f[6]), node=int(worst_end)))
    react = (K @ U - F)
    return U, res, react

def disp(U, nd): return U[6*nd:6*nd+3]

def summary(name, s, U, res, extra=None):
    r = max(res, key=lambda r: r["vm"])
    umax = max(np.linalg.norm(disp(U, i)) for i in range(n))
    out = dict(durum=name, kesit=s["tip"], vm_maks_MPa=round(r["vm"], 1), cubuk=r["m"],
               cubuk_konum=[X[r["m"][0]].round(0).tolist(), X[r["m"][1]].round(0).tolist()],
               SF_HAZ=round(SY_HAZ / r["vm"], 2) if r["vm"] > 0 else None,
               SF_ana=round(SY_ANA / r["vm"], 2) if r["vm"] > 0 else None,
               u_maks_mm=round(float(umax), 3))
    if extra: out.update(extra)
    return out

def run(s):
    out = []
    # izostatik yanal: x tek düğümde, z aynı taraftaki iki düğümde (yapay yanal tutulma yok), y tüm teker bölgelerinde
    sup_bend = {FRONT[0]: "xyz", FRONT[1]: "y", REAR_A[0]: "y", REAR_A[1]: "y", REAR_B[0]: "yz", REAR_B[1]: "y"}
    # LC1 koltuk + sürücü 850 N, 4 bağlantı
    for gname, gv, ax, ay in (("1g statik", 1, 0, 0), ("3g dikey (çukur)", 3, 0, 0),
                              ("1g + 1g fren", 1, 1, 0), ("1g + 1.2g yanal", 1, 0, 1.2)):
        W = 850.0; h = 300.0  # sürücü+koltuk AM'nin bağlantı düzlemi üstü yüksekliği (VARSAYIM)
        loads = {}
        for k, nd in enumerate(SEAT):
            p = X[nd]; fy = -W*gv/4
            fy += (-1 if p[0] < 1650 else 1) * (W*ax*h/400)/2 * -1   # frende öndeki bağlantılar yüklenir
            fy += (1 if p[2] > 0 else -1) * (W*ay*h/480)/2 * -1      # +z'ye kayma -> +z bağlantıları yüklenir
            loads[nd] = np.array([-W*ax/4, fy, W*ay/4])
        U, res, R = solve(s, loads, sup_bend)
        dy = min(disp(U, nd)[1] for nd in SEAT)
        out.append(summary(f"Koltuk 850 N — {gname}", s, U, res, dict(koltuk_cokme_mm=round(float(-dy), 3))))
    # LC2 burulma: arka 4 düğüm sabit, ön ±F
    F = 1000.0; arm = abs(X[FRONT[1]][2] - X[FRONT[0]][2])
    loads = {FRONT[0]: np.array([0, -F, 0]), FRONT[1]: np.array([0, F, 0])}
    fixed = {nd: "xyz" for nd in REAR}
    U, res, R = solve(s, loads, fixed)
    th = np.degrees(np.arctan((disp(U, FRONT[1])[1] - disp(U, FRONT[0])[1]) / arm))
    T = F * arm / 1000
    Kt = T / th
    out.append(summary("Burulma (500 N·m, ön düğümler x=475)", s, U, res,
                       dict(tork_Nm=T, aci_derece=round(float(th), 4), K_burulma_Nm_derece=round(float(Kt), 0))))
    # LC3 eğilme rijitliği: koltuk bölgesine toplam 1000 N
    loads = {nd: np.array([0, -250.0, 0]) for nd in SEAT}
    U, res, R = solve(s, loads, sup_bend)
    dy = -np.mean([disp(U, nd)[1] for nd in SEAT])
    out.append(summary("Eğilme (1000 N, koltuk bölgesi)", s, U, res, dict(K_egilme_N_mm=round(1000/float(dy), 0))))
    # LC4 devrilme barı 700 N (Madde 26d)
    sup_all = {nd: "xyz" for nd in FRONT + REAR}
    hoop_R = [nid([2150, 950, -321.3]) if node_at(np.array([2150,950,-321.3]),3) else None]
    rr = node_at(np.array([2150, 950, 321.3]), 3) or node_at(np.array([2149.5, 949.6, 321.3]), 5)
    fr_top = node_at(np.array([1255, 945, 315]), 3)
    for name, nd, f in (("Devrilme barı 700 N — arka halka tepe, dikey", ROOF_R_MID, [0, -700, 0]),
                        ("Devrilme barı 700 N — ön halka tepe, dikey", ROOF_F_MID, [0, -700, 0]),
                        ("Devrilme barı 700 N — çatı yan rayı ortası, dikey", ROOF_SIDE_MID, [0, -700, 0]),
                        ("Devrilme barı 700 N — arka halka köşe, yanal", rr, [0, 0, -700]),
                        ("Devrilme barı 700 N — arka halka köşe, boyuna", rr, [700, 0, 0]),
                        ("Devrilme barı 700 N — ön halka köşe, yanal", fr_top, [0, 0, -700]),
                        ("Devrilme barı 700 N — ön halka köşe, boyuna (geri)", fr_top, [700, 0, 0])):
        U, res, R = solve(s, {nd: np.array(f, float)}, sup_all)
        out.append(summary(name, s, U, res, dict(yuk_noktasi_sehim_mm=round(float(np.linalg.norm(disp(U, nd))), 3))))
    return out

def selftest():
    """Konsol testi: tek konsol kiriş uç sehimi PL³/3EI ile karşılaştırılır (planlı hata yakalamalı)."""
    global NODES, MEM, X, n
    saved = (NODES, MEM, X, n)
    s = kesit("kare"); L = 1000.0; P = 100.0
    NODES = [np.array([0, 0, 0.]), np.array([500, 0, 0.]), np.array([L, 0, 0.])]; MEM = [(0, 1), (1, 2)]
    X = np.array(NODES); n = 3
    U, res, R = solve(s, {2: np.array([0, -P, 0])}, {0: "xyz"})
    # 0 düğümünde dönmeleri de tut
    K_ok = None
    NODES, MEM, X, n = saved
    return U

if __name__ == "__main__":
    # basit doğrulama: konsol (dönmeler serbest bırakılamaz -> ankastreyi ayrı çözüyoruz)
    s = kesit("kare"); L = 1000.0; P = 100.0
    kl = k_local(L, s)
    free = [7, 11]  # uç düğüm v ve θz
    Kf = kl[np.ix_(free, free)]; u = np.linalg.solve(Kf, np.array([-P, 0]))
    exact = -P * L**3 / (3 * E * s["Iz"])
    print(f"öz-test konsol uç sehim: FEM {u[0]:.4f} mm, analitik {exact:.4f} mm")
    assert abs(u[0] / exact - 1) < 1e-9
    tot = sum(np.linalg.norm(X[b]-X[a]) for a, b in MEM)
    print(f"düğüm {n}, eleman {len(MEM)}, eksen boyu {tot/1000:.2f} m")
    allres = {}
    for tip in ("kare", "boru"):
        s = kesit(tip)
        print(f"\n=== {tip}: A={s['A']:.1f} mm², I={s['Iy']:.0f} mm⁴, J={s['J']:.0f} mm⁴, {s['A']*RHO*1000:.3f} kg/m")
        r = run(s); allres[tip] = dict(kesit=s, sonuc=r)
        for o in r: print(json.dumps(o, ensure_ascii=False))
    json.dump(allres, open("out/fem_sonuc.json", "w"), ensure_ascii=False, indent=1, default=float)
