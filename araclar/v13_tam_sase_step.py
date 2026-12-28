"""Tam şase (alt + üst + flanş) tek STEP, güncel modelden; parça adları poz kodlu. cad run --with openpyxl araclar/v13_tam_sase_step.py CIKTI.step"""
import sys, collections, build123d as bd, openpyxl; sys.path[:0] = ["src"]
import alt_sase_v13 as A, ust_sase_v13 as U
no = {}; W = openpyxl.load_workbook("export/v13_RevD/1_ALT_SASE/D_Kesim_Listesi.xlsx")
for sf, k in (("Profiller", 12), ("Plakalar", 7)):
    for r in list(W[sf].iter_rows(values_only=True))[1:]:
        for a in str(r[k]).split(", "): no[a] = r[0]
def ek(s, ad, c): s = bd.Solid(s.solids()[0].wrapped) if len(s.solids()) == 1 else s; s.label = ad; s.color = bd.Color(*c); return s
alt, eksik = [], []
for a, s, t in A.sase():
    k = no.get(a.removeprefix("plk_"), "D-T01" if t == "talasli" else None); eksik += [a] if k is None else []
    alt.append(ek(s, f"{k or ''} {a.removeprefix('plk_')}".strip(), dict(profil=(.62, .66, .7), plaka=(.95, .6, .2), talasli=(.3, .55, .85))[t]))
ust = [ek(s, "UST " + a, (.35, .55, .8)) for a, s, *_ in U.kati()] + [ek(f, "FLANS " + str(a), (.95, .6, .2)) for a, f in U.flanslar()]
C = bd.Compound(label="VACCINO_V13_RevD_SASE", children=[bd.Compound(label="ALT_SASE", children=alt), bd.Compound(label="UST_SASE", children=ust)]); n = len(C.solids()); v = sum(x.volume for x in C.solids())
bd.export_step(C, sys.argv[1]); b = bd.import_step(sys.argv[1]); q = b.solids(); bb = b.bounding_box()
print("alt", len(alt), "üst", len(ust), "katı", n, "geri okunan", len(q), "geçersiz", sum(not x.is_valid for x in q), "hacim farkı %", round(100 * abs(sum(x.volume for x in q) / v - 1), 5), "kod bulunamayan", eksik)
print("zarf", [round(c) for c in tuple(bb.min) + tuple(bb.max)], "kg", round(v * 2.7e-6, 2), "alt kg", round(sum(s.volume for s in alt) * 2.7e-6, 2))
