"""Kritik düğüm (1150,0,600) yerel katı modeli: 6 adet Ø30x2 boru, düğümden 150 mm saplama.
Düğüm merkezinde dolu Ø30 küre = kaynak kümesi yaklaşımı. Köşebentli varyant: taban düzleminde (y=0)
ve yan düzlemde (z=600) 3 mm Al plakalar."""
import numpy as np
import build123d as bd
from cad import model

C = np.array([1150.0, 0.0, 600.0])
DIRS = {"gecis_capraz": [-0.736, 0, -0.677], "enine": [0, 0, -1], "taban_rayi": [1, 0, 0],
        "dikme": [0, 1, 0], "x_capraz": [0.64, 0, -0.768], "esik_capraz": [0.857, 0.514, 0]}
STUB = 150.0

def _cyl(r, start, d, L):
    d = np.asarray(d, float); d /= np.linalg.norm(d)
    return bd.Solid.make_cylinder(r, L, bd.Plane(origin=tuple(C + d * start), z_dir=tuple(d)))

def gusset_plates():
    plates = []
    # taban düzlemi y=0: geçiş çaprazı ile taban rayı arasındaki yelpaze, 110 mm yarıçap (çokgen), kalınlık 3 (y ±1.5)
    a0 = np.arctan2(-0.677, -0.736); a1 = 0.0          # x-z düzleminde açılar (x ekseni, z ikinci)
    angs = np.linspace(a0, a1 + 2*np.pi if a1 < a0 else a1, 12)
    pts = [(C[0], C[2])] + [(C[0] + 110*np.cos(a), C[2] + 110*np.sin(a)) for a in angs]
    face = bd.Polygon(*[(x, z) for x, z in pts], align=None)
    pl = bd.Plane(origin=(0, -1.5, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))   # yerel (x,y)->(x,z)
    # Plane with z=-Y: local x->X, local y = z × x = (-Y)×X = +Z
    plates.append(bd.extrude(pl * face, 3).solid())
    # yan düzlem z=600: taban rayı (+x) ile dikme (+y) arası üçgen 110 mm bacaklı
    tri = bd.Polygon((C[0], 0), (C[0] + 110, 0), (C[0], 110), align=None)
    pl2 = bd.Plane(origin=(0, 0, C[2] - 1.5), x_dir=(1, 0, 0), z_dir=(0, 0, 1))
    plates.append(bd.extrude(pl2 * tri, 3).solid())
    return plates

def joint(gusset):
    outs = [_cyl(15, 0, d, STUB) for d in DIRS.values()] + [bd.Solid.make_sphere(15).moved(bd.Location(tuple(C)))]
    ins = [_cyl(13, 15, d, STUB - 15 + 1) for d in DIRS.values()]
    if gusset: outs += gusset_plates()
    s = outs[0].fuse(*outs[1:]).cut(ins[0].fuse(*ins[1:]))
    s = s.solids()[0] if len(s.solids()) == 1 else s
    assert s.is_valid, "geçersiz katı"
    s.label = "dugum"
    return s

@model
def dugum_kosebentsiz():
    return joint(False)

@model
def dugum_kosebentli():
    return joint(True)

if __name__ == "__main__":
    for h in (dugum_kosebentsiz(), dugum_kosebentli()):
        print(h.id, round(h.shape.volume), "mm3", len(h.shape.solids()), "solid")
