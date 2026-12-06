"""Site akış animasyonları için hat merkez çizgileri → export/site/hatlar.json (site çerçevesi, metre).
Fren: src/fren.py hat_yollari() (CAD tüpleriyle aynı). Elektrik: araclar/elektrik_demet.py konumları, şerit kurallı dik güzergâh
(48 V güç hatları sağ alt şeritten, 12 V yardımcı hatlar sağ orta, veri ve CAN sol alt şeritten). Çalıştır: cad run araclar/site_hatlar.py"""
import sys, json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / "src")); sys.path.insert(0, str(R / "araclar"))
import build123d  # noqa: F401
import fren as FR, elektrik_demet as ED
O = (1475.0, -164.0, 0.0)
def site(p): return [round((p[0] - O[0]) / 1000, 4), round((p[1] - O[1]) / 1000, 4), round((p[2] - O[2]) / 1000, 4)]

fren = []
for pts, ad, renk in FR.hat_yollari():
    devre = "motorlu" if "mc2" in ad else ("on" if "_on" in ad and "arka" not in ad else "arka")
    fren.append(dict(ad=ad, devre=devre, noktalar=[site(p) for p in pts]))

def tur(islev, kesit):
    s = (islev + " " + kesit).lower()
    if "bobin" in s: return "acil"
    if any(k in s for k in ("can", "uart", "ethernet", "hall", "pot", "lamba", "düzenek", "412")): return "veri"
    if "48 v" in s or "faz" in s or "4 mm" in s: return "48v"
    return "12v"
SERIT = {"48v": (35.0, -470.0), "12v": (120.0, -430.0), "veri": (35.0, 470.0), "acil": (160.0, 440.0)}
elektrik = []
for no, a, b, islev, kesit, renk, akim, sig in ED.DEMET:
    t = tur(islev, kesit); y, z = SERIT[t]
    A, B = ED.KONUM[a], ED.KONUM[b]
    yol = [A, (A[0], y, A[2]), (A[0], y, z), (B[0], y, z), (B[0], B[1], z), B]
    temiz = [yol[0]]
    for p in yol[1:]:
        if max(abs(p[i] - temiz[-1][i]) for i in range(3)) > 1: temiz.append(p)
    elektrik.append(dict(no=no, kaynak=a, hedef=b, islev=islev, tur=t, noktalar=[site(p) for p in temiz]))
bilesen = {k: site(v) for k, v in ED.KONUM.items()}
out = R / "export/site/hatlar.json"
out.write_text(json.dumps(dict(fren=fren, elektrik=elektrik, bilesen=bilesen), ensure_ascii=False, separators=(",", ":")))
print(out, len(fren), len(elektrik))
