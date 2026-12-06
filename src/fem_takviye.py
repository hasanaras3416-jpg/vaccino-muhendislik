"""Takviye hassasiyet çalışması: her öneri tek tek ve hep birlikte eklenir, burulma + koltuk 3g + devrilme yan
durumları yeniden çözülür. Kütle artışı 30x30x2 kare (0.605 kg/m) ile."""
import json, importlib.util, copy
import numpy as np
spec = importlib.util.spec_from_file_location("fem", "src/fem_cerceve.py"); fem = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fem)

BASE_NODES = [p.copy() for p in fem.NODES]; BASE_MEM = list(fem.MEM)

def add_member(p, q):
    a = fem.node_at(np.array(p, float), 1.0)
    if a is None:
        try: a = fem.split_at(p)
        except ValueError: fem.NODES.append(np.array(p, float)); a = len(fem.NODES) - 1
    b = fem.node_at(np.array(q, float), 1.0)
    if b is None:
        try: b = fem.split_at(q)
        except ValueError: fem.NODES.append(np.array(q, float)); b = len(fem.NODES) - 1
    fem.MEM.append((a, b))
    return np.linalg.norm(np.array(q, float) - np.array(p, float))

def mirror(p): return [p[0], p[1], -p[2]]

TAKVIYE = {
 "T1 burun taban X çaprazı (x175-475)": [([175,0,-250],[475,0,250]), ([175,0,250],[475,0,-250])],
 "T2 burun taban X çaprazı (x475-770)": [([475,0,-250],[770,0,250]), ([475,0,250],[770,0,-250])],
 "T3 burun yan çapraz (z=±250, x0 taban→x770 üst)": [([0,250,250],[770,0,250]), ([0,250,-250],[770,0,-250])],
 "T4 ön süsp. çemberleri x=370/500 (karar 19.9)": [([370,0,250],[370,246,250]), ([370,0,-250],[370,246,-250]),
      ([370,246,-250],[370,246,250]), ([500,0,250],[500,246,250]), ([500,0,-250],[500,246,-250]), ([500,246,-250],[500,246,250])],
 "T5 arka halka taban enine (x2150, z±250)": [([2150,0,-250],[2150,0,250])],
 "T6 arka halka omuz enine (x2150, y549)": [([2150,549.2,-600],[2150,549.2,600])],
 "T7 çatı orta enine (x1702)": [([1702.5,947.5,-318],[1702.5,947.5,318])],
 "T9 arka basamak taban çaprazı (2150,±600)->(2300,±250)": [([2150,0,600],[2300,0,250]), ([2150,0,-600],[2300,0,-250])],
 "T10 arka basamak dikme çaprazı (2150,y400,±600)->(2300,0,±250)": [([2150,400,600],[2300,0,250]), ([2150,400,-600],[2300,0,-250])],
 "T11 koltuk enine rayları (x=1450 ve 1850, taban)": [([1450,0,-600],[1450,0,-240]), ([1450,0,-240],[1450,0,240]), ([1450,0,240],[1450,0,600]),
      ([1850,0,-600],[1850,0,-240]), ([1850,0,-240],[1850,0,240]), ([1850,0,240],[1850,0,600])],
 "T8 kabin yan çapraz (z=±600, x1150 taban→x2150 y400)": [([1150,0,600],[2150,400,600]), ([1150,0,-600],[2150,400,-600])],
}

def reset():
    fem.NODES[:] = [p.copy() for p in BASE_NODES]; fem.MEM[:] = list(BASE_MEM)

def evaluate(keys):
    reset(); L = 0
    for k in keys:
        for p, q in TAKVIYE[k]: L += add_member(p, q)
    fem.X = np.array(fem.NODES); fem.n = len(fem.NODES)
    r = fem.run(fem.kesit("kare"))
    d = {o["durum"]: o for o in r}
    tor = d["Burulma (500 N·m, ön düğümler x=475)"]
    seat = d["Koltuk 850 N — 3g dikey (çukur)"]
    worst_roll = max((o for o in r if o["durum"].startswith("Devrilme")), key=lambda o: o["vm_maks_MPa"])
    return dict(ek_boy_m=round(L/1000, 2), ek_kg=round(L/1000*0.605, 2), K_burulma=tor["K_burulma_Nm_derece"],
                burulma_vm=tor["vm_maks_MPa"], koltuk3g_vm=seat["vm_maks_MPa"], koltuk3g_SF_HAZ=seat["SF_HAZ"],
                koltuk_cokme_1g=d["Koltuk 850 N — 1g statik"]["koltuk_cokme_mm"],
                K_egilme=d["Eğilme (1000 N, koltuk bölgesi)"]["K_egilme_N_mm"],
                devrilme_vm=worst_roll["vm_maks_MPa"], devrilme_sehim=max(o["yuk_noktasi_sehim_mm"] for o in r if o["durum"].startswith("Devrilme")))

rows = {"Mevcut (STEP)": evaluate([])}
for k in TAKVIYE: rows[k] = evaluate([k])
rows["Paket A (T1+T2+T4+T5+T6+T7)"] = evaluate(["T1 burun taban X çaprazı (x175-475)", "T2 burun taban X çaprazı (x475-770)",
    "T4 ön süsp. çemberleri x=370/500 (karar 19.9)", "T5 arka halka taban enine (x2150, z±250)",
    "T6 arka halka omuz enine (x2150, y549)", "T7 çatı orta enine (x1702)"])
rows["Paket C (A + T9 + T10) — kapıyı kapatmaz"] = evaluate(["T1 burun taban X çaprazı (x175-475)", "T2 burun taban X çaprazı (x475-770)",
    "T4 ön süsp. çemberleri x=370/500 (karar 19.9)", "T5 arka halka taban enine (x2150, z±250)",
    "T6 arka halka omuz enine (x2150, y549)", "T7 çatı orta enine (x1702)",
    "T9 arka basamak taban çaprazı (2150,±600)->(2300,±250)", "T10 arka basamak dikme çaprazı (2150,y400,±600)->(2300,0,±250)"])
rows["Paket E (C + T11 koltuk rayları)"] = evaluate(["T1 burun taban X çaprazı (x175-475)", "T2 burun taban X çaprazı (x475-770)",
    "T4 ön süsp. çemberleri x=370/500 (karar 19.9)", "T5 arka halka taban enine (x2150, z±250)",
    "T6 arka halka omuz enine (x2150, y549)", "T7 çatı orta enine (x1702)",
    "T9 arka basamak taban çaprazı (2150,±600)->(2300,±250)", "T10 arka basamak dikme çaprazı (2150,y400,±600)->(2300,0,±250)",
    "T11 koltuk enine rayları (x=1450 ve 1850, taban)"])
rows["Paket D (C + T3 burun yan)"] = evaluate(["T1 burun taban X çaprazı (x175-475)", "T2 burun taban X çaprazı (x475-770)",
    "T4 ön süsp. çemberleri x=370/500 (karar 19.9)", "T5 arka halka taban enine (x2150, z±250)",
    "T6 arka halka omuz enine (x2150, y549)", "T7 çatı orta enine (x1702)",
    "T9 arka basamak taban çaprazı (2150,±600)->(2300,±250)", "T10 arka basamak dikme çaprazı (2150,y400,±600)->(2300,0,±250)",
    "T3 burun yan çapraz (z=±250, x0 taban→x770 üst)"])
for k, v in rows.items(): print(f"{k:55s} {v}")
json.dump(rows, open("out/takviye_sonuc.json", "w"), ensure_ascii=False, indent=1)
