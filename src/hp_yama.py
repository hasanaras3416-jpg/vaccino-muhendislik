"""Sert nokta yaması (13 Ara 2026): VACCINO_HP_YAMA ortam değişkeni bir json dosyası gösteriyorsa, analiz varyantları için
ön köşe sert noktalarını (v5 koordinatı) değiştirir. Asıl tasarım dosyaları (out/susp_kinematik*.json) değişmez.

json biçimi: {"ad": "...", "on": {"TRo": [x, y, z], "TRi": [x, y, z]}, "donus_ic": 23.6, "donus_dis": 20.7}
- v5 json'u (out/susp_kinematik_v5.json) doğrudan yamanır.
- gobek.py'nin okuduğu eski json (out/susp_kinematik.json) v5'in z − 35 kopyasıdır (on_kose_v11.IZ_EK) → z_ofset=−35."""
import json, os
from pathlib import Path

def yama():
    f = os.environ.get("VACCINO_HP_YAMA")
    return json.loads(Path(f).read_text()) if f else None

def uygula(D, z_ofset=0.0):
    Y = yama()
    if not Y: return D
    for ad in ("on", "arka"):
        for k, v in (Y.get(ad) or {}).items():
            D[ad]["hardpoint"][k] = [float(v[0]), float(v[1]), float(v[2]) + z_ofset]
    return D
