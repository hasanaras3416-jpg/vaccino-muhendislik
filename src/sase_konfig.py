"""Şase v3.1 iki konfigürasyon: TEMEL ve TEMEL + B paketi (D5 kuyruk çaprazı, D10b burun arka taban X, D13 çatı ön yarı X).
Gri = 27 Kas STEP'ten kalan, turuncu = v3.1 eklemeleri, mavi = koltuk rayları, yeşil = B paketi."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import sase_v3 as S

def renk(grup):
    if "B paketi" in grup: return "#16a34a"
    g = grup.split()[0]
    return {"mevcut": "#9aa5b1", "D11": "#2563eb"}.get(g, "#ea580c")

def _uzerinde(p, a, b, tol=1.5):
    a, b, p = np.asarray(a, float), np.asarray(b, float), np.asarray(p, float); d = b - a
    t = (p - a) @ d / (d @ d)
    return -0.02 <= t <= 1.02 and np.linalg.norm(a + np.clip(t, 0, 1) * d - p) < tol

def _dolu_parca(a, b, p, L=90.0, r=15.0):
    """j borusunun p düğümü çevresindeki dolu kesit parçası (balık ağzı kesimi için)."""
    a, b, p = np.asarray(a, float), np.asarray(b, float), np.asarray(p, float); u = (b - a) / np.linalg.norm(b - a)
    t = np.clip((p - a) @ u, 0, np.linalg.norm(b - a)); c = a + t * u
    t0, t1 = max(0.0, t - L / 2), min(np.linalg.norm(b - a), t + L / 2)
    if t1 - t0 < 1: return None
    return bd.Solid.make_cylinder(r, t1 - t0, bd.Plane(origin=tuple(a + t0 * u), z_dir=tuple(u)))

def _seg_mesafe(p1, q1, p2, q2):
    """İki doğru parçası arası en kısa mesafe ve en yakın noktalar."""
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    a, e, f = d1 @ d1, d2 @ d2, d2 @ r
    c, b = d1 @ r, d1 @ d2; den = a * e - b * b
    s_ = np.clip((b * f - c * e) / den, 0, 1) if den > 1e-9 else 0.0
    t_ = (b * s_ + f) / e
    if t_ < 0: t_, s_ = 0.0, np.clip(-c / a, 0, 1)
    elif t_ > 1: t_, s_ = 1.0, np.clip((b - c) / a, 0, 1)
    c1, c2 = p1 + s_ * d1, p2 + t_ * d2
    return float(np.linalg.norm(c1 - c2)), c1, c2

def kur(b_paketi: bool, kopya: bool = True):
    """kopya=True: kesişen her boru çiftinde kısa boru, uzun borunun dolu kesitine göre balık ağzı kesilir
    (X kesişiminde biri sürekli, diğeri iki parça). Grafikte düğümü olmayan geometrik kesişmeler de dahil."""
    secili = [(i, p) for i, p in enumerate(S.BORULAR, 1) if b_paketi or "B paketi" not in p["grup"]]
    uc = {i: (S.X[p["a"]].astype(float), S.X[p["b"]].astype(float)) for i, p in secili}
    oncelik = {i: (float(np.linalg.norm(uc[i][1] - uc[i][0])), -i) for i, _ in secili}
    parts = []
    for i, p in secili:
        a, b = uc[i]
        s = S.boru(a, b)
        s = s.solids()[0] if hasattr(s, 'solids') and len(s.solids()) == 1 else s
        if kopya:
            for j, q in secili:
                if j == i or oncelik[j] < oncelik[i]: continue
                qa, qb = uc[j]
                dist, ci, cj = _seg_mesafe(a, b, qa, qb)
                if dist >= 29.9: continue
                ui, uj = (b - a) / np.linalg.norm(b - a), (qb - qa) / np.linalg.norm(qb - qa)
                sin = max(np.linalg.norm(np.cross(ui, uj)), 0.05)
                kes = _dolu_parca(qa, qb, cj, L=min(2 * 30.0 / sin + 60.0, 2000.0))
                if kes is None: continue
                try:
                    s2 = s - kes
                    if s2.volume > 0.25 * s.volume: s = s2
                except Exception:
                    pass
        s.label = f"B{i:03d}_{p['grup'].split()[0]}"
        s.color = bd.Color(renk(p["grup"]))
        parts.append(s)
    return bd.Compound(children=parts, label="sase")

def boru_dolulari(x0=-1e9, x1=1e9):
    """Kaynaklı parçaların (kulak, sac) boruya göre kesilmesi için dolu boru gövdeleri (B paketi dahil)."""
    out = []
    for p in S.BORULAR:
        a, b = S.X[p["a"]], S.X[p["b"]]
        if max(a[0], b[0]) < x0 or min(a[0], b[0]) > x1: continue
        d = b - a; out.append(bd.Solid.make_cylinder(15.0, float(np.linalg.norm(d)), bd.Plane(origin=tuple(a), z_dir=tuple(d / np.linalg.norm(d)))))
    return out

@model
def sase_temel():
    return kur(False)

@model
def sase_b_paketi():
    return kur(True)

@model
def gorsel_temel():
    """Sunum görseli: Y-yukarı → Z-yukarı döndürülmüş (geometri aynı)."""
    return kur(False).rotate(bd.Axis.X, 90)

@model
def gorsel_b_paketi():
    return kur(True).rotate(bd.Axis.X, 90)

if __name__ == "__main__":
    gorsel_temel(); gorsel_b_paketi()
    for h in (sase_temel(), sase_b_paketi()):
        print(h.id, len(h.shape.solids()), "boru")
