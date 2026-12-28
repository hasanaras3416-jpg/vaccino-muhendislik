"""Göbek CNC paketi (v3, 2 Ara 2026): porya, göbek flanşı, kollu merkez, disk taşıyıcı — yerel koordinatta STEP, teknik resim, şartname.
Yerel koordinat: orijin rulman merkezi (DAC35720033), +Z dingil ekseni (dışa, teker tarafı), +Y yukarı, +X araç arkası. Sağ parçalar sol parçaların aynasıdır.
Dayanım: ham parçanın kalınlığına/çapına göre standart EN KÜÇÜK değerler (EN 485-2, EN 10083-3)."""
import sys, json, math
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import gobek as GB

ZB = GB.P["zb"]

def yerel(sh, ad):
    h, wc = GB.kose(ad); m = sh.moved(bd.Location((-wc[0], -wc[1], -ZB))); m.label = sh.label; return m

def porya(ad):
    """13 Ara: ön porya v11 (salıncak uçlarında GE 10 E, poryada kingpin'e dik rotil çatalları, B1 rot çatalı, Kaz kısa kolu 113,9 mm)
    src/on_kose_v11.porya_v11'den; o v5 koordinatında (gobek + 35 z) olduğu için −35 z ile gobek koordinatına alınır."""
    if ad == "on":
        import on_kose_v11 as OK
        p = OK.porya_v11().moved(bd.Location((0, 0, -OK.IZ_EK))); p.label = "porya_on"; return yerel(p, ad)
    return yerel(GB.porya(ad), ad)
def flans(ad): return yerel(GB.gobek_flansi(ad), ad)
def kollu(): return yerel(GB.kollu_merkez("on"), "on")
def tasiyici(ad): return yerel(GB.disk_tasiyici(ad), ad)

@model
def cnc_porya_on(): return porya("on")
@model
def cnc_porya_arka(): return porya("arka")
@model
def cnc_gobek_flansi_on(): return flans("on")
@model
def cnc_gobek_flansi_arka(): return flans("arka")
@model
def cnc_kollu_merkez(): return kollu()
@model
def cnc_disk_tasiyici_on(): return tasiyici("on")
@model
def cnc_disk_tasiyici_arka(): return tasiyici("arka")

LEVHA = [20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 90, 100, 110, 120]
CUBUK = [40, 45, 50, 55, 60, 65, 70, 75, 80, 90, 100, 105, 110, 120]
def en485_7075(t):   # EN AW-7075-T651 levha, EN 485-2 en küçük değerler (Rp0,2 / Rm, MPa)
    for tmax, rp, rm in ((25, 470, 540), (50, 460, 530), (60, 440, 525), (80, 420, 495), (90, 390, 490), (100, 360, 460)):
        if t <= tmax: return rp, rm
    return 300, 410
def en10083_42crmo4(d):   # 42CrMo4 +QT, EN 10083-3
    for dmax, rp, rm in ((16, 900, "1100–1300"), (40, 750, "1000–1200"), (100, 650, "900–1100"), (160, 550, "800–950")):
        if d <= dmax: return rp, rm
    return 500, "750–900"

PARCALAR = [
    # kod, ad, fonksiyon, malzeme türü, adet, kritik toleranslar, notlar
    ("VAC-GBK-PO-F", "Porya ön v11 (sol; sağ ayna)", lambda: porya("on"), "7075", "1 sol + 1 sağ",
     ["Rulman yuvası Ø72 M7, derinlik 37 (iç omuz Ø66)", "DIN 472 72×2,5 segman kanalı: Ø75,5 H12 × 2,65 H13",
      "Rotil çatalları (alt/üst): plakalar kingpin eksenine dik, aralık 28 +0,1/0; M10 delik Ø10,2 H9 kingpin ekseninde (GE 10 E salıncak ucunda)",
      "Rot başı çatalı (B1): aralık 28 +0,1/0, plaka 8; Ø10,2 H9 delik y ekseninde (SIKAC 10 M sınıfı + 2 konik ara burç)",
      "Direksiyon kolu (Kaz kremayeri, 13 Ara): kingpin ekseni–rot deliği 113,9 ±0,1 (y 100'de); çatal kökü iç köşeleri R ≥ 2 (FEA)",
      "Kaliper kulağı (Wilwood PS-1, 14 Ara): 2× Ø8,4, aralık 63,5 ±0,1; delik çizgisi disk ekseninden 58,0 ±0,1 (16 Ara, 7 inç disk; Rev F); bağlama yüzü disk orta düzleminden 21,1 ±0,05 (düzlemsellik 0,05)", "Yuva ekseni ↔ çatal delikleri konumu ±0,05"]),
    ("VAC-GBK-PO-R", "Porya arka (sol; sağ ayna)", lambda: porya("arka"), "7075", "1 sol + 1 sağ",
     ["Ön porya ile aynı yuva/segman/göz toleransları", "Kaliper kulağı ön ile aynı ölçü, kaliper önde (−x); PS-1 1,12\" dişli kulak (M8×1,25), ön ile aynı cıvata", "Toe kolu çatalı (B1): aralık 28 +0,1/0, plaka 8, Ø10,2 H9 delik"]),
    ("VAC-GBK-FL-F", "Göbek flanşı ön (dönen)", lambda: flans("on"), "42CrMo4", "2",
     ["Rulman mili Ø35 k5, Ra 0,4 (taşlama)", "Kilit somunu dişi M30×1,5-6g, boy 16, tırnak oluğu 6 × dip r 12,5 (SKF KM 6 + MB 6)", "Kama kanalı 10 P9 × t1 5,0 +0,2, uçları R5; kama DIN 6885 AB 10×8×22 (Rev E, 28 Ara)",
      "Merkezleme çıkıntısı Ø40 g6 (kollu merkez Ø40 H7)", "4× Ø10 H8 PCD 80 ±0,05 (M10×1,25 tırtıllı teker saplaması pres)", "Flanş 9 mm (Rev B), boyun–flanş R6, rulman omzu R0,8 (zorunlu; FEA)"]),
    ("VAC-GBK-FL-R", "Göbek flanşı arka (dönen, aks geçişli)", lambda: flans("arka"), "42CrMo4", "2",
     ["Rulman mili Ø35 k5, Ra 0,4", "İç kama DIN ISO 14 6×23×28 H7, yalnız iç uçta 25 mm (vargel/kama açma) — aks dış saplaması (VAC-TAH-P8); devamı Ø22,5 H11", "Ø40 g6 merkezleme, 4× Ø10 H8 PCD 80", "Flanş 9 mm, R6 / R0,8 zorunlu (Rev B)"]),
    ("VAC-GBK-KM", "Kollu merkez (spider), 4 köşe aynı", kollu, "7075", "4",
     ["Göbek deliği Ø40 H7", "4× Ø10,5 PCD 80 ±0,05 (saplama geçişi)", "Ayak dış yarıçapı R184 −0,2 (jant iç yüzü R185)", "Her ayakta radyal M6 × 12 (janta vida)"]),
    ("VAC-GBK-DT-F", "Disk taşıyıcı ön", lambda: tasiyici("on"), "42CrMo4", "2",
     ["Delik Ø35 H7", "Kama kanalı 10 JS9 × t2 3,3 +0,2, boydan boya (DIN 6885 AB 10×8×22 kama; 19 Ara Rev D: ön fren torku 175 N·m, yüzey basıncı 197 MPa)", "Disk pilotu Ø50,7 g6 (disk merkez deliği 2\" = Ø50,8)", "Flanş Ø94 × 4,5; 4× Ø8,1 PCD 76,2 ±0,1 (7\" disk, 4 × 5/16\"; 5/16-24 UNF 12.9 cıvata + kilitli somun) [16 Ara, Rev B]"]),
    ("VAC-GBK-DT-R", "Disk taşıyıcı arka", lambda: tasiyici("arka"), "7075", "2",
     ["Delik Ø35 H7", "4× Ø5 H7 × 8 PCD 43 (Rev E) (fren torku pimleri, VAC-TAH-P8 yakası)", "Disk pilotu Ø50,7 g6", "Flanş Ø94 × 4,5; 4× Ø8,1 PCD 76,2 ±0,1 (7\" disk; 5/16-24 UNF cıvata + somun) [16 Ara, Rev B]"]),
]

STOK = {   # parça başına ham parça (işleme payı dahil) ve o yarı mamulün standart en küçük dayanımı
    "VAC-GBK-PO-F": ("Levha/blok EN AW-7075-T651, 110 × 230 × 315 mm (13 Ara: v11 porya 215 × 301 × 103)", "≥ 360 (t 100–120 mm, EN 485-2 sınırında; sertifika ile teyit)", "≥ 460", "5 eksen"),
    "VAC-GBK-PO-R": ("Levha EN AW-7075-T651, 90 × 265 × 300 mm", "≥ 390 (t 80–90 mm)", "≥ 490", "5 eksen"),
    "VAC-GBK-FL-F": ("Çubuk 42CrMo4 +QT, Ø105 × 130 mm", "≥ 550 (Ø100–160); sertifikada ≥ 650 istenir", "800–950", "Torna + freze (kama kanalı), mil taşlama"),
    "VAC-GBK-FL-R": ("Çubuk 42CrMo4 +QT, Ø105 × 116 mm", "≥ 550 (Ø100–160); sertifikada ≥ 650 istenir", "800–950", "Torna + kama açma (6×23×28, 25 mm), mil taşlama"),
    "VAC-GBK-KM":   ("Levha EN AW-7075-T651, 65 × 360 × 370 mm", "≥ 420 (t 60–80 mm)", "≥ 495", "3 eksen (iki bağlama)"),
    "VAC-GBK-DT-F": ("Çubuk 42CrMo4 +QT, Ø100 × 32 mm (19 Ara Rev D: 7075 yerine çelik — kama yüzey basıncı)", "≥ 550; sertifikada ≥ 650 istenir", "800–950", "Torna + kanal erozyon/broş"),
    "VAC-GBK-DT-R": ("Çekme çubuk EN AW-7075-T6511, Ø100 × 32 mm (16 Ara: flanş Ø94)", "≥ 470 (EN 755-2; sertifika ile teyit)", "≥ 540", "Torna + delik"),
}

def sartname():
    rows = []
    for kod, ad, fn, mtur, adet, tol in PARCALAR:
        sh = fn(); bb = sh.bounding_box()
        stok, rp, rm, islem = STOK[kod]
        if mtur == "7075":
            mal = "EN AW-7075 (AlZn5,5MgCu) — EN 573-3"; rho = 2810
            isil = "T651 / T6511 teslim — ek ısıl işlem ve KAYNAK YOK"; yuzey = "Anodize Tip II 10–15 µm (siyah); rulman yuvası, gözler, merkezleme ve kama yüzeyleri MASKELİ"
        else:
            mal = "42CrMo4 +QT (1.7225) — EN 10083-3"; rho = 7850
            isil = "+QT 28–34 HRC, EN 10204 3.1 sertifikalı; KAYNAK YOK"; yuzey = "Çinko-nikel 8 µm; rulman mili, kama ve diş yüzeyleri kaplamasız (koruyucu yağ)"
        rows.append(dict(kod=kod, ad=ad, adet=adet, malzeme=mal, stok=stok, Rp02_min=rp, Rm_min=rm, islem=islem, isil_islem=isil, yuzey=yuzey,
                         genel_tolerans="ISO 2768-mK", kutle_kg=round(sh.volume * rho * 1e-9, 3),
                         olcu_mm=[round(bb.size.X, 1), round(bb.size.Y, 1), round(bb.size.Z, 1)], kritik=tol))
    return rows

if __name__ == "__main__":
    out = Path("teslim/Vaccino_parcalar/03_GOBEK_FREN/CNC"); out.mkdir(parents=True, exist_ok=True)
    for f, kod in ((cnc_porya_on, "VAC-GBK-PO-F_porya_on_sol"), (cnc_porya_arka, "VAC-GBK-PO-R_porya_arka_sol"), (cnc_gobek_flansi_on, "VAC-GBK-FL-F_gobek_flansi_on"),
                   (cnc_gobek_flansi_arka, "VAC-GBK-FL-R_gobek_flansi_arka"), (cnc_kollu_merkez, "VAC-GBK-KM_kollu_merkez"),
                   (cnc_disk_tasiyici_on, "VAC-GBK-DT-F_disk_tasiyici_on"), (cnc_disk_tasiyici_arka, "VAC-GBK-DT-R_disk_tasiyici_arka")):
        h = f(); h.export(str(out / f"{kod}.step")); print(kod, h.id)
    for ad in ("on", "arka"):   # sağ poryalar (ayna)
        m = porya(ad).mirror(bd.Plane.YZ.offset(0)) if False else porya(ad).mirror(bd.Plane.XY); m.label = f"porya_{ad}_sag"
        bd.export_step(m, str(out / f"VAC-GBK-PO-{'F' if ad == 'on' else 'R'}_porya_{ad}_sag.step"))
    s = sartname(); json.dump(s, open("out/gobek_cnc_sartname.json", "w"), ensure_ascii=False, indent=1)
    for r in s: print(r["kod"], r["stok"], r["Rp02_min"], r["kutle_kg"], r["olcu_mm"])
