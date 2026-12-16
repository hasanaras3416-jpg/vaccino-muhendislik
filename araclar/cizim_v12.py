"""VACCİNO V12 (16 Ara 2026) — v10'dan sonra değişen ve paftası olmayan parçaların teknik resimleri (cad.eng_drawing, CAD kaynağından).
Parçalar doğrudan kaynak modüllerden üretilir (STEP'e gerek yok); araç koordinatı (X geri, Y yukarı, Z sola) çizimde Z yukarı olacak
şekilde X ekseni etrafında 90° döndürülür: (x, y, z) → (x, −z, y).
  VCN-v12-430 kremayer braketi (sol; sağ ayna)      — V12: kremayer x 330 → 290
  VCN-v12-440 motorlu MC2 beşik braketi              — V12: 50 mm öne
  VCN-v12-450 kemer kulağı, bel (sol; sağ ayna)      — A2 (12 Ara)
  VCN-v12-451 kemer kulağı, bacak arası              — A2 (12 Ara)
  VCN-v12-460 rot başı ara burcu (konik)             — B1 (12 Ara)
Çalıştır: cad run araclar/cizim_v12.py [ad_öneki]  →  rapor/plan/cizim/VCN-v12-4x0_*.pdf"""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
OUT = ROOT / "rapor/plan/cizim"; OUT.mkdir(parents=True, exist_ok=True)
import direksiyon as DR, fren as FR, kemer as KM, suspansiyon_cad as SC

def T(p):
    x, y, z = map(float, p); return (x, -z, y)
def ciz(s):
    return s.rotate(bd.Axis.X, 90)
ORT = dict(author="OİB VACCİNO", general_tolerance="ISO 2768-m")
TARIH = "2026-12-16"

# ---------------------------------------------------------------- 430 kremayer braketi
KR = DR.KR; R = SC.KAZ["gov_R"]; Zb = SC.KAZ["trunyon_z"] - 15.0
@eng_drawing(out=str(OUT / "VCN-v12-430_kremayer_braketi.pdf"))
def kremayer_braketi():
    b = next(p for p in DR.kremayer_ayaklari() if p.label.endswith("sol"))
    s = Sheet("A3", scale=1.0, title="KREMAYER BRAKETİ SOL (KAZ ETG-0215)", part_number="VCN-v12-430", material="S355 / 6061-T6 (BKZ. NOT 2)",
              revision="A", revisions=[("A", TARIH, "İLK YAYIN (V12: KREMAYER EKSENİ x 290)")], **ORT,
              notes=["SOL PARÇA; SAĞ PARÇA AYNA (Z → −Z). 1 SOL + 1 SAĞ.",
                     "MALZEME ŞASEYLE AYNI (6061-T6) TIG; HALKA KREMAYER GÖVDESİNE (Ø38, KAZ) KAUÇUK BURÇLA (2 mm, [VARSAYIM]) OTURUR.",
                     f"KONUM (ARAÇ): HALKA EKSENİ x {KR[0]:.1f}, y {KR[1]:.2f}; HALKA ORTASI z ±{Zb:.2f} (KAZ TRUNYON BLOĞU HİZASI).",
                     "AYAK ALTI ŞASE BURUN TABAN BORUSUNA (D10a) KAYNAKLI; KAYNAK a3 SÜREKLİ, PENETRANT.",
                     "HALKA KAPALI ÇİZİLDİ: KREMAYER UÇ MAFSALLARI SÖKÜLÜP GÖVDEYE UÇTAN GEÇİRİLİR. KAZ GÖVDE ÇAPI ÜRÜNLE ÖLÇÜLÜP TEYİT EDİLECEK [VARSAYIM Ø38].",
                     "V12 (16 Ara): KREMAYER x 330 → 290 (7\" FREN DİSKİ – ROT BOŞLUĞU). ÖNCEKİ BRAKET PAFTASIZDI."])
    top, front, right, iso = s.three_views(ciz(b), iso=True)
    front.overall(); right.overall(); top.overall()
    c = (KR[0], KR[1], Zb)
    front.hole(T(c), 2 * R, thru=True, label="KAZ GÖVDE")
    return s

# ---------------------------------------------------------------- 440 MC2 beşiği
@eng_drawing(out=str(OUT / "VCN-v12-440_mc2_besik_braketi.pdf"))
def mc2_braketi():
    br = next(p for p in FR.motorlu_mc() if p.label == "fren_motorlu_mc_braketi")
    m = FR.MC2
    s = Sheet("A3", scale=1 / 2, title="MOTORLU MC2 BEŞİK BRAKETİ", part_number="VCN-v12-440", material="EN AW-6061-T6 LEVHA 6 / 8",
              revision="A", revisions=[("A", TARIH, "İLK YAYIN (V12: 50 mm ÖNE, MOTOR UCU x 250)")], **ORT,
              notes=["TABAN LEVHA 6 mm + 2 DİK BEŞİK LEVHA 8 mm, TIG; BEŞİK YUVALARI KAYNAK SONRASI İŞLENİR (Ø38 SİLİNDİR / Ø42 MOTOR).",
                     f"KONUM (ARAÇ): EKSEN y {m['y']:.0f}, z {m['z']:.0f}; x {m['x0']:.1f} – {m['x1']:.1f}. TABAN ŞASE BURUN BORULARINA (B001, B019) KAYNAKLI.",
                     "SİLİNDİR WILWOOD 260-14957; MOTOR VE VİDALI MİL TEMSİLİ (ORGANİZATÖR CEVABI BEKLENİYOR): YUVA ÇAPLARI ÜRÜNLE TEYİT.",
                     "V12 (16 Ara): KREMAYER x 290'A GELDİĞİ İÇİN 50 mm ÖNE ALINDI; PARÇA GEOMETRİSİ DEĞİŞMEDİ."])
    top, front, right, iso = s.three_views(ciz(br), iso=True)
    top.overall(); front.overall(); right.overall()
    return s

# ---------------------------------------------------------------- 450/451 kemer kulakları
def _kulak(ad, no, baslik, ek, delik_c):
    @eng_drawing(out=str(OUT / f"VCN-v12-{no}_{ad}.pdf"))
    def f():
        k = next(p for p in KM.kulaklar() if p.label == ad)
        s = Sheet("A3", scale=1.0, title=baslik, part_number=f"VCN-v12-{no}", material="EN AW-6061-T6 LEVHA 6 + 3",
                  revision="A", revisions=[("A", TARIH, "İLK YAYIN (A2 KARARI, 12 ARA)")], **ORT,
                  notes=["KULAK 6 mm 6061-T6, ÜST UÇ R20; DELİK Ø11 (7/16\"-20 UNF KEMER CIVATASI), DELİK KAYNAKTAN SONRA RAYBALANIR.",
                         "TAKVİYE: 3 mm 6061-T6 YARIM KABUK, Ø30 BORUYU 60 mm BOYUNCA SARAR; KULAK + TAKVİYE + BORU TIG a3 SÜREKLİ.",
                         "KULAK DÜZLEMİ KAYIŞ ÇEKME DOĞRULTUSUNU İÇERİR (DÜZLEM DIŞI EĞİLME YOK). HESAP: out/kemer_kulagi_v11.json.",
                         "KOLTUK KESİNLEŞMEDİ: KONUM KOLTUK SEÇİLİNCE TEYİT EDİLECEK (AÇIK MADDE)."] + ek)
        top, front, right, iso = s.three_views(ciz(k), iso=True)
        top.overall(); front.overall(); right.overall()
        return s
    f.__name__ = ad
    return f
kulak_bel = _kulak("kemer_kulagi_bel_sol", "450", "KEMER KULAĞI BEL SOL", ["SOL PARÇA; SAĞ AYNA. 1 SOL + 1 SAĞ. B138 ÇAPRAZI ÜSTÜ, z ±215."], None)
kulak_bacak = _kulak("kemer_kulagi_bacak", "451", "KEMER KULAĞI BACAK ARASI", ["1 ADET. B139 (x 1450) ÖN YÜZÜ, ARAÇ ORTASI."], None)

# ---------------------------------------------------------------- 460 rot ara burcu
@eng_drawing(out=str(OUT / "VCN-v12-460_rot_ara_burcu.pdf"))
def rot_ara_burcu():
    g2, b2 = 14.0, 7.0
    k = bd.Solid.make_cone(8.5, 6.0, g2 - b2) - bd.Solid.make_cylinder(5.1, g2 - b2)
    s = Sheet("A4", scale=5.0, title="ROT BAŞI ARA BURCU (KONİK)", part_number="VCN-v12-460", material="C45 / 11SMnPb30",
              revision="A", revisions=[("A", TARIH, "İLK YAYIN (B1, 12 ARA)")], **ORT,
              notes=["TORNA. 4 ADET (HER ROT GÖZÜNE 2; ÖN) + 4 ADET (ARKA TOE GÖZÜ). ÇİNKO KAPLAMA.",
                     "KÜÇÜK UÇ ROT BAŞI İÇ BİLEZİĞİNE, BÜYÜK UÇ PORYA ÇATAL PLAKASINA OTURUR; ROT BAŞINA ≥13° SERBEST AÇI.",
                     "[VARSAYIM] SIKAC 10 M İÇ BİLEZİK GENİŞLİĞİ 14 VE ÇATAL ARALIĞI 28: ÜRÜN GELİNCE BOY TEYİT."])
    top, front, right = s.three_views(k)
    front.overall()
    front.dim((-8.5, 0, 0), (8.5, 0, 0), orientation="h", offset=-12, text="⌀<>")
    front.dim((-6.0, 0, g2 - b2), (6.0, 0, g2 - b2), orientation="h", text="⌀<>")
    top.hole((0, 0, g2 - b2), 10.2, thru=True, fit="H9")
    return s

if __name__ == "__main__":
    for fn in (kremayer_braketi, mc2_braketi, kulak_bel, kulak_bacak, rot_ara_burcu):
        if len(sys.argv) > 1 and not fn.__name__.startswith(sys.argv[1]): continue
        try: print(fn(), flush=True)
        except Exception as e: print("HATA", fn.__name__, repr(e)[:500], flush=True)
