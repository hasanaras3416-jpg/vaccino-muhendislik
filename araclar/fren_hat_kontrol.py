"""Fren hatlarının (Rev D, taban altı) bütün mekanik parçalarla çakışma ve en küçük boşluk kontrolü → out/fren_hat_kontrol.json"""
import sys, json
from pathlib import Path
sys.path.insert(0, "src")
import build123d as bd
import arac_tam as AT, fren as FR
mek = [c for c in AT._yapraklar(AT.mekanik_parcalar()) if not (c.label or "").startswith("fren_")]
rap = []
for h in FR.hatlar():
    hb = h.bounding_box(); en = (1e9, None); cak = []
    for c in mek:
        cb = c.bounding_box()
        if cb.max.X < hb.min.X - 40 or cb.min.X > hb.max.X + 40 or cb.max.Y < hb.min.Y - 40 or cb.min.Y > hb.max.Y + 40 or cb.max.Z < hb.min.Z - 40 or cb.min.Z > hb.max.Z + 40: continue
        try:
            d = h.distance_to(c)
        except Exception:
            continue
        if d < en[0]: en = (d, c.label)
        if d < 1e-6:
            try:
                v = (h & c).volume
                if v > 0.5: cak.append([c.label, round(v, 1)])
            except Exception: pass
    rap.append(dict(hat=h.label, en_yakin_mm=round(en[0], 2), en_yakin=en[1], cakisma=cak))
    print(rap[-1])
Path("out/fren_hat_kontrol.json").write_text(json.dumps(rap, ensure_ascii=False, indent=1))
