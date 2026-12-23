# /// script
# dependencies = ["scipy"]
# ///
"""Vaccino ön köşe v11: rotil cıvatası kingpin yönünde (12 Ara 2026, kaptan onayı).

Sorun (v10): ön porya gözlerindeki SKF GE 10 E'lerin cıvatası x ekseninde (salıncak çatalı). Direksiyon kingpin ekseni
etrafında döner (x'e 86°); tam dönüşte yatakta 23,5° eğim gerekir, GE 10 E en fazla 12°; çatal–göz ≈1,9°'de değer.
Çözüm (v11, Formula Student düzeni): GE 10 E salıncak ucundaki kaynaklı yuvaya preslenir, ekseni kingpin yönünde.
Porya üst ve alt kolunda kingpin eksenine dik iki plakalı çatal + M10 cıvata + iki ara burç. Direksiyon = yatağın kendi
ekseni etrafında dönüş (sınırsız); yatak yalnız yaylanmada eğilir (≈ ±6–7°, sınır 12°).
Kaster, KPI, rotil noktaları (LBJ, UBJ) v10 ile aynı: kinematik değişmez.

15 Ara: iç mafsal Kaz çatalında, TRi (330; 86,81; ±213,68), adaptör VCN-v11-410, rot göz–pim 341 mm; dış teker tam strokta 20,5° (R 5,71 m).
Modeller: on_kose_v11_duz, on_kose_v11_sol (iç teker 22,6°), on_kose_v11_sag (dış teker 20,7°); 13 Ara: Kaz kremayeri, kol 113,9 mm, on_rotil_detay.
Çalıştır: cad run src/on_kose_v11.py   ·   Kontrol: cad model interference <id>"""
import json, sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
from cad.build123d import memo

sys.path.insert(0, str(Path(__file__).parent))
import suspansiyon_cad as SC
import gobek as GB

ROOT = Path(__file__).resolve().parent.parent
SC.D = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text())
import hp_yama; hp_yama.uygula(SC.D); hp_yama.uygula(GB.HP, -35.0)   # 13 Ara: analiz varyantı (VACCINO_HP_YAMA); gobek json'u v5 − 35 z
H = {k: np.array(v, float) for k, v in SC.D["on"]["hardpoint"].items()}
IZ_EK = 35.0
K = (H["UBJ"] - H["LBJ"]) / np.linalg.norm(H["UBJ"] - H["LBJ"])        # kingpin ekseni (alt → üst)

# yuva / yatak / çatal ölçüleri (mm) — GE 10 E: d 10, D 19, B 9 (iç bilezik), C 6 (dış bilezik), eğim ≤12° [Ürün]
YUVA_R, YUVA_H, YATAK_R = 13.5, 20.0, 9.5
ARA = 9.5                     # ara burç boyu (iç bilezik yüzünden çatal plakasına), Ø14
CATAL_G = 9.0 + 2 * ARA       # çatal plakaları arası = 28 (yuva 20 → her yanda 4 mm eğim payı)
PLAKA_T, PLAKA_R = 6.0, 15.0

def cyl(a, b, r, ri=0.0): return SC.cyl(a, b, r, ri)
def tek(s): return s.solids()[0] if len(s.solids()) == 1 else s
def kesis(a, b):
    r = a.intersect(b)
    if r is None: return None
    if isinstance(r, (list, tuple)) or not isinstance(r, bd.Shape):
        r = list(r); return None if not r else (r[0] if len(r) == 1 else bd.Compound(children=r))
    return r
def etiket(s, ad, renk): s = tek(s); s.label = ad; s.color = renk; return s
def disari(J):
    """Kingpin'e dik, tekere doğru (+z) birim vektör."""
    n = np.array([0, 0, 1.0]) - K * K[2]; return n / np.linalg.norm(n)
def kutu_k(merkez, n, boyut):
    """n (radyal) ve K (eksen) çatısında kutu: boyut = (radyal, yanal, eksenel)."""
    pl = bd.Plane(origin=tuple(map(float, merkez)), x_dir=tuple(map(float, n)), z_dir=tuple(map(float, K)))
    return bd.Box(*boyut).moved(pl.location).solid()

def yatak(J):
    """GE 10 E: dış bilezik (yuvada, salıncakla döner) ve iç bilezik (cıvatada, poryayla döner)."""
    kure = bd.Solid.make_sphere(8.0).moved(bd.Location(tuple(J)))
    dis = cyl(J - K * 3, J + K * 3, YATAK_R) - kure
    ic = kesis(kure, cyl(J - K * 4.5, J + K * 4.5, 20)) - cyl(J - K * 6, J + K * 6, 5.0)
    return dis, ic

def salincak_ucu(govde, J, ref, r_saplama):
    """v10 çatalını kaldırır; yuva (eksen K, Ø27×20, Ø19 yatak yatağı) + iki saplama."""
    s = govde - bd.Solid.make_sphere(32.0).moved(bd.Location(tuple(J)))
    for p in ref:                                                      # bacak boruları yönünde saplama
        v = np.asarray(p, float) - J; v[0] *= 1; v /= np.linalg.norm(v)
        s = s + cyl(J + v * (YUVA_R - 2), J + v * 36, r_saplama)
    s = s + cyl(J - K * YUVA_H / 2, J + K * YUVA_H / 2, YUVA_R)
    return s - cyl(J - K * 20, J + K * 20, YATAK_R)

def porya_v11(ad="on"):
    p = GB.porya(ad).moved(bd.Location((0, 0, IZ_EK)))
    x0, y0 = GB.kose(ad)[1][:2]
    for J in (H["LBJ"], H["UBJ"]):
        p = p - bd.Solid.make_sphere(44.0).moved(bd.Location(tuple(J)))   # eski x eksenli göz, çatal yuvaları ve kol ucu
        n = disari(J); d = np.array([x0 - J[0], y0 - J[1], 0.0]); d /= np.linalg.norm(d)   # poryaya doğru
        g = CATAL_G / 2; sg = 1.0 if np.dot(d, K) > 0 else -1.0                           # porya gövdesi K'nın hangi yanında
        for sgn in (-1, 1):                                             # iki plaka (K'ya dik)
            p = p + cyl(J + K * sgn * g, J + K * sgn * (g + PLAKA_T), PLAKA_R)
            p = p + kutu_k(J + n * 10 + K * sgn * (g + PLAKA_T / 2), n, (20, 2 * PLAKA_R, PLAKA_T))
        p = p + kutu_k(J + n * 21, n, (10, 24, CATAL_G + 2 * PLAKA_T))  # dış köprü
        ust = J + n * 21 + K * sg * 40                                  # köprüden somunun üstünden porya koluna
        p = p + cyl(J + n * 21 + K * sg * 12, ust, 9.0) + cyl(ust, J + d * 56, 9.0) + bd.Solid.make_sphere(9.0).moved(bd.Location(tuple(ust)))
        p = p - cyl(J - K * 40, J + K * 40, 5.2)                        # M10 cıvata deliği (eksen K)
    # rot gövdesi geçişi: rotun poryaya göre doğrultusu direksiyon VE yaylanmayla değişir (v11 ilk sürüm yalnız direksiyonu ±30°
    # tarıyordu → +25 mm ve tam dönüşte rot cep kenarına değdi, araclar/kose_tarama_v11.py). Cep, yaylanma ±25 × tam dönüş
    # ızgarasındaki gerçek rot doğrultularıyla (porya çatısında) açılır.
    re_ = H["TRo"].copy()                                               # B1 (12 Ara): rot başı gözü TRo'da (çift kesme)
    for dd in rot_dogrultulari():
        p = p - cyl(re_, re_ + dd * 45, 9.5)
    p = tek(p); return p

def rot_dogrultulari():
    """Porya çatısında rot doğrultusu (gözden kremayere), yaylanma {−25, 0, +25} × kremayer 9 konum (gerçek strok +%3 pay)."""
    sys.path.insert(0, str(ROOT / "araclar"))
    import mafsal_aci as MA
    from scipy.optimize import brentq
    k = MA.Kose("on"); t0 = k.poz(0.0, 0.0)["toe"]
    h_ = getattr(MA, "KREMAYER_YARIM", None)                             # 13 Ara: kısa kol varyantı → gerçek strok (+%3)
    if h_: r1, r2 = -1.03 * h_, 1.03 * h_
    else:
        r1 = brentq(lambda r: k.poz(0.0, r)["toe"] - (t0 - 1.03 * MA.DONUS_IC), -88, 88)
        r2 = brentq(lambda r: k.poz(0.0, r)["toe"] - (t0 + 1.03 * MA.DONUS_IC), -88, 88)
    out = []
    for dy in (-25.0, 0.0, 25.0):
        for r in np.linspace(min(r1, r2), max(r1, r2), 9):
            try: q = k.poz_yay(dy, r)
            except ValueError: continue                                  # kinematik sınır dışı (rot boyu yetmiyor)
            d = q["R"].T @ (q["TRi"] - q["re"]); out.append(d / np.linalg.norm(d))
    return out

def civata(J):
    return (cyl(J - K * (CATAL_G / 2 + PLAKA_T + 6.4), J + K * (CATAL_G / 2 + PLAKA_T + 12), 5.0)
            + cyl(J - K * (CATAL_G / 2 + PLAKA_T + 6.4), J - K * (CATAL_G / 2 + PLAKA_T), 8.0)       # baş
            + cyl(J + K * (CATAL_G / 2 + PLAKA_T), J + K * (CATAL_G / 2 + PLAKA_T + 10), 8.0))       # somun

def ara_burclar(J):
    return (cyl(J + K * 4.5, J + K * CATAL_G / 2, 7.0, 5.1) + cyl(J - K * CATAL_G / 2, J - K * 4.5, 7.0, 5.1))

@memo
def sabit_parcalar():
    """Salıncaklar (yeni uçlu), yuvalar, coilover, şase kulakları — direksiyonla dönmez."""
    out = []
    for q in SC.corner("on", 1, teker=False):
        ad = q.label
        if ad.startswith("rot_"): continue
        if ad.startswith("alt_salincak"):
            q = salincak_ucu(q, H["LBJ"], (H["LF"], H["LR"]), 9.0); ad = "alt_salincak_v11"
        elif ad.startswith("ust_salincak"):
            q = salincak_ucu(q, H["UBJ"], (H["UF"], H["UR"]), 8.0); ad = "ust_salincak_v11"
        out.append(etiket(q, ad, "#d97706" if "alt" in ad else ("#f59e0b" if "ust_sal" in ad else (q.color if q.color else "#94a3b8"))))
    for J, ad in ((H["LBJ"], "alt"), (H["UBJ"], "ust")):
        dis, _ = yatak(J); out.append(etiket(dis, f"GE10E_dis_bilezik_{ad}", "#9ca3af"))
    x, y = H["TRi"][0], H["TRi"][1]
    out.append(etiket(cyl([x, y, -SC.KAZ["gov_yarim"]], [x, y, SC.KAZ["gov_yarim"]], SC.KAZ["gov_R"], SC.KAZ["uzatma_R"] + 0.05), "kremayer_govdesi", "#475569"))   # 15 Ara: Kaz
    return out

@memo
def donen_parcalar():
    """Porya ve teker grubu, cıvatalar, iç bilezikler, ara burçlar — kingpin etrafında döner."""
    out = [etiket(porya_v11(), "porya_v11_on", "#94a3b8")]
    for f, renk in ((GB.rulman, "#6b7280"), (GB.kilit_somunu, "#111827"), (GB.gobek_flansi, "#475569"), (GB.disk_tasiyici, "#64748b"),
                    (GB.disk, "#b91c1c"), (GB.kaliper, "#ef4444"), (GB.kollu_merkez, "#0ea5e9"), (GB.jant, "#cbd5e1"), (GB.lastik, "#1f2937")):
        q = f("on")
        if q is None: continue
        out.append(etiket(q.moved(bd.Location((0, 0, IZ_EK))), q.label, renk))
    for J, ad in ((H["LBJ"], "alt"), (H["UBJ"], "ust")):
        _, ic = yatak(J)
        out += [etiket(ic, f"GE10E_ic_bilezik_{ad}", "#e5e7eb"), etiket(ara_burclar(J), f"ara_burc_{ad}", "#a3a3a3"),
                etiket(civata(J), f"civata_M10_rotil_{ad}", "#52525b")]
    burc, cv = SC.rot_burc_civata(H["TRo"])                             # B1: rot başı çift kesme (poryayla döner)
    out += [etiket(burc, "rot_ara_burc", "#a3a3a3"), etiket(cv, "civata_M10_rot", "#52525b"),
            etiket(SC.rot_basi(H["TRo"], [0, 1, 0])[1], "rot_basi_ic_bilezik", "#e5e7eb")]
    return out

def dondur(s, aci):
    ax = bd.Axis(tuple(map(float, H["LBJ"])), tuple(map(float, K)))
    return s.rotate(ax, aci)

def rot_konumu(aci):
    """Rot: TRo poryayla döner; TRi kremayerde z boyunca kayar, rot boyu sabit. Döner: (TRi', re', kremayer stroku)."""
    from scipy.spatial.transform import Rotation
    Rm = Rotation.from_rotvec(np.radians(aci) * K).as_matrix()
    tro = H["LBJ"] + Rm @ (H["TRo"] - H["LBJ"]); re = tro                              # B1: göz TRo'da
    L = np.linalg.norm(H["TRo"] - H["TRi"])
    dx, dy = re[0] - H["TRi"][0], re[1] - H["TRi"][1]
    tri = np.array([H["TRi"][0], H["TRi"][1], re[2] - np.sqrt(L * L - dx * dx - dy * dy)])
    return tri, re, tri[2] - H["TRi"][2]

# 15 Ara (kaptan: "Mafsalı Kaz'a göre taşı"): iç mafsal Kaz çatalında, pim dikey (y). 16 Ara: rot başı QA1 GMR4T (kaptan onayı)
# [Ürün, Zoro/Motion listeleri; ürünle teyit]: baş Ø19,05, baş genişliği 6,35, bilye Ø12,7 × 9,53, merkez–sap ucu 39,7, diş boyu 25,4
# (diş 14,3–39,7), 27°. Yığın (TRi'den rot boyunca, mm): sap → kontra 1/4-28 (20,9–25,7) → adaptör VCN-v11-410 (25,7–69,7; 1/4-28
# kavrama 14 = 2,2 D) → kontra M10 sol (69,7–75,7) → rot Ø14 (75,7 → SIKAC). Dişli saplar parça içinde modellenmedi.
RB = dict(kure_R=6.35, kure_yarim=4.765, delik_R=3.3, govde_R=9.525, govde_yarim=3.175, sap_R=3.175, sap0=8.0, k14=(20.9, 25.7, 6.4), ad=(25.7, 69.7), km10=(69.7, 75.7, 9.8), rot0=75.7)
def ic_mafsal(tri, d):
    """Kaz çatalı (kremayer uzatma ucunda, strokla kayar) + cıvata/top hat + 1/4" rot başı + kontra somunlar + adaptör. Pim ekseni y."""
    import rot_adaptor as RA
    Y = np.array([0, 1.0, 0]); sg = 1.0 if d[2] > 0 else -1.0; Z = np.array([0, 0, sg]); kz = SC.KAZ
    zb = tri - Z * kz["catal_boy"]                                                     # çatal tabanı = kremayer uzatma ucu
    catal = cyl(zb, tri, kz["catal_R"]) + cyl(tri - Y * kz["catal_R"], tri + Y * kz["catal_R"], kz["catal_R"])   # gövde + pim çevresi yuvarlak uç
    catal = catal & cyl(zb, tri + Z * (kz["catal_R"] + 1), kz["catal_R"])
    catal = catal - bd.Box(40, kz["yarik"], 40).moved(bd.Location(tuple(tri + Z * (20 - (kz["catal_boy"] - 9.0))))).solid()   # yarık (taban 9 mm et)
    YD = 9.0                                                                           # kulak dış düzlükleri ±9 [VARSAYIM; resimde düzlük var, ölçüsü okunmadı]
    catal = catal & bd.Box(60, 2 * YD, 60).moved(bd.Location(tuple(tri))).solid()
    catal = catal - cyl(tri - Y * 15, tri + Y * 15, kz["delik_R"])
    cv = cyl(tri - Y * (YD + 4), tri + Y * (YD + 4), 3.175)                            # 1/4" cıvata + baş + somun
    cv = cv + cyl(tri + Y * YD, tri + Y * (YD + 4), 5.5) + cyl(tri - Y * (YD + 4), tri - Y * YD, 5.5)
    for s_ in (-1, 1):                                                                 # top hat: kulak deliğinde + yarıkta flanş
        cv = cv + cyl(tri + Y * s_ * kz["yarik"] / 2, tri + Y * s_ * YD, kz["delik_R"] - 0.05) + cyl(tri + Y * s_ * (RB["kure_yarim"] + 0.05), tri + Y * s_ * kz["yarik"] / 2, 5.5)
    rb = (bd.Solid.make_sphere(RB["kure_R"]).moved(bd.Location(tuple(tri))) & cyl(tri - Y * RB["kure_yarim"], tri + Y * RB["kure_yarim"], 8)) - cyl(tri - Y * 6, tri + Y * 6, RB["delik_R"])
    gov = cyl(tri - Y * RB["govde_yarim"], tri + Y * RB["govde_yarim"], RB["govde_R"]) - bd.Solid.make_sphere(RB["kure_R"] + 0.05).moved(bd.Location(tuple(tri)))
    gov = gov + cyl(tri + d * RB["sap0"], tri + d * RB["k14"][0], RB["sap_R"])
    k14 = cyl(tri + d * RB["k14"][0], tri + d * RB["k14"][1], RB["k14"][2])
    ad = RA.adaptor().moved(bd.Location(bd.Plane(origin=tuple(tri + d * RB["ad"][0]), z_dir=tuple(d))))
    km10 = cyl(tri + d * RB["km10"][0], tri + d * RB["km10"][1], RB["km10"][2])
    return [etiket(catal, "rot_on_kaz_catali", "#ca8a04"), etiket(cv, "rot_on_catal_civatasi", "#52525b"), etiket(rb, "rot_on_ic_rot_basi_kure", "#e5e7eb"),
            etiket(gov, "rot_on_ic_rot_basi", "#9ca3af"), etiket(k14, "rot_on_kontra_14", "#52525b"), etiket(ad, "rot_on_adaptor", "#6b7280"), etiket(km10, "rot_on_kontra_m10", "#52525b")]

def rot(aci):
    tri, re, _ = rot_konumu(aci); d = (re - tri) / np.linalg.norm(re - tri)
    from scipy.spatial.transform import Rotation
    eksen = Rotation.from_rotvec(np.radians(aci) * K).as_matrix() @ np.array([0, 1.0, 0])   # rot başı cıvatası poryayla döner
    s = cyl(tri + d * RB["rot0"], re - d * 10.5, 7) + SC.rot_basi(re, eksen)[0]              # gövde küresel yuvalı (B1)
    x, y = H["TRi"][0], H["TRi"][1]; sg = 1.0 if d[2] > 0 else -1.0
    mil = cyl([x, y, -H["TRi"][2] + (tri[2] - H["TRi"][2])], [x, y, tri[2] - sg * SC.KAZ["catal_boy"]], SC.KAZ["uzatma_R"])   # Kaz uzatması (strokla kayar)
    return [etiket(s, "rot_on", "#64748b"), etiket(mil, "kremayer_mili", "#334155")] + ic_mafsal(tri, d)

def kose(aci):
    p = list(sabit_parcalar())
    for q in donen_parcalar():
        r = dondur(q, aci) if aci else q; r.label, r.color = q.label, q.color; p.append(r)
    p += rot(aci)
    return bd.Compound(children=p)

def gorsel(aci):
    """Sunum: Z yukarı (görüntüleyici için), lastik ve jant yarı saydam, kremayer gövdesi gizli."""
    out = []
    for q in kose(aci).children:
        if q.label in ("kremayer_govdesi",) or q.label.startswith(("salincak_kulagi", "civata_M10x70", "civata_M12x80", "salincak_burcu", "lastik", "kollu_merkez")): continue
        if q.label == "kremayer_mili":                                  # yalnız köşeye yakın uç
            q2 = kesis(q, cyl([H["TRi"][0], H["TRi"][1], 100], [H["TRi"][0], H["TRi"][1], 420], 30))
            if q2 is None: continue
            q2.label, q2.color = q.label, q.color; q = q2
        r = q.moved(bd.Location((0, 0, 0), (1, 0, 0), 90)); r.label = q.label
        if q.label.startswith("lastik"): r.color = bd.Color(0.12, 0.14, 0.18, 0.18)
        elif q.label.startswith("jant"): r.color = bd.Color(0.8, 0.84, 0.88, 0.25)
        elif q.label.startswith("kollu_merkez"): r.color = bd.Color(0.05, 0.6, 0.9, 0.35)
        else: r.color = q.color
        out.append(r)
    return bd.Compound(children=out)

@model
def gorsel_on_kose_duz(): return gorsel(0.0)
@model
def gorsel_on_kose_sol(): return gorsel(22.6)
@model
def gorsel_on_kose_sag(): return gorsel(-20.5)

@model
def on_kose_v11_duz(): return kose(0.0)
@model
def on_kose_v11_sol(): return kose(22.6)      # sola dönüş: sol teker içte (13 Ara: Kaz + kısa kol)
@model
def on_kose_v11_sag(): return kose(-20.5)     # sağa dönüş: sol teker dışta
@model
def on_rotil_detay():
    """Üst rotil düğümü yakın plan (salıncak ucu, yatak, burçlar, cıvata, porya çatalı)."""
    J = H["UBJ"]; kes = cyl(J - K * 60, J + K * 60, 55)
    parca = [q for q in list(sabit_parcalar()) + list(donen_parcalar()) if q.label.startswith(("ust_salincak", "GE10E", "ara_burc_ust", "civata_M10_rotil_ust", "porya"))]
    out = []
    for q in parca:
        if "alt" in q.label: continue
        x = kesis(q, kes)
        if x is None: continue
        x.label, x.color = q.label, q.color; out.append(x)
    return bd.Compound(children=out)

if __name__ == "__main__":
    for a in (0.0, 22.6, -20.5):
        print("dönüş", a, "kremayer stroku (mm):", round(float(rot_konumu(a)[2]), 1))
    on_kose_v11_duz(); on_kose_v11_sol(); on_kose_v11_sag(); on_rotil_detay()
    gorsel_on_kose_duz(); gorsel_on_kose_sol(); gorsel_on_kose_sag()
