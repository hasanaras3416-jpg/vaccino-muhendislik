"""Göbek köşesinin bütün parçaları (sol), araç koordinatı (iz 1080), montaj sırasıyla. parcalar(ad) → [(ad, katı, grup, patlatma z kayması)]"""
import json, numpy as np, build123d as bd, gobek as GB, porya_revh as PH
IZ = 35.0
def cyl(a, b, r, ri=0.0): return GB.cyl(a, b, r, ri)
def alti(c, z0, z1, sw): return bd.extrude(bd.Plane(origin=(c[0], c[1], z0)) * bd.RegularPolygon(sw / np.sqrt(3), 6), amount=z1 - z0).solids()[0]
def parcalar(ad):
    x, y = (475.0 if ad == "on" else 2475.0), 115.0; k = lambda s: s.moved(bd.Location((0, 0, IZ))); C = lambda r, a: (x + r * np.cos(np.radians(a)), y + r * np.sin(np.radians(a))); L = []
    e = lambda a, s, g: L.append((a, s.solids()[0] if len(s.solids()) == 1 else s, g)); top = lambda q: bd.Compound(children=q)
    for a, f in (("gobek_flansi", GB.gobek_flansi), ("disk_tasiyici", GB.disk_tasiyici), ("rulman_DAC35720033", GB.rulman)): e(f"{a}_{ad}", k(f(ad)), a)
    if ad == "on":
        e("KM6_MB6_kilit_somunu_on", k(GB.kilit_somunu(ad)), "KM6")
        km = bd.Box(10, 8, 17, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.MIN)).moved(bd.Location((x, y + 12.5, 487))) + cyl([x, y + 12.5, 504], [x, y + 20.5, 504], 5.0); e("kama_DIN6885_AB_10x8x22_on", km, "kama")
    ak = lambda r0, z0, z1: cyl([x, y, z0], [x, y, z1], r0)
    seg = cyl([x, y, 543.5], [x, y, 546.0], 37.6, 32.5) - bd.Box(16, 20, 10).moved(bd.Location((x, y - 36, 545))); e(f"segman_DIN472_72_{ad}", seg, "segman")
    S = []; N = []
    for a in (45, 135, 225, 315):
        c = C(40, a); S.append((cyl([*c, 573], [*c, 578], 7.5) + cyl([*c, 578], [*c, 616], 5.0)).solids()[0]); N.append((alti(c, 602, 612, 17) - cyl([*c, 601], [*c, 613], 5.0)).solids()[0])
    e(f"saplama_M10x43_x4_{ad}", top(S), "saplama"); e(f"bijon_somunu_M10_x4_{ad}", top(N), "bijon")
    D = []; M = []
    for a in (45, 135, 225, 315): c = C(38.1, a); D.append((cyl([*c, 476], [*c, 494.26], 3.96) + cyl([*c, 494.26], [*c, 499.3], 6.3)).solids()[0]); M.append((alti(c, 478, 485, 12.7) - cyl([*c, 477], [*c, 486], 3.96)).solids()[0])
    e(f"civata_5_16_disk_x4_{ad}", top(D), "disk_civata"); e(f"somun_5_16_disk_x4_{ad}", top(M), "disk_somun")
    sx = 58.0 if ad == "on" else -58.0
    e(f"civata_M8x20_kaliper_x2_{ad}", top([(cyl([x + sx, y + d, 505], [x + sx, y + d, 525], 3.95) + cyl([x + sx, y + d, 525], [x + sx, y + d, 533], 6.5)).solids()[0] for d in (31.75, -31.75)]), "kaliper_civata"); return L

def tum(ad):
    """Köşenin tamamı: göbek + porya Rev H + disk + kaliper + teker (+ arkada dış saplama). [(ad, katı, grup)]"""
    import tahrik_detay as TD
    k = lambda s: s.moved(bd.Location((0, 0, IZ))); L = list(parcalar(ad)); o = bd.Location(tuple(PH.nokta(ad)["o"]))
    for a, f in (("fren_diski", GB.disk), ("kaliper_PS1", GB.kaliper), ("kollu_merkez", GB.kollu_merkez), ("jant", GB.jant), ("lastik", GB.lastik), ("civata_M6_jant", GB.jant_vidalari)): L.append((f"{a}_{ad}", k(f(ad)), a))
    g = [PH.govde(ad), PH.yerlestir(PH.ust_catal(), ad, "UBJ"), PH.yerlestir(PH.alt_catal(), ad, "LBJ")]
    for J, C in (("UBJ", PH.CIV_U), ("LBJ", PH.CIV_L)):
        z = -2.0 if J == "UBJ" else 22.0
        for u, t in C: x, y = PH.govde_nokta(ad, J, u, t); g.append(PH.Cz(x, y, 6.5, z, z + 9.6))
    for i, s in enumerate(g): L.append((f"porya_{i}_{ad}", s.moved(o).solids()[0], "porya"))
    if ad == "arka":
        for s in TD.mil_zinciri("sol"):
            if s.label.startswith(("P8", "P9", "P13")): L.append((s.label, k(s), "P9" if s.label.startswith("P9") else s.label[:3].rstrip("_")))
    return L
