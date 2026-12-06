import importlib.util, json, numpy as np
spec = importlib.util.spec_from_file_location("f", "src/fem_v3.py"); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
C = np.array([1150.0, 0.0, 600.0])
DIRS = {"gecis_capraz": [-0.736, 0, -0.677], "enine": [0, 0, -1], "taban_rayi": [1, 0, 0],
        "dikme": [0, 1, 0], "x_capraz": [0.64, 0, -0.768], "esik_capraz": [0.857, 0.514, 0]}
s = f.kesit("boru"); m = f.Model("out/v3_graph.json"); F4, R4 = f.supports(m)
vert = {F4[0]: "xyz", F4[1]: "y", F4[2]: "y", F4[3]: "y", R4[0]: "yz", R4[1]: "y", R4[2]: "y", R4[3]: "y"}
cuts = {}
for k, d in DIRS.items():
    d = np.array(d)/np.linalg.norm(d)
    for dist in (150, 90): cuts[(k, dist)] = m.ensure_node(C + d*dist, 3.0)
U, res = f.solve(m, s, f.mass_loads(m, s, (0, -3, 0)), vert)
out = {}
for k in DIRS:
    i = cuts[(k, 90)]
    out[k] = round(max(r["vm"] for r in res if r["node"] == i), 1)
print("kiriş nominal von Mises, düğümden 90 mm:", out)
json.dump(out, open("out/dugum_kalibrasyon.json", "w"), indent=1)
