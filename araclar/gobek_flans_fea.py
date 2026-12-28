"""Göbek flanşı FEA (Rev E): rulman oturması sabit, tekerden gelen yük 4 saplama deliğinde. python3 araclar/gobek_flans_fea.py FL-F|FL-R
Yük: 1,2 g viraj (dış teker, 27 Ara yükleri): yanal ve düşey kuvvetin göbekteki momenti. Yerel: z dingil ekseni, 0 rulman ortası."""
import subprocess, re, json, sys, numpy as np
a = sys.argv[1]; f = f"out/v13/gobek/{a}.step"; ad = "on" if a == "FL-F" else "arka"
Y = json.load(open("out/v13/pivot_yukleri.json"))[f"{ad}|1.2g_viraj_dis"]; F = np.sum([v for v in Y.values()], axis=0)       # tekerin şaseye verdiği toplam = temas kuvveti
R = .279; M = abs(F[2]) * R; print(a, "temas N", F.round(), "moment Nm", round(M))
t = subprocess.run(["cad", "step", "solve", f], capture_output=True, text=True).stdout
L = [(m[0], float(m[1]), np.array([float(q) for q in m[2:5]]), m[5]) for m in re.findall(r"^\s+(\S*face \d+)\s+([\d.e+]+) mm\^2\s+at \(([-\d.]+), ([-\d.]+), ([-\d.]+)\)\s+(\w+)", t, re.M)]
sab = [r for r, ar, c, tip in L if tip == "cylinder" and abs(ar - 2 * np.pi * 17.5 * 60) < 2500 and -45 < c[2] < 17 and np.hypot(*c[:2]) < 6 and ar > 3000]
dl = [(r, c) for r, ar, c, tip in L if tip == "cylinder" and abs(np.hypot(*c[:2]) - 40) < 1 and c[2] > 45]; assert sab and len(dl) == 4, (sab, len(dl), L)
yk = [dict(faces=[r], type="force", vector_N=[0, float(F[1] / 4), float(F[2] / 4 + np.sign(c[1]) * M * 1000 / 4 / abs(c[1]) * (1 if F[2] < 0 else -1))]) for r, c in dl]
json.dump(dict(fixtures=[dict(faces=sab, type="fixed")], loads=yk, material=dict(name="42CrMo4 +QT", E_MPa=210000, nu=.3, yield_MPa=650, density_t_per_mm3=7.85e-9), mesh=dict(size_mm=2.5), margin=1), open(f"out/v13/gobek/{a}_calisma.json", "w"))
r = subprocess.run(["cad", "step", "solve", f, "--study", f"out/v13/gobek/{a}_calisma.json", "--out", f"out/v13/gobek/{a}_s", "--json"], capture_output=True, text=True); print(a, r.returncode, r.stdout[-200:] if r.returncode else "tamam")
