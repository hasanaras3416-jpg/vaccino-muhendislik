"""Tam şase Rev D (alt + üst + flanş + motor asma plakaları) tek STEP, güncel modelden. cad run --with openpyxl araclar/v13_tam_sase_step.py CIKTI.step"""
import sys, openpyxl, build123d as bd; sys.path[:0] = ["src"]
import alt_sase_v13 as A, ust_sase_v13 as U, tahrik_detay as T
RENK = dict(profil=(.62, .66, .7), plaka=(.95, .6, .2), talasli=(.2, .45, .85), ust=(.45, .55, .65), civata=(.35, .65, .4))
def ek(s, ad, c): s = bd.Solid(s.solids()[0].wrapped); s.label = ad; s.color = bd.Color(*RENK[c]); return s
def motor_asma():
    """Cıvatalı motor taşıyıcılar. P1'in motor tarafındaki 4 × M8 çemberi (PCD 62) ÖLÇÜLMEDİ [VARSAYIM]; P3 askısı y 231'de (enine altı) biter."""
    p3 = T.motor_kelepcesi() - bd.Box(400, 60, 400, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((2380, 231, -100)))
    return [("P1_motor_plakasi_sol_PCD_OLCULMEDI", T.plaka("sol")), ("P1_motor_plakasi_sag_PCD_OLCULMEDI", T.plaka("sag")), ("P3_motor_kelepcesi", max(p3.solids(), key=lambda q: q.volume))]
if __name__ == "__main__":
    no = {}; W = openpyxl.load_workbook("export/v13_RevD/1_ALT_SASE/D_Kesim_Listesi.xlsx")
    for sf, k in (("Profiller", 12), ("Plakalar", 7)):
        for r in list(W[sf].iter_rows(values_only=True))[1:]: no |= {a: r[0] for a in str(r[k]).split(", ")}
    alt = [ek(s, no.get(a.removeprefix("plk_"), "D-B01") + " " + a.removeprefix("plk_"), t) for a, s, t in A.sase()]; ust = [ek(s, "UST " + a, "ust") for a, s, *_ in U.kati()] + [ek(f, "FLANS " + str(a), "plaka") for a, f in U.flanslar()]; mot = [ek(s, a, "civata") for a, s in motor_asma()]
    C = bd.Compound(label="VACCINO_V13_RevD_SASE", children=[bd.Compound(label=k, children=v) for k, v in (("ALT_SASE", alt), ("UST_SASE", ust), ("MOTOR_TASIYICI_CIVATALI", mot))]); n = len(C.solids()); v = sum(x.volume for x in C.solids())
    bd.export_step(C, sys.argv[1]); b = bd.import_step(sys.argv[1]); q = b.solids(); bb = b.bounding_box(); kg = lambda L: round(sum(s.volume for s in L) * 2.7e-6, 2)
    for a, s in motor_asma():
        for d, k, t in A.sase():
            i = s & k; i = i.volume if i is not None and hasattr(i, "volume") else 0
            if i > 1: print("ÇAKIŞMA", a, d, round(i))
    print("alt", len(alt), "üst", len(ust), "motor", len(mot), "katı", n, "geri okunan", len(q), "geçersiz", sum(not x.is_valid for x in q), "hacim farkı %", round(100 * abs(sum(x.volume for x in q) / v - 1), 5))
    print("zarf", [round(c) for c in tuple(bb.min) + tuple(bb.max)], "kg alt", kg(alt), "üst", kg(ust), "motor", kg(mot), "şase toplam", round(kg(alt) + kg(ust), 2))
