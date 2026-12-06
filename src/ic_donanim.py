"""Vaccino iç donanım + kütle/eylemsizlik tablosu (2 Ara 2026).
Her kalem: ad, kütle, temel şekil (kutu/silindir), konum; kütle ve AM'ler [Ölçüm] ya da [VARSAYIM] etiketli.
Çıktılar: model `ic_donanim` (CAD temsilleri) + out/kutle_tablosu.json (kalem kalem, toplam, yaylanan/yaysız, aks yükleri, eylemsizlik).
Koordinat: şase (X geriye, Y yukarı, Z sola), mm / kg."""
import json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).parent.parent
HP = json.loads((ROOT / "out" / "susp_kinematik.json").read_text())

# ---------------- sürücü duruşu: ekibin 174 cm Blender modelinden (input/surucu, src/surucu_glb_hazirla.py yerleşimi) ölçülen eklemler
# Sırt ≈42° yatık, bacaklar uzanık, topuklar oturak yüksekliğinde. Kask arkası X=2050, oturak alt noktası Y=40.
HIP = np.array([1508.0, 130.0]); OMUZ = np.array([1858.0, 510.0]); KASK = np.array([1888.0, 702.0])
DIZ = np.array([1168.0, 240.0]); BILEK = np.array([728.0, 110.0])
TH = np.arctan2(OMUZ[0] - HIP[0], OMUZ[1] - HIP[1])
SIMIT = np.array([1268.0, 530.0]); SIMIT_R = 160.0           # Mileage modelinde eller: X 1205–1372, Y 620–752 (glb) → simit Ø320
PINYON = np.array([HP["on"]["hardpoint"]["TRi"][0], HP["on"]["hardpoint"]["TRi"][1]])
KOLON_ALT = np.array([420.0, 124.0])                   # tek kardan mafsal

def koltuk_profili():
    """Mileage gövde mesh'inin orta düzlem alt/arka zarfı (oturak + sırt), X artan sırada."""
    try:
        d = np.load(ROOT / "input/surucu/surucu_mileage.npz")
    except FileNotFoundError:
        return None
    v = np.vstack([d[f"{k}__v"] for k in ("base", "base.001", "SuitPanels")]); mid = v[np.abs(v[:, 2]) < 150]
    pts = []
    for x in range(1350, 1590, 20):
        b = mid[(mid[:, 0] >= x) & (mid[:, 0] < x + 20)]
        if len(b): pts.append((x + 10, b[:, 1].min()))
    for y in range(120, 520, 25):
        b = mid[(mid[:, 1] >= y) & (mid[:, 1] < y + 25)]
        if len(b): pts.append((b[:, 0].max(), y + 12.5))
    pts = np.array(sorted(pts, key=lambda p: p[0] + 0.001 * p[1]))
    return pts
KOLTUK_PROFIL = koltuk_profili()

def p3(xy, z=0.0): return [float(xy[0]), float(xy[1]), float(z)]

# şekil: ("kutu", merkez, (dx,dy,dz)) | ("sil", a, b, r)
K = []
def ekle(ad, kg, sekil, grup="yaylanan", etiket="VARSAYIM", renk="#64748b"):
    K.append(dict(ad=ad, kg=kg, sekil=sekil, grup=grup, etiket=etiket, renk=renk))

# sürücü 70 kg (Madde 20: sürücü + balast ≥70) — segment oranları Dempster
s = "#f2c4a0"
ekle("surucu_kask_bas", 6.5, ("sil", p3(KASK - [60, 60]), p3(KASK + [60, 60]), 130), renk="#e5e7eb")
ekle("surucu_govde", 33.0, ("sil", p3(HIP + 80 * np.array([np.sin(TH), np.cos(TH)])), p3(OMUZ), 150), renk="#1d4ed8")
for z in (100, -100):
    ekle(f"surucu_uyluk_{'sol' if z > 0 else 'sag'}", 7.0, ("sil", p3(HIP, z), p3(DIZ, z), 70), renk="#1e3a8a")
    ekle(f"surucu_bacak_{'sol' if z > 0 else 'sag'}", 4.5, ("sil", p3(DIZ, z), p3(BILEK, z), 50), renk="#1e3a8a")
    ekle(f"surucu_kol_{'sol' if z > 0 else 'sag'}", 3.75, ("sil", p3(OMUZ, z * 2), p3(SIMIT, z * 1.6), 45), renk="#1d4ed8")
ekle("koltuk_kabuk", 5.6, ("kutu", [1700, 260, 0], [600, 500, 480]), etiket="Ölçüm (CAD hacmi, Rev B: kabuk 4,1 + köpük 0,45 + ray/plaka/dikme 1,0 kg)", renk="#111827")   # kütle/AM temsili; CAD şekli koltuk_cad()
# direksiyon
U_KOL = (SIMIT - KOLON_ALT) / np.linalg.norm(SIMIT - KOLON_ALT)
ekle("direksiyon_simidi", 0.8, ("sil", p3(SIMIT - 12 * U_KOL), p3(SIMIT + 12 * U_KOL), SIMIT_R), renk="#111827")
ekle("direksiyon_kolonu", 1.0, ("sil", p3(KOLON_ALT + 22 * U_KOL), p3(SIMIT - 13 * U_KOL), 10), renk="#475569")   # simit göbeğine kama ile, göbek altında biter
ekle("kremayer_kutusu", 2.0, ("sil", [PINYON[0], PINYON[1], -230], [PINYON[0], PINYON[1], 230], 22), etiket="VARSAYIM (katalog)", renk="#475569")
# fren / pedal
ekle("fren_pedal_kutusu_ana_silindir", 1.8, ("kutu", [572, 120, -100], [80, 210, 90]), renk="#b91c1c")   # sağ ayak tabanının önü (ayak ucu X=632)
ekle("fren_hatlari_hidrolik", 0.8, ("kutu", [1320, 30, -420], [1640, 10, 10]), renk="#b91c1c")
# enerji
ekle("aku_48V_celik_tepsi", 9.75, ("kutu", [2687.5, 60, 0], [215, 90, 316]), etiket="Ölçüm (yer) / VARSAYIM (kütle)", renk="#ca8a04")
ekle("BMS_kontaktor_sigorta_acil_durdurma", 1.2, ("kutu", [2560, 330, 130], [120, 60, 100]), renk="#ca8a04")
ekle("joulemetre", 0.3, ("kutu", [2560, 330, -130], [90, 40, 70]), renk="#ca8a04")
ekle("semg4_motor_surucu_modulu", 0.37, ("kutu", [2190, 185, -70], [40, 150, 110]), etiket="Beyan (MECHANICAL.md)", renk="#15803d")
ekle("kablolar", 2.5, ("kutu", [1620, 30, 420], [1040, 20, 20]), renk="#f59e0b")
ekle("gosterge_paneli_kutle", 0.85, ("kutu", [1135, 570, 0], [60, 140, 400]), etiket="TAHMİN: Nextion 7\" 0,25 + muhafaza 0,25 + kiriş/kelepçe 0,25 + buton 0,10 kg", renk="#1f2937")
ekle("ADC_bilgisayar", 1.5, ("kutu", [2260, 240, 120], [160, 50, 120]), renk="#7c3aed")
ekle("ADC_sensorler_catida", 1.5, ("kutu", [1300, 990, 0], [120, 60, 200]), renk="#7c3aed")
# saclar, kapılar, gövde
ekle("taban_saci_1mm_Al", 6.22, ("kutu", [1400, -16, 0], [2830, 1, 900]), etiket="Ölçüm (CAD, saclar.py Rev B: tam taban)", renk="#cbd5e1")
ekle("bolme_saci_alt", 1.45, ("kutu", [2150, 275, 0], [1, 550, 1170]), etiket="Ölçüm (CAD, saclar.py Rev B hücre panelleri)", renk="#9ca3af")
ekle("bolme_saci_ust", 0.87, ("kutu", [2150, 740, 0], [1, 380, 600]), etiket="Ölçüm (CAD, saclar.py Rev B hücre panelleri)", renk="#9ca3af")
ekle("kapi_sol", 3.8, ("kutu", [1650, 480, 600], [1000, 900, 20]), renk="#e5e7eb")
ekle("kapi_sag", 3.8, ("kutu", [1650, 480, -600], [1000, 900, 20]), renk="#e5e7eb")
ekle("isik_korna_silecek_ayna", 2.0, ("kutu", [60, 300, 0], [50, 30, 400]), renk="#fde047")
ekle("govde_kabugu", 20.0, ("kabuk", [1450, 420, 0], [2950, 1000, 1260]), renk="#e2e8f0")

# ---------------- şase (graf) ve tahrik
G = json.loads((ROOT / "out" / "v31_graph.json").read_text()); N = np.array(G["nodes"])
try:      # balık ağzı kesimli CAD borularından (malzeme_listesi.py); yoksa FEM konfig karşılaştırmasından
    SASE_KG = [r for r in json.loads((ROOT / "out" / "malzeme_listesi.json").read_text())["satir"] if r["kod"] == "SASE_BORULARI"][0]["kg_toplam"]
except Exception:
    SASE_KG = json.loads((ROOT / "out" / "konfig_karsilastirma.json").read_text())["B paketi"]["kutle_kg"]
ekle("kemer_5_nokta", 1.4, ("kutu", [1650, 250, 0], [300, 300, 300]), etiket="Katalog (FIA 8853)", renk="#1e3a8a")
ekle("on_yapi_kanca_darbe_emici", 0.4, ("kutu", [-80, 130, 0], [170, 230, 400]), etiket="Ölçüm (CAD, Rev B on_yapi.py)", renk="#cbd5e1")
ekle("motor_diferansiyel", 7.5, ("kutu", [2440, 115, -40], [180, 115, 180]), etiket="Ölçüm (tartı)", renk="#111827")
TK = json.loads((ROOT / "out/tahrik_kutle.json").read_text()) if (ROOT / "out/tahrik_kutle.json").exists() else dict(yuva_muhafaza_kablo_kg=0.7, mil_zinciri_iki_taraf_kg=1.8)
ekle("motor_yuvasi_kelepce_muhafaza_kablo", TK["yuva_muhafaza_kablo_kg"], ("kutu", [2475, 170, 0], [190, 120, 140]), etiket="Ölçüm (CAD, tahrik_kutle.py)", renk="#a3a3a3")

# ---------------- süspansiyon ve köşeler (yaysız / yarı)
for ad in ("on", "arka"):
    h = {k: np.array(v) for k, v in HP[ad]["hardpoint"].items()}
    for sg in (1, -1):
        t = f"{ad}_{'sol' if sg > 0 else 'sag'}"; m = np.array([1, 1, sg])
        ekle(f"kose_{t} (porya+rulman+flans+disk+kaliper+jant+lastik)", 7.2 if ad == "on" else 7.35, ("sil", list(h["WC"] * m - [0, 0, sg * 48]), list(h["WC"] * m + [0, 0, sg * 48]), 279), grup="yaysiz", etiket="Ölçüm (CAD+katalog)", renk="#1f2937")
        ekle(f"salincaklar_{t}", 1.74 if ad == "on" else 1.84, ("sil", list((h["LF"] + h["LR"]) / 2 * m), list(h["LBJ"] * m), 15), grup="yari", etiket="Ölçüm (CAD)", renk="#ea580c")
        ekle(f"coilover_{t}", 0.95, ("sil", list(h["SH_U"] * m), list(h["SH_L"] * m), 25), grup="yari", etiket="Katalog", renk="#dc2626")
        ekle(f"susp_kulak_civata_{t}", 0.65, ("kutu", list((h["LF"] + h["UR"]) / 2 * m), [150, 240, 40]), etiket="Ölçüm (CAD, Rev B kulak + cıvata + braket)", renk="#94a3b8")
        ekle(f"{'rot' if ad == 'on' else 'toe_kolu'}_{t}", 0.25, ("sil", list(h["TRi"] * m), list(h["TRo"] * m), 6), grup="yari", renk="#64748b")
        if ad == "arka":
            ekle(f"aks_mili_{t}", TK["mil_zinciri_iki_taraf_kg"] / 2, ("sil", [2475, 115, sg * 80], [2475, 115, sg * 576], 14), grup="yari", etiket="Ölçüm (CAD) + katalog mafsal tahmini", renk="#78716c")

# ---------------- eylemsizlik
def I_kutu(m, d):
    a, b, c = d; return m / 12 * np.diag([b**2 + c**2, a**2 + c**2, a**2 + b**2])
def I_kabuk(m, d):   # ince cidarlı kutu, alan ağırlıklı
    a, b, c = d; A = [b * c, a * c, a * b]; mf = [m * Ai / sum(A) / 2 for Ai in A]   # her yüz çifti
    I = np.zeros((3, 3))
    for i, (Ai, mi) in enumerate(zip(A, mf)):
        dd = list(d); off = np.zeros(3); off[i] = dd[i] / 2; dd[i] = 0.0
        for sgn in (1, -1):
            I += I_kutu(mi, dd) + mi * ((off @ off) * np.eye(3) - np.outer(off, off))
    return I
def I_sil(m, a, b, r):
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); u = (b - a) / max(L, 1e-9)
    return (m * (3 * r**2 + L**2) / 12) * (np.eye(3) - np.outer(u, u)) + (m * r**2 / 2) * np.outer(u, u)

def kalem_ozellik(k):
    s = k["sekil"]
    if s[0] in ("kutu", "kabuk"):
        c = np.array(s[1], float); I = (I_kutu if s[0] == "kutu" else I_kabuk)(k["kg"], s[2])
    else:
        c = (np.array(s[1], float) + np.array(s[2], float)) / 2; I = I_sil(k["kg"], s[1], s[2], s[3])
    return c, I

# şase: çubuklar ince çubuk (kütle 25,1 kg'a ölçekli)
L = np.array([np.linalg.norm(N[b] - N[a]) for a, b in G["members"]]); mi = L / L.sum() * SASE_KG
sase_c = sum(mi[i] * (N[a] + N[b]) / 2 for i, (a, b) in enumerate(G["members"])) / SASE_KG
sase_I = sum(I_sil(mi[i], N[a], N[b], 14) for i, (a, b) in enumerate(G["members"]))

def toplam(kalemler, ekstra=()):
    m = sum(k[0] for k in kalemler) + sum(e[0] for e in ekstra)
    allk = list(kalemler) + list(ekstra)
    c = sum(k[0] * k[1] for k in allk) / m
    I = np.zeros((3, 3))
    for mk, ck, Ik in allk:
        d = ck - c; I += Ik + mk * ((d @ d) * np.eye(3) - np.outer(d, d))
    return m, c, I

rows = [("sase_v3.2_B_paketi", SASE_KG, sase_c, sase_I, "yaylanan", "Ölçüm (CAD, balık ağzı kesimli boru)")]
for k in K:
    if k["kg"] == 0: continue
    c, I = kalem_ozellik(k); rows.append((k["ad"], k["kg"], c, I, k["grup"], k["etiket"]))

def sec(f): return [(r[1], r[2], r[3]) for r in rows if f(r)]
# yaylanan: yaylanan + yarı kalemlerin yarısı; yaysız: yaysız + yarı kalemlerin yarısı
yay = sec(lambda r: r[4] == "yaylanan") + [(m / 2, c, I / 2) for m, c, I in sec(lambda r: r[4] == "yari")]
yz = sec(lambda r: r[4] == "yaysiz") + [(m / 2, c, I / 2) for m, c, I in sec(lambda r: r[4] == "yari")]
mT, cT, IT = toplam(sec(lambda r: True))
mS, cS, IS = toplam(yay)
mU = sum(r[0] for r in yz)
XF, XR = 475.0, 2475.0
Wr = mT * (cT[0] - XF) / (XR - XF); Wf = mT - Wr
surucusuz = mT - 70.0
out = dict(
    not_="Koordinat şase: X geri (0=burun), Y yukarı (0=taban borusu ekseni, zemin −159), Z sola. mm, kg, kg·mm². Eylemsizlik AM etrafında, şase eksenlerinde.",
    toplam=dict(kg=round(mT, 1), surucusuz_kg=round(surucusuz, 1), AM_mm=[round(v, 1) for v in cT], AM_zeminden_mm=round(cT[1] + 159, 1),
                I_kgmm2=np.round(IT, 0).tolist(), on_aks_kg=round(Wf, 1), arka_aks_kg=round(Wr, 1), on_yuzde=round(100 * Wf / mT, 1)),
    yaylanan=dict(kg=round(mS, 1), AM_mm=[round(v, 1) for v in cS], I_kgmm2=np.round(IS, 0).tolist()),
    yaysiz_toplam_kg=round(mU, 2),
    kalemler=[dict(ad=r[0], kg=round(r[1], 3), AM_mm=[round(v, 1) for v in r[2]], grup=r[4], kaynak=r[5]) for r in rows])
(ROOT / "out" / "kutle_tablosu.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__" and "--tablo" in sys.argv:
    print(json.dumps({k: v for k, v in out.items() if k != "kalemler"}, ensure_ascii=False, indent=1))
    for r in sorted(rows, key=lambda r: -r[1])[:40]: print(f"{r[1]:7.2f}  {r[0]:60s} {np.round(r[2]).tolist()}  {r[5]}")

# ---------------- CAD temsilleri (build123d yalnız cad ortamında)
CAD_DISI = ("gosterge_paneli_kutle", "kose_", "salincak", "susp_kulak", "on_yapi", "kemer_5", "aku_48V", "fren_pedal_kutusu", "fren_hatlari", "coilover_", "rot_", "toe_kolu", "aks_mili", "motor_", "kapi_", "semg4", "govde_kabugu", "kremayer", "surucu_", "koltuk_kabuk", "taban_saci", "bolme_saci")

def koltuk_cad():
    """Kontur koltuk: sürücü alt/sırt zarfından 0–17 mm köpük + 3 mm kompozit kabuk, genişlik 440; arka destek ayakları x=1850 rayına."""
    import build123d as bd
    P = KOLTUK_PROFIL
    t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; n = np.c_[t[:, 1], -t[:, 0]]     # dışa (aşağı/geri) normal
    ic, dis = P, P + 20.0 * n
    poly = [tuple(p) for p in ic] + [tuple(p) for p in dis[::-1]]
    w = bd.Wire.make_polygon([bd.Vector(x, y, -220) for x, y in poly], close=True)
    s = bd.extrude(bd.Face(w), 440, dir=(0, 0, 1)).solid()
    y_sirt = float(np.interp(1850, dis[:, 0], dis[:, 1]))
    for z in (-150, 150):
        s = s + bd.Box(30, y_sirt - 15, 20).moved(bd.Location((1850, 15 + (y_sirt - 15) / 2, z))).solid()
    s.label = "koltuk_kontur"; s.color = "#111827"; return s
def cad_parcalar():
    import build123d as bd
    out = []
    for k in K:
        if k["ad"].startswith(CAD_DISI): continue
        s = k["sekil"]
        if s[0] == "kutu":
            sh = bd.Box(*s[2]).moved(bd.Location(tuple(s[1]))).solid()
        else:
            a, b = np.array(s[1], float), np.array(s[2], float); d = b - a; Ld = np.linalg.norm(d)
            sh = bd.Solid.make_cylinder(s[3], Ld, bd.Plane(origin=tuple(a), z_dir=tuple(d / Ld)))
            if k["ad"].startswith("surucu"):
                sh = sh + bd.Solid.make_sphere(s[3]).moved(bd.Location(tuple(a))) + bd.Solid.make_sphere(s[3]).moved(bd.Location(tuple(b)))
            if k["ad"] == "direksiyon_kolonu":                         # Ø20×2 boru
                sh = sh - bd.Solid.make_cylinder(s[3] - 2, Ld, bd.Plane(origin=tuple(a), z_dir=tuple(d / Ld)))
            if k["ad"] == "direksiyon_simidi":
                sh = sh - bd.Solid.make_cylinder(s[3] - 18, Ld, bd.Plane(origin=tuple(a), z_dir=tuple(d / Ld)))
                kol = bd.Plane(origin=tuple((a + b) / 2), x_dir=(0, 0, 1), z_dir=tuple(d / Ld))   # göbek kolu yatay (3–9): ekran simidin üst açıklığından görünür
                sh = sh + (kol * bd.Box(2 * s[3] - 20, 25, Ld)).solid()
        sh.label = k["ad"]; sh.color = k["renk"]; out.append(sh)
    return out

try:
    from cad import model
    @model
    def ic_donanim():
        import build123d as bd
        return bd.Compound(children=cad_parcalar(), label="ic_donanim")
except ImportError:
    pass
