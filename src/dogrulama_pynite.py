"""Bağımsız doğrulama: aynı v3 modelini PyNite (ayrı 3B çerçeve FEM kütüphanesi) ile çözer,
fem_v3.py sonuçlarıyla karşılaştırır: düğüm yer değiştirmeleri, mesnet tepkileri dengesi, eleman uç momentleri → gerilme."""
import importlib.util, json, numpy as np
from Pynite import FEModel3D
spec = importlib.util.spec_from_file_location("f", "src/fem_v3.py"); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
s = f.kesit("boru")

def pynite_solve(m, loads, fixed):
    P = FEModel3D()
    P.add_material("Al", E=f.E, G=f.G_MOD, nu=f.NU, rho=0)
    P.add_section("D30x2", s["A"], s["I"], s["I"], s["J"])
    used = sorted({a for a, b in m.M} | {b for a, b in m.M})
    for i in used: P.add_node(f"N{i}", *m.X[i])
    for k, (a, b) in enumerate(m.M): P.add_member(f"M{k}", f"N{a}", f"N{b}", "Al", "D30x2")
    for i, ds in fixed.items(): P.def_support(f"N{i}", *(c in ds for c in "xyz"), False, False, False)
    for i, v in loads.items():
        for c, val in zip(("FX", "FY", "FZ"), v):
            if abs(val) > 0: P.add_node_load(f"N{i}", c, float(val))
    P.analyze_linear(check_statics=False, log=False)
    U = np.zeros(6 * m.n)
    for i in used:
        nd = P.nodes[f"N{i}"]; U[6*i:6*i+6] = [nd.DX["Combo 1"], nd.DY["Combo 1"], nd.DZ["Combo 1"], nd.RX["Combo 1"], nd.RY["Combo 1"], nd.RZ["Combo 1"]]
    R = np.zeros(3)
    for i in fixed:
        nd = P.nodes[f"N{i}"]; R += [nd.RxnFX["Combo 1"], nd.RxnFY["Combo 1"], nd.RxnFZ["Combo 1"]]
    # eleman uç momentleri -> aynı gerilme formülü
    vm = []
    for k, (a, b) in enumerate(m.M):
        mem = P.members[f"M{k}"]; L = mem.L()
        for x in (0.0, L):
            N_ = mem.axial(x, "Combo 1"); T = mem.torque(x, "Combo 1")
            My = mem.moment("My", x, "Combo 1"); Mz = mem.moment("Mz", x, "Combo 1")
            Vy = mem.shear("Fy", x, "Combo 1"); Vz = mem.shear("Fz", x, "Combo 1")
            sig = abs(N_)/s["A"] + np.hypot(My, Mz)*s["c"]/s["I"]; tau = abs(T)*s["c"]/s["J"] + 2*np.hypot(Vy, Vz)/s["A"]
            vm.append(np.sqrt(sig**2 + 3*tau**2))
    return U, R, max(vm)

m = f.Model("out/v3_graph.json"); F4, R4 = f.supports(m)
vert = {F4[0]: "xyz", F4[1]: "y", F4[2]: "y", F4[3]: "y", R4[0]: "yz", R4[1]: "y", R4[2]: "y", R4[3]: "y"}
roof = m.ensure_node([1702.5, 947.5, 318], 2.0)
cases = {
  "Tam araç 3g": (f.mass_loads(m, s, (0, -3, 0)), vert),
  "Burulma 500 N·m": ({F4[0]: np.array([0, 500., 0]), F4[2]: np.array([0, 500., 0]), F4[1]: np.array([0, -500., 0]), F4[3]: np.array([0, -500., 0])}, {i: "xyz" for i in R4}),
  "700 N çatı yan rayı": ({roof: np.array([0, -700., 0])}, {i: "xyz" for i in F4 + R4}),
}
out = {}
for name, (loads, fixed) in cases.items():
    U1, res = f.solve(m, s, loads, fixed)
    vm1 = max(r["vm"] for r in res)
    U2, R2, vm2 = pynite_solve(m, loads, fixed)
    Ftot = sum(np.asarray(v) for v in loads.values())
    dmax = np.max(np.abs(U1 - U2)[[6*i+k for i in range(m.n) for k in range(3)]])
    umax = np.max(np.abs(U1)[[6*i+k for i in range(m.n) for k in range(3)]])
    out[name] = dict(vm_bizim=round(vm1, 2), vm_pynite=round(vm2, 2), fark_yuzde=round(100*abs(vm1-vm2)/vm2, 3),
                     u_maks=round(umax, 3), u_fark_maks=round(float(dmax), 5),
                     denge_hatasi_N=round(float(np.linalg.norm(Ftot + R2)), 4), toplam_yuk_N=np.round(Ftot, 1).tolist())
    print(name, out[name])
json.dump(out, open("out/dogrulama_pynite.json", "w"), ensure_ascii=False, indent=1)

# ham karşılaştırma (yuvarlamasız): bir düğümün iki çözücüdeki yer değiştirmesi
loads, fixed = cases["Tam araç 3g"]
U1, _ = f.solve(m, s, loads, fixed); U2, R2, _ = pynite_solve(m, loads, fixed)
i = m.nid([1450, 0, 240])
print("koltuk düğümü bizim :", U1[6*i:6*i+3]); print("koltuk düğümü PyNite:", U2[6*i:6*i+3])
print("tepki toplamı PyNite:", R2, " max |ΔU| =", np.abs(U1-U2).max())
