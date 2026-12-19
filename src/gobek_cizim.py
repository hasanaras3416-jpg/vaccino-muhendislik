"""Göbek CNC parçaları teknik resimleri → cizim/gobek_cnc_parcalari.pdf. Geometri yerel koordinatlı STEP'ten (CAM için STEP esastır);
resimde: genel ölçüler, delik çağrıları, kritik toleranslar, malzeme/ham parça/ısıl işlem/yüzey notları."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cad.eng_drawing import Sheet, eng_drawing
import gobek_cnc as GC, gobek as GB

def tr(s):   # başlık bloğu fontu için Türkçe harfleri sadeleştir
    a, b = "çğıöşüÇĞİÖŞÜ×Ø±≥→—–", "cgiosuCGIOSUxD+>---"
    s = s.replace("±", "+/-").replace("≥", ">=").replace("≤", "<=")      # 13 Ara: ± önce "+" oluyordu (tolerans anlamı bozuluyordu)
    return s.translate(str.maketrans(a, b)).replace("µ", "u")

def sayfa(kod, boyut="A3", olcek=1.0):
    p = [x for x in GC.PARCALAR if x[0] == kod][0]; sh_ = p[2](); st = [r for r in GC.sartname() if r["kod"] == kod][0]
    notlar = [tr(f"MALZEME: {st['malzeme']}"), tr(f"HAM PARCA: {st['stok']}  (Rp0,2 min {st['Rp02_min']} MPa)"),
              tr(f"ISIL ISLEM: {st['isil_islem']}"), tr(f"YUZEY: {st['yuzey']}"), tr(f"ISLEME: {st['islem']}; ADET {st['adet']}; KUTLE {st['kutle_kg']} kg")]
    notlar += [tr("KRITIK: " + k) for k in st["kritik"]]
    notlar += ([tr("REV C (13 Ara 2026): v11 rotil catallari, B1 rot catali, Kaz kremayeri icin kisa direksiyon kolu 113,9 mm")] if kod.startswith("VAC-GBK-PO") else [])
    notlar += ([tr("REV D (14 Ara 2026): Wilwood PS-1 kaliper kulagi (2 delik aralik 63,5; disk merkezinden 49,1; baglama yuzu disk ortasindan 21,1), disk 4,8 mm; dort kosede PS-1 1,12in, M8 disli kulak")] if kod.startswith("VAC-GBK-PO") else [])
    notlar += ([tr("REV " + ("F" if kod == "VAC-GBK-PO-F" else "E") + " (16 Ara 2026): 7in x 3/16in disk (Ø177,8 x 4,76); PS-1 kaliper kulagi disk merkezinden 58,0 (onceki 49,1), kulak plakasi uzatildi; disk boslugu R 92,9")] if kod.startswith("VAC-GBK-PO") else [])
    notlar += ([tr("REV C (16 Ara 2026): 7in disk icin flans Ø94, 4x Ø8,1 PCD 76,2 (5/16-24 civata + kilitli somun), disk pilotu Ø50,7 g6")] if kod.startswith("VAC-GBK-DT") else [])
    notlar += ([tr("REV C (19 Ara 2026): kama kanali duz uclu kama icin (DIN 6885 B 10x8x22); disk tasiyici on Rev D ile birlikte")] if kod == "VAC-GBK-FL-F" else [])
    notlar += ([tr("REV D (19 Ara 2026): malzeme 7075 -> 42CrMo4 +QT; kama DIN 6885 B 10x8x22 duz uclu (A 10x8x20 yerine). On fren torku 175 N.m (0,881 g kilit): A kamada yuzey basinci 333 MPa (7075 icin fazla), B kama + celik 152 MPa")] if kod == "VAC-GBK-DT-F" else [])
    notlar += ([tr("REV G (16 Ara 2026, V12): TRi x 330 -> 290 (7in disk ile rot boslugu); rot cebi yeni rot dogrultusuna gore donduruldu. Kol 113,9, kaliper kulagi 58,0 ve dis olculer degismedi")] if kod == "VAC-GBK-PO-F" else [])
    notlar += ([tr("REV E (15 Ara 2026): Kaz ic mafsali (TRi 330; 86,81; 213,68), rot 341 mm; porya rot cebi yeni rot dogrultularina gore. Disaridaki olculer, kol 113,9 ve kaliper kulagi degismedi")] if kod == "VAC-GBK-PO-F" else [])
    notlar += ["CAM ICIN YEREL KOORDINATLI STEP ESASTIR (ORIJIN RULMAN MERKEZI, +Z DINGIL DISA).", "KESKIN KENARLAR 0,3x45 KIRILACAK."]
    s = Sheet(boyut, scale=olcek, title=tr(p[1]).upper()[:60], part_number=kod, material=tr(st["malzeme"])[:40], revision={"VAC-GBK-PO-F": "G", "VAC-GBK-PO-R": "E", "VAC-GBK-DT-F": "D", "VAC-GBK-FL-F": "C", "VAC-GBK-DT-R": "C"}.get(kod, "B"),
              general_tolerance="ISO 2768-mK", notes=notlar)
    ust, on, sag, iso = s.three_views(sh_, iso=True)
    ust.overall()
    return s, ust, on, sag

@eng_drawing(out="../cizim/gobek_cnc_parcalari.pdf")
def gobek_cizim():
    out = []
    for kod, kw in (("VAC-GBK-PO-F", dict(boyut="A2", olcek=0.4)), ("VAC-GBK-PO-R", dict(boyut="A2", olcek=0.4))):
        s, ust, on, sag = sayfa(kod, **kw)
        ust.hole((0, 0, 22), 72, depth=37, fit="M7", label="RULMAN DAC35720033")
        out.append(s)
    for kod in ("VAC-GBK-FL-F", "VAC-GBK-FL-R"):
        s, ust, on, sag = sayfa(kod, "A2")
        z1 = GB.P["fl_z1"] - GC.ZB
        ust.hole((40 * 0.7071, 40 * 0.7071, z1), 10, thru=True, count=4, fit="H8", label="PCD 80")
        out.append(s)
    s, ust, on, sag = sayfa("VAC-GBK-KM", "A2", 0.5)
    z1 = GB.P["km_z1"] - GC.ZB
    ust.hole((0, 0, z1), 40, thru=True, fit="H7")
    ust.hole((40 * 0.7071, 40 * 0.7071, z1), 10.5, thru=True, count=4, label="PCD 80")
    out.append(s)
    for kod in ("VAC-GBK-DT-F", "VAC-GBK-DT-R"):
        s, ust, on, sag = sayfa(kod, "A2", 1.0)   # 16 Ara: flanş Ø94 → 1:1
        z1 = GB.P["zb"] - GB.P["rul_gen"] / 2 - GC.ZB
        ust.hole((0, 0, z1), 35, thru=True, fit="H7")
        rp = GB.P["disk_pcd"] / 2 * 0.7071
        ust.hole((rp, rp, z1), 8.1, thru=True, count=4, label="PCD 76,2 (5/16-24)")
        out.append(s)
    return out

if __name__ == "__main__":
    gobek_cizim()
