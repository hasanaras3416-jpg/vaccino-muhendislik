"""A1 (12 Ara, kaptan onayı): madde 46h bagajı için düğüm 33–35 borusu (B068, x 2680, y 722) cıvatalı flanşla sökülebilir.
Şase v4 çubuk FEM'i iki hâlde: boru takılı (flanş rijit kabul, v4 ile aynı model) ve boru sökülü (alt sınır; flanşın gerçek
rijitliği bu ikisinin arasında). Yük durumları fem_v3.run_all (1 g, 3 g, burulma, madde 26d çatı 700 N...).
python3 src/fem_46h.py → out/fem_46h.json"""
import json, sys, copy
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__file__))
import fem_v3 as F
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from fem_v4 import Model4, G4                          # fem_v4 modül düzeyinde v3.1/v4 sonuçlarını basıyor
SOKULEN = {33, 35}
s = F.kesit("boru"); out = {}
for ad, G in (("takili", G4), ("sokulu", None)):
    if G is None:
        G = copy.deepcopy(G4); i_ = [i for i, m in enumerate(G4["members"]) if set(m) == SOKULEN]
        assert len(i_) == 1; i_ = i_[0]
        G["members"] = [m for i, m in enumerate(G4["members"]) if i != i_]
        if "groups" in G: G["groups"] = [g for i, g in enumerate(G4["groups"]) if i != i_]
    m = Model4(G, None); rows = []
    for r in F.run_all(m, s):
        rows.append({k: (round(float(v), 3) if isinstance(v, (int, float, np.floating)) else v) for k, v in r.items()})
    out[ad] = dict(boru_m=round(m.length() / 1000, 2), durumlar=rows)
    print(f"### {ad}")
    for r in rows: print(f"  {r['durum'][:58]:58s} SF {r['SF_min']:5.2f}  u {r['u_maks']:5.2f}  " + " ".join(f"{k}={v}" for k, v in r.items() if k in ("K_burulma", "K_egilme")))
json.dump(out, open("out/fem_46h.json", "w"), ensure_ascii=False, indent=1)
