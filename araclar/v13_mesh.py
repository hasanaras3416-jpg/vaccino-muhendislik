"""V12 dış parçaları + V13 şase üçgen ağları → npz (tarama/çakışma/GLB için). cad run araclar/v13_mesh.py CIKTI.npz a.step b.step ..."""
import build123d as bd, numpy as np, sys, os; sys.path.insert(0, "src")
import alt_sase_v13 as A
O = {}
def ekle(ad, s):
    try: v, t = s.tessellate(0.15, 0.25)
    except AttributeError: print('çizilemeyen yüz', ad); return
    k = ad; i = 1
    while k + "|v" in O: i += 1; k = f"{ad}#{i}"
    O[k + "|v"] = np.array([[q.X, q.Y, q.Z] for q in v], np.float32); O[k + "|t"] = np.array(t, np.uint32)
if sys.argv[2:] == ['ust']:
    import ust_sase_v13 as U
    for a, s, _, _ in U.kati(): ekle('ust_' + a, s)
elif sys.argv[2:]:
    for f in sys.argv[2:]:
        kok = bd.import_step(f)
        if not kok.children:
            for n, q in enumerate(kok.solids() or kok.faces()): ekle(f"govde_{n}", q)
        for ch in kok.children:
            if not ch.solids():
                for n, q in enumerate(ch.faces()): ekle(f"{ch.label or "yuzey"}_{n}", q)
            if ch.label and ch.label not in ("sase",):
                for q in ch.solids(): ekle(ch.label, q)
else:
    for a, s, t in A.sase(): ekle(a, s)
np.savez(sys.argv[1], **O); print(sys.argv[1], len(O) // 2)
