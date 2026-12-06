# /// script
# dependencies = ["cad[build123d]"]
# ///
"""Şase boruları (Ø30) ↔ kabuk/cam parçaları arası hava boşluğu. Çıktı: out/kabuk_bosluk_v5.json
Boşluk = boru eksen noktasının en yakın kabuk parçasına uzaklığı − 15 mm (boru yarıçapı). Hedef ≥ 5 mm."""
import sys, json
from pathlib import Path
import numpy as np, build123d as bd
sys.path.insert(0, str(Path(__file__).parent))
import gt_kabuk_cad as GK
ROOT = Path(__file__).parent.parent
UY = json.loads((ROOT / sys.argv[1] if len(sys.argv) > 1 else ROOT / "out/sase_v4_uyeler.json").read_text())
P = [p for p in GK.parcalar_ham() if (p.label or "").startswith(("kabuk_", "cam_"))]
kut = [(p, p.bounding_box()) for p in P]
sonuc = []
for u in UY:
    a, b = np.array(u["a"]), np.array(u["b"]); L = np.linalg.norm(b - a); n = max(3, int(L / 40))
    enk = (1e9, None, None)
    for t in np.linspace(0, 1, n):
        q = a + t * (b - a); v = bd.Vector(*q)
        for p, bb in kut:
            if not (bb.min.X - 60 < q[0] < bb.max.X + 60 and bb.min.Y - 60 < q[1] < bb.max.Y + 60 and bb.min.Z - 60 < q[2] < bb.max.Z + 60): continue
            d = p.distance_to(v) - 15.0
            if d < enk[0]: enk = (d, p.label, q.round(0).tolist())
    if enk[1]: sonuc.append(dict(i=u["i"], g=u["g"], a=u["a"], b=u["b"], bosluk=round(enk[0], 1), parca=enk[1], nokta=enk[2]))
sonuc.sort(key=lambda r: r["bosluk"])
(ROOT / "out/kabuk_bosluk_v5.json").write_text(json.dumps(sonuc, indent=1, ensure_ascii=False))
for r in sonuc[:40]: print(r["bosluk"], r["i"], r["g"], r["parca"], r["nokta"], r["a"], r["b"])
print("5 mm altı:", sum(r["bosluk"] < 5 for r in sonuc), "/", len(sonuc))
