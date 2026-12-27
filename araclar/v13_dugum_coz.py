import subprocess, re, json, sys, shutil, os
n = sys.argv[1]; O = "out/v13/dugum"; hp = json.load(open("out/susp_kinematik.json")); H = hp["on" if "on" in n else "arka"]["hardpoint"]
kes = {"N1_arka_LF": [("x", 2240), ("x", 2540), ("y", 110), ("z", 120)], "N2_arka_ust": [("x", 2165), ("x", 2600), ("y", 100), ("z", 120)], "N3_on_ust": [("y", 100), ("x", 579), ("x", 380), ("z", 120)]}[n]
t = subprocess.run(["cad", "step", "solve", f"{O}/{n}.step"], capture_output=True, text=True).stdout
F = [(m[0], float(m[1]), dict(x=float(m[2]), y=float(m[3]), z=float(m[4])), m[5]) for m in re.findall(r"(\S+/face \d+)\s+([\d.]+) mm\^2\s+at \(([-\d.]+), ([-\d.]+), ([-\d.]+)\)\s+(\w+)", t)]
if not F: F = [(m[0], float(m[1]), dict(x=float(m[2]), y=float(m[3]), z=float(m[4])), m[5]) for m in re.findall(r"^\s+(\S*face \d+)\s+([\d.e+]+) mm\^2\s+at \(([-\d.]+), ([-\d.]+), ([-\d.]+)\)\s+(\w+)", t, re.M)]
sab = [r for r, a, c, tip in F if tip == "plane" and any(abs(c[k] - v) < 0.01 for k, v in kes)]
J = json.load(open(f"{O}/{n}.json")); L = []
for y in J["yuk"]:
    p = H[y["nokta"]]; tol = 9 if y["nokta"] == "SH_U" else 0.3; d = [r for r, a, c, tip in F if tip == "cylinder" and abs(a - 3.14159 * 10.2 * (10 if tol > 1 else 6)) < 5 and abs(c["y"] - p[1]) < tol and abs(c["z"] - p[2]) < tol and abs(c["x"] - p[0]) < 35]
    assert len(d) == 2, (y, d); L.append(dict(faces=d, type="force", vector_N=y["F"]))
print(n, "sabit", len(sab), "yük", L, flush=True)
json.dump(dict(fixtures=[dict(faces=sab, type="fixed")], loads=L, material=dict(name="6061-T6", E_MPa=68900, nu=0.33, yield_MPa=240, density_t_per_mm3=2.7e-9), mesh=dict(size_mm=float(os.environ.get("AG", "3.0"))), margin=1), open(f"{O}/{n}_calisma.json", "w"))
shutil.rmtree(f"{O}/{n}_sonuc", ignore_errors=True)
r = subprocess.run(["cad", "step", "solve", f"{O}/{n}.step", "--study", f"{O}/{n}_calisma.json", "--out", f"{O}/{n}_sonuc", "--json"], capture_output=True, text=True); print(n, r.returncode, r.stdout[-300:] if r.returncode else "")
