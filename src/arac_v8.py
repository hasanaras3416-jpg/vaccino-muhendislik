"""Vaccino v8 (6 Ara 2026): v7 montajı + yeni arka (oval maske, ışık bandı, aslan pençesi stoplar, ayrı tampon, içeri çekilmiş difüzör). Çıktı: export/vaccino_v8/ · cad run src/arac_v8.py
Vaccino v7 (ekibin referans arka tasarımı: alçak güverte + ducktail + ışık bandı) · Vaccino v6 (v5 + 147 esinli yuvarlak arka, genişlik ≈1220) · eski: Vaccino v5 — bütünleşik araç (v4 + iz 1080 / salıncaklar yeniden çözüldü (out/susp_kinematik_v5.json), kabuk genişliği ≈1245,
yeni arka (boat-tail, ducktail, ışık bandı, difüzör), şase–kabuk boşluğu ≥10 mm).
Eski açıklama: Vaccino v4 — bütünleşik araç: şase v4 (GT kabuk uyumlu kabin kafesi) + iz 1130 (köşeler 75 mm dışa, salıncaklar uzatıldı)
+ çok parçalı GT karbon kabuk (gt_kabuk_cad) + kabuk bağlantı elemanları (menteşe, kilit, Dzus, destek ayakları)
+ PFD koltuk (ekibin seçtiği model) + mevcut mekanik/elektrik alt sistemler.
Çıktı: export/vaccino_v7/Vaccino_v7_GT_tam.step  ·  cad run src/arac_v5.py"""
import sys, json, copy
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model, xbf
sys.path.insert(0, str(Path(__file__).parent))
ROOT = Path(__file__).parent.parent

# ---------------- şase v4: sase_v3 düğümleri v4 ile değiştirilir; doğrusal olmayan zincirler üye üye bölünür
import sase_v3 as S
G4 = json.loads((ROOT / "out/v4_graph.json").read_text())
S.X = np.array(G4["nodes"], float)
yeni = []
for p in S.BORULAR:
    uyeler = p["uyeler"]; a, b = S.X[p["a"]], S.X[p["b"]]
    duz = all(np.linalg.norm(np.cross(S.X[S.MEM[k][1]] - S.X[S.MEM[k][0]], b - a)) / (np.linalg.norm(b - a) * np.linalg.norm(S.X[S.MEM[k][1]] - S.X[S.MEM[k][0]])) < 1e-3 for k in uyeler)
    if duz: yeni.append(p)
    else:
        for k in uyeler: yeni.append(dict(uyeler=[k], a=S.MEM[k][0], b=S.MEM[k][1], grup=p["grup"]))
S.BORULAR = yeni

import sase_konfig, saclar as SAC
SAC.TABAN_HAT = [(-15, 265), (770, 265), (838, 328), (1150, 520), (2150, 520), (2165, 265), (2815, 265)]
SAC.HALKA_HAT = [(-505, 0), (505, 0), (505, 540), (250, 885), (-250, 885), (-505, 540)]

# ---------------- iz 1130: dış hardpointler +60 mm, köşe grupları 60 mm dışa
IZ_EK = 35.0                                   # iz 1010 → 1080: teker merkezi her yanda +35 mm
import suspansiyon_cad as SC
SC.D = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text())   # salıncak/rot/amortisör noktaları v5 çözümünden
import gosterge_paneli as GP4
GP4.DIKME_Z = 505.0   # v4 ön halka dikmesi
GP4.KIRIS_Y = 490.0   # bel düğümü (y540) birleşimlerinin altında
import arac_tam as AT, tahrik_detay as TD, fren as FR, gt_kabuk_cad as GK

def kaydir(s, dz):
    m = s.moved(bd.Location((0, 0, dz))); m.label, m.color = s.label, s.color
    try: m.material = s.material
    except Exception: pass
    return m

def tahrik_v4():
    out = []
    for p in TD.detay_parcalari():
        lb = p.label or ""
        sz = 1 if lb.endswith("_sol") else -1
        if lb.startswith(("P5_kardan_dis", "P7_", "P8_", "P9_", "P13_", "P10_kardan_korugu_dis")):
            q = kaydir(p, sz * IZ_EK)
            if lb.startswith("P8_dis_saplama"):                      # v6: diş ucu taç somunla aynı hizada biter (genişlik)
                q2 = q & bd.Box(6000, 3000, 2 * 611.0).moved(bd.Location((1500, 0, 0)))
                q2.label, q2.color = q.label, q.color; q = q2
            out.append(q)
        elif lb.startswith("P6_kayar_ara_mil"):
            bb = p.bounding_box(); z0, z1 = (bb.min.Z, bb.max.Z) if sz > 0 else (bb.max.Z, bb.min.Z)
            m = TD.cyl([TD.XA, TD.YA, z0], [TD.XA, TD.YA, z1 + sz * IZ_EK], 10); m.label, m.color = p.label, p.color; out.append(m)
        else: out.append(p)
    return out

def fren_hatlari_v4():
    out = []
    for n, ad, renk in FR.hat_yollari():
        P = [np.array(q, float) for q in n]
        for q in P:
            if abs(q[2]) > 395: q[2] += np.sign(q[2]) * IZ_EK
        out.append(FR._hat(P, ad, renk))
    return out

# ---------------- PFD koltuk (ekibin modeli): sırt 47°'ye yatırılır, oturak–sırt birleşimi sürücü kalçasının altına
def pfd_koltuk():
    s = xbf.read(str(ROOT / "input/koltuk_drive/pfd/pfd_seat.xbf"))
    q = s.rotate(bd.Axis.X, -90).rotate(bd.Axis.Z, -16.5)     # model (X sırta, Y yanal, Z yukarı) → araç; sırt 64,5° → 48°
    c, sn = np.cos(np.radians(16.5)), np.sin(np.radians(16.5))
    jx, jy = 480 * c + 46 * sn, -480 * sn + 46 * c             # oturak–sırt birleşimi
    bb = q.bounding_box()
    q = q.moved(bd.Location((1490 - jx, 160 - jy, -(bb.min.Z + bb.max.Z) / 2)))
    q.label = "koltuk_pfd"; q.color = "#1f2023"
    return [q]

# ---------------- kabuk bağlantı elemanları
DIS = None
def isabet(p, d):
    global DIS
    if DIS is None: DIS = GK.govde_kati(GK.KAL)
    hits = DIS.find_intersection_points(bd.Axis(tuple(p), tuple(d)))
    hits = [h[0] if isinstance(h, tuple) else h for h in hits]
    ileri = [h for h in hits if (np.array([h.X, h.Y, h.Z]) - p) @ d > 20]
    if not ileri: return None
    return min(ileri, key=lambda h: (np.array([h.X, h.Y, h.Z]) - p) @ d)

def ayak(ad, p, d, tip="dzus"):
    """Şase borusundan (Ø30) kabuk iç yüzüne destek ayağı (Ø16×2 Al) + uçta bağlantı elemanı.
    dzus: Ø28 ped kabuk iç yüzüne 3 mm yapıştırma payıyla, dış yüzde Dzus başı · mentese/kilit: gövde ayak ucunda, kabuğa 4 mm."""
    p, d = np.array(p, float), np.array(d, float) / np.linalg.norm(d)
    h = isabet(p, d)
    if h is None: return []
    q = np.array([h.X, h.Y, h.Z]); a0 = p + d * 22.0
    out = []
    if tip in ("dzus", "gizli"):                                   # gizli: içten yapıştırma ped + somunlu insert, dışta baş yok
        a1 = q - d * 5.0
        if (a1 - a0) @ d > 10:
            st = TD.cyl(a0, a1 - d * 3, 8, 6); st.label = f"baglanti_ayagi_{ad}"; st.color = "#9aa1aa"; out.append(st)
        ped = TD.cyl(a1 - d * 3, a1, 12); ped.label = f"baglanti_pedi_{ad}"; ped.color = "#9aa1aa"; out.append(ped)
        if tip == "dzus":
            bas = TD.cyl(q + d * (GK.KAL + 0.4), q + d * (GK.KAL + 1.6), 7); bas.label = f"dzus_{ad}"; bas.color = "#c9ced6"; out.append(bas)
    else:
        L = 22.0 if tip == "mentese" else 18.0
        b1 = q - d * 9.0; b0 = b1 - d * L
        if (b0 - a0) @ d > 10:
            st = TD.cyl(a0, b0, 8, 6); st.label = f"baglanti_ayagi_{ad}"; st.color = "#9aa1aa"; out.append(st)
        olc = np.where(np.abs(d) > 0.5, L, 34.0 if tip == "mentese" else 26.0)
        bx = bd.Box(*olc).moved(bd.Location(tuple((b0 + b1) / 2))); bx.label = f"{tip}_{ad}"; bx.color = "#6b7280"; out.append(bx)
    return out

def baglantilar():
    Y, XP, XN = (0, 1, 0), (1, 0, 0), (-1, 0, 0)
    L = []
    for sz, t in ((1, "sol"), (-1, "sag")):
        dz = (0, 0, sz)
        L += [(f"on_tampon_alt_{t}", (0, 0, sz * 250), XN, "gizli"), (f"on_tampon_ust_{t}", (0, 250, sz * 250), (-0.3, 1, 0), "gizli"),
              (f"on_clamshell_mentese_{t}", (525, 246, sz * 250), Y, "mentese"), (f"on_clamshell_orta_{t}", (770, 350, sz * 250), Y, "dzus"),
              (f"on_clamshell_kilit_{t}", (960, 453, sz * 422), Y, "kilit"),
              (f"kabin_ust_on_{t}", (1560, 850, sz * 300), Y, "dzus"), (f"kabin_ust_orta_{t}", (1800, 892, sz * 300), Y, "dzus"),
              (f"kabin_ust_arka_{t}", (2150, 885, sz * 250), Y, "dzus"),
              (f"kapi_mentese_alt_{t}", (1150, 200, sz * 505), dz, "mentese"), (f"kapi_mentese_ust_{t}", (1150, 440, sz * 505), dz, "mentese"),
              (f"kapi_kilit_{t}", (2150, 330, sz * 505), dz, "kilit"),
              (f"marspiyel_on_{t}", (1450, 0, sz * 505), dz, "dzus"), (f"marspiyel_arka_{t}", (1850, 0, sz * 505), dz, "dzus"),
              (f"arka_clamshell_on_{t}", (2385, 300, sz * 250), (0, 1, sz), "dzus"), (f"arka_clamshell_arka_{t}", (2680, 722, sz * 225), (0, 0.6, sz), "dzus"),
              (f"arka_tampon_ust_{t}", (2800, 300, sz * 250), (1, 0, sz * 0.6), "gizli"), (f"arka_tampon_alt_{t}", (2800, 0, sz * 250), XP, "gizli")]
    out = []
    for ad, p, d, tip in L:
        try: out += ayak(ad, p, d, tip)
        except Exception as e: print("bağlantı atlandı", ad, e)
    return out

# ---------------- trim ve üst donanım (kabuk üstünde)
def trim_ve_donanim():
    out = []
    # tavan sensör tacı + LiDAR + kamera
    yt = GK.ara(1760)[9]
    def elips(x, y, a, b):
        return bd.Wire.make_polygon([bd.Vector(x + a * np.cos(t), y, b * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)[:-1]], close=True)
    tac = bd.Solid.make_loft([elips(1760, yt - 14, 170, 105), elips(1765, yt + 12, 130, 80), elips(1770, yt + 30, 70, 58)], ruled=False)
    k = bd.Box(33, 30, 175).moved(bd.Location((1620, yt + 6, 0)))
    tac = tac - GK.govde_kati() - bd.Box(37, 34, 179).moved(bd.Location((1620, yt + 6, 0)))
    tac.label = "sensor_taci"; tac.color = "#0b0c0d"; out.append(tac)
    pl = lambda y: bd.Plane(origin=(1770, y, 0), z_dir=(0, 1, 0))
    for ad, r, y0, h, renk in (("lidar_hesai_jt128_govde", 50, 30, 20, "#2b2e33"), ("otonom_lamba_bandi", 50.5, 50, 16, "#f97316"),
                                ("lidar_hesai_jt128_pencere", 48.5, 66, 30, "#111827"), ("lidar_hesai_jt128_kapak", 50, 96, 12, "#2b2e33")):
        c = bd.Solid.make_cylinder(r, h, pl(yt + y0)); c.label = ad; c.color = renk; out.append(c)
    k.label = "kamera_zed2i"; k.color = "#111827"; out.append(k)
    # ayna kameraları (A direği dibinde): gövde yüzeyi ışınla bulunur, ayak yüzeyden dışarı çıkar, kafa yüzeyin dışında
    G = GK.govde_kati()
    for sz in (1, -1):
        x, y = 1095.0, GK.ara(1095.0)[6] + 4.0
        hs = G.find_intersection_points(bd.Axis((x, y, sz * 2000.0), (0, 0, -sz)))
        zs = max(abs((h[0] if isinstance(h, tuple) else h).Z) for h in hs) if hs else GK.ara(x)[5]
        ayak = bd.Solid.make_loft([bd.Wire.make_polygon([bd.Vector(x + dx, y + dy, sz * (zs - 6)) for dx, dy in ((0, -9), (50, -9), (50, 9), (0, 9))], close=True),
                                   bd.Wire.make_polygon([bd.Vector(x + 12 + dx, y + 14 + dy, sz * (zs + 22)) for dx, dy in ((0, -6), (34, -6), (34, 6), (0, 6))], close=True)], ruled=True)
        kafa = bd.Box(64, 34, 40).moved(bd.Location((x + 32, y + 18, sz * (zs + 38))))
        g = (ayak + kafa) - G
        g.label = f"ayna_kamerasi_{'sol' if sz > 0 else 'sag'}"; g.color = "#0b0c0d"; out.append(g)
    # (jant kapakları çıkarıldı: genişlik ≤1300 mm kuralı — tekerlekler çamurluk içinde kalır)
    return out

def tum_parcalar_v4(surucu="adc_hafif"):
    p = [sase_konfig.kur(True)]
    for ad in ("on", "arka"):
        for side in (1, -1):
            p += AT.susp_kose(ad, side) + [kaydir(q, side * IZ_EK) for q in AT.gobek_kosesi(ad, side)]
    p.append(SC.kremayer()); p += tahrik_v4() + AT.OY.parcalar() + AT.DR.parcalar() + AT.KM.parcalar() + FR.parcalar() + AT.AK.parcalar() + fren_hatlari_v4()
    p += AT.SK.parcalar() + [q for q in AT.ID.cad_parcalar() if not (q.label or '').startswith('ADC_sensorler_catida')] + pfd_koltuk() + AT.GP.parcalar() + SAC.parcalar()
    p = AT.KM.oyuklar(AT.kaynakli_kes(p))
    kanca = next((c for c in p if (c.label or "").startswith("cekme_kancasi")), None)
    for i, c in enumerate(p):                                    # taban sacında çekme kancası çentiği
        if kanca is not None and (c.label or "").startswith("taban_saci"):
            q = c - kanca.bounding_box().to_solid() if hasattr(kanca.bounding_box(), "to_solid") else c - bd.Box(*kanca.bounding_box().size, align=bd.Align.MIN).moved(bd.Location(tuple(kanca.bounding_box().min)))
            q.label, q.color = c.label, c.color; p[i] = q
    p = AT.malzeme_ata(p)
    kab = GK.parcalar_ham()
    tr = trim_ve_donanim()
    ust = [k for k in kab if (k.label or "") in ("kabuk_kabin_ust", "cam_on", "kabuk_on_clamshell")]
    for i, t in enumerate(tr):                                     # ayna kameraları kabuğun dış yüzüne oturur
        if (t.label or "").startswith("ayna_kamerasi"):
            q = t
            for k in ust:
                try: q = q - k
                except Exception: pass
            q.label, q.color = t.label, t.color; tr[i] = q
    p += kab + baglantilar() + tr
    if surucu: p += AT.SM.kabuklar(surucu)
    return p

def mekanik_parcalar_v8(surucu="adc_hafif"):
    """Kabuk (GK.parcalar_ham, B-spline dönüşümü önbelleğe alınamıyor) HARİÇ bütün parçalar: motorun dışa aktarıcısıyla STEP alınabilsin."""
    p = [sase_konfig.kur(True)]
    for ad in ("on", "arka"):
        for side in (1, -1):
            p += AT.susp_kose(ad, side) + [kaydir(q, side * IZ_EK) for q in AT.gobek_kosesi(ad, side)]
    p.append(SC.kremayer()); p += tahrik_v4() + AT.OY.parcalar() + AT.DR.parcalar() + AT.KM.parcalar() + FR.parcalar() + AT.AK.parcalar() + fren_hatlari_v4()
    p += AT.SK.parcalar() + [q for q in AT.ID.cad_parcalar() if not (q.label or '').startswith('ADC_sensorler_catida')] + pfd_koltuk() + AT.GP.parcalar() + SAC.parcalar()
    p = AT.KM.oyuklar(AT.kaynakli_kes(p))
    kanca = next((c for c in p if (c.label or "").startswith("cekme_kancasi")), None)
    for i, c in enumerate(p):
        if kanca is not None and (c.label or "").startswith("taban_saci"):
            q = c - kanca.bounding_box().to_solid() if hasattr(kanca.bounding_box(), "to_solid") else c - bd.Box(*kanca.bounding_box().size, align=bd.Align.MIN).moved(bd.Location(tuple(kanca.bounding_box().min)))
            q.label, q.color = c.label, c.color; p[i] = q
    p = AT.malzeme_ata(p)
    p += baglantilar() + trim_ve_donanim()
    if surucu: p += AT.SM.kabuklar(surucu)
    return p

@model
def vaccino_v8_mekanik():
    return bd.Compound(children=mekanik_parcalar_v8(), label="Vaccino_v8_mekanik_kabuksuz")

@model
def vaccino_v8():
    return bd.Compound(children=tum_parcalar_v4(), label="Vaccino_v8_GT")

@model
def gorsel_vaccino_v8():
    return bd.Compound(children=tum_parcalar_v4(), label="Vaccino_v8_GT").rotate(bd.Axis.X, 90)

if __name__ == "__main__":
    if "--mekanik" in sys.argv:
        m = vaccino_v8_mekanik(); print("vaccino_v8_mekanik", m.id)
    elif "--step" not in sys.argv:
        h = vaccino_v8(); print("vaccino_v8", h.id)
        g = gorsel_vaccino_v8(); print("gorsel_vaccino_v8", g.id)
    if "--step" in sys.argv:
        # Tek dev STEP 16 GB konteynerde belleğe sığmadı: alt sistem başına ayrı STEP (hepsi aynı koordinatta üst üste oturur)
        import gc
        out = Path(__file__).resolve().parent.parent / "export/vaccino_v8"; out.mkdir(parents=True, exist_ok=True)
        P = tum_parcalar_v4()
        kab = set(k.label for k in GK.parcalar_ham())
        gruplar = {"02_kabuk_ve_camlar": [], "03_trim_baglantilar_sensorler": [], "04_surucu": [], "01_sase_suspansiyon_tahrik_ic_donanim": []}
        tr = set(t.label for t in trim_ve_donanim()) | set(b.label for b in baglantilar())
        for q in P:
            ad = q.label or ""
            if ad in kab: gruplar["02_kabuk_ve_camlar"].append(q)
            elif ad in tr: gruplar["03_trim_baglantilar_sensorler"].append(q)
            elif ad.lower().startswith(("surucu", "adc_", "mileage_", "driver")): gruplar["04_surucu"].append(q)
            else: gruplar["01_sase_suspansiyon_tahrik_ic_donanim"].append(q)
        del P; gc.collect()
        for ad, L in gruplar.items():
            if not L: continue
            C = bd.Compound(children=L, label=f"Vaccino_v8_{ad}")
            bd.export_step(C, str(out / f"Vaccino_v8_{ad}.step")); print("STEP_YAZILDI", ad, len(L)); del C; gc.collect()
