"""Vaccino ana şase — STEP'teki dolu Ø30 çubuk modelinden çıkarılan iskelet,
içi boş 30x30x2 kare profil (veya karşılaştırma için Ø30x2 boru) olarak yeniden kuruldu.
Eksenler STEP ile aynı: X boyuna (0 = burun), Y düşey (0 = taban borusu ekseni), Z yanal.
Malzeme: Al 6061-T6 (ρ = 2.70 g/cm³)."""
import json
from pathlib import Path
import build123d as bd
from cad import model
from cad.build123d import memo

G = json.loads((Path(__file__).parent.parent / "out" / "frame_graph_clean.json").read_text())
NODES = [bd.Vector(*p) for p in G["nodes"]]
MEMBERS = G["members"]
RHO = 2.70e-6  # kg/mm³
EXTRA_NODES = {6, 16, 21, 23}  # STEP'te ayrı gövde olan iki ön cam/A-direk çubuğu ve bağlı düğümler


def _frame(a: bd.Vector, b: bd.Vector):
    d = (b - a).normalized()
    up = bd.Vector(0, 1, 0)
    if abs(d.dot(up)) > 0.95:          # düşey çubuk: yüzler X/Z'ye bakar
        up = bd.Vector(1, 0, 0)
    y = (up - d * up.dot(d)).normalized()
    x = y.cross(d)
    return bd.Plane(origin=a, x_dir=x, z_dir=d)


def bar(a, b, kind, size):
    """size: kare için kenar, boru için dış çap"""
    L = (b - a).length
    pl = _frame(a, b)
    if kind == "kare":
        prof = bd.Rectangle(size, size)
    else:
        prof = bd.Circle(size / 2)
    return (pl * bd.extrude(prof, L)).solid()


@memo
def tube_frame(kind: str, outer: float, wall: float):
    outs, ins = [], []
    for m, (i, j) in enumerate(MEMBERS):
        a, b = NODES[i], NODES[j]
        outs.append(bar(a, b, kind, outer))
        # iç boşluk düğüm merkezleri arasında; komşu borunun cidarı da (iç birleşimde) açılır,
        # bu kopyalanmış (coped) bağlantıya göre ~0.6 kg eksik sayar -> raporda düzeltildi
        ins.append(bar(a, b, kind, outer - 2 * wall))
    # Not: Ø boru (silindir) birleşimi OCC'de geçersiz çıkıyor; boru varyantı yalnız kiriş modelinde hesaplanır
    res = outs[0].fuse(*outs[1:]).cut(ins[0].fuse(*ins[1:]))
    assert res.is_valid and res.volume > 0
    return res


def battery_box():
    bb = G["battery"]
    mn, mx = bd.Vector(*bb["min"]), bd.Vector(*bb["max"])
    box = bd.Box(*(mx - mn), align=bd.Align.MIN).moved(bd.Location(mn))
    box.label = "aku_rezerv"
    box.color = "#3a3a3a"
    return box


@model
def sase_kare_30x30x2():
    fr = tube_frame("kare", 30.0, 2.0)
    fr.label = "sase_kare_30x30x2"
    fr.color = "#b8c4cf"
    return fr


@model
def sase_ve_aku():
    fr = tube_frame("kare", 30.0, 2.0)
    fr.label = "sase_kare_30x30x2"
    fr.color = "#b8c4cf"
    return bd.Compound([fr, battery_box()])


if __name__ == "__main__":
    k = sase_kare_30x30x2()
    sase_ve_aku()
    for h in (k,):
        s = h.shape
        c = s.center(bd.CenterOf.MASS)
        print(h.id, "hacim", round(s.volume / 1e3, 1), "cm3  kütle", round(s.volume * RHO, 2), "kg  AM",
              [round(v, 1) for v in c])
