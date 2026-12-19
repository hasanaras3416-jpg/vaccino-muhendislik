"""VACCİNO V12 arka tahrik paftaları (19 Ara 2026, cad.eng_drawing, CAD kaynağından).
  VCN-v12-500 arka tahrik montajı (sol taraf; sağ ayna): motor+diferansiyel, asma plakası, P4 iç saplama, P5 iç kardan, P6 kayar ara mil,
              P7 kayar kovan, P5 dış kardan, P8 dış saplama, göbek flanşı, porya, disk, jant ve lastik. Balonlu, parça listeli.
  VCN-v12-505 kardan mafsal (DIN 808 tekli iğne yataklı, delik 20) — satın alma parçası, montaj ve işleme notlarıyla.
Araç çerçevesi: iz 1080 (dış parçalar src/tahrik_detay + gobek'e göre +35 mm, arac_v8.IZ_EK). Çizimde (x, y, z) → (x, −z, y).
Kinematik: araclar/aks_mili_v12.py → out/aks_mili_v12.json.
Çalıştır: cad run araclar/cizim_tahrik_v12.py → rapor/plan/cizim/VCN-v12-50x_*.pdf"""
import sys, json
from pathlib import Path
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
OUT = ROOT / "rapor/plan/cizim"; OUT.mkdir(parents=True, exist_ok=True)
import tahrik as TH, tahrik_detay as TD, gobek as GB

IZ_EK = 35.0
KIN = json.loads((ROOT / "out/aks_mili_v12.json").read_text())
ORT = dict(author="OİB VACCİNO", general_tolerance="ISO 2768-m")
TARIH = "2026-12-19"

def ciz(s): return s.rotate(bd.Axis.X, 90)
def T(p): x, y, z = map(float, p); return (x, -z, y)
def kaydir(s, dz):
    m = s.moved(bd.Location((0, 0, dz))); m.label = s.label; return m

def montaj_parcalari():
    """Sol taraf: arac_v8.tahrik_v4 kuralıyla (dış kardan ve sonrası +35, ara mil uzar) + göbek köşesi +35."""
    out = {}
    out["motor_diferansiyel"] = TH.birim()
    out["asma_plakasi_sol"] = TD.plaka("sol")
    for p in TD.mil_zinciri("sol"):
        lb = p.label or ""
        if lb.startswith(("P5_kardan_dis", "P7_", "P8_", "P9_", "P13_", "P10_kardan_korugu_dis")):
            out[lb] = kaydir(p, IZ_EK)
        elif lb.startswith("P6_kayar_ara_mil"):
            bb = p.bounding_box()
            m = TD.cyl([TD.XA, TD.YA, bb.min.Z], [TD.XA, TD.YA, bb.max.Z + IZ_EK], 10); m.label = lb; out[lb] = m
        elif lb.startswith(("P10_", "P11_")):
            continue                                            # körük ve muhafaza: görünüşü kapatır, listede
        else:
            out[lb] = p
    for ad, f in (("porya_arka", GB.porya), ("gobek_flansi_arka", GB.gobek_flansi), ("disk_tasiyici_arka", GB.disk_tasiyici),
                  ("disk_arka", GB.disk), ("kaliper_arka", GB.kaliper), ("kollu_merkez_arka", GB.kollu_merkez), ("jant_arka", GB.jant),
                  ("lastik_arka", GB.lastik)):
        out[ad] = kaydir(f("arka"), IZ_EK)
    return out

Z_IC, Z_DIS = KIN["ic_mafsal_z"], KIN["dis_mafsal_z"]
XA, YA = TD.XA, TD.YA
LISTE = [  # balon, ad, adet (araç), malzeme / tedarik, model noktası (araç), açıklama
    (1, "Motor + diferansiyel ünitesi 48 V 1000 W", "1", "Satın alma (Beyan)", (XA, YA + 40, 0.0)),
    (2, "P1 asma plakası sol / sağ (VAC-TAH-P1-L/R)", "1+1", "EN AW-6061-T6 6 mm", (XA - 60, YA + 60, TD.A2 + 3)),
    (3, "P4 iç saplama (VAC-TAH-P4)", "2", "Orijinal aks milinden", (XA, YA - 10, (TD.A2 + Z_IC) / 2 - 15)),
    (4, "P5 kardan mafsal, DIN 808 iğneli, delik 20 (VCN-v12-505)", "4", "Satın alma: norelem 23406-20082", (XA, YA - 21, Z_IC)),
    (5, "P6 kayar kamalı ara mil (VAC-TAH-P6)", "2", "42CrMo4 +QT", (XA, YA - 10, (Z_IC + Z_DIS) / 2 - 40)),
    (6, "P7 kayar kovan (VAC-TAH-P7)", "2", "42CrMo4 +QT", (XA, YA - 16, Z_DIS - 41 - 40)),
    (7, "P5 dış kardan (4 ile aynı ürün)", "—", "—", (XA, YA - 21, Z_DIS)),
    (8, "P8 dış saplama (VAC-TAH-P8)", "2", "42CrMo4 +QT", (XA, YA - 11, 500 + IZ_EK)),
    (9, "P9 taçlı somun M20×1,5 + kopilya Ø4", "2", "DIN 935, 8", (XA, YA - 15, 568 + IZ_EK)),
    (10, "Göbek flanşı arka (VAC-GBK-FL-R)", "2", "7075-T6 CNC", (XA, YA + 50, 548 + IZ_EK)),
    (11, "Porya arka (VAC-GBK-PO-R)", "2", "7075-T6 CNC", (XA, YA + 48, 492 + IZ_EK)),
    (12, "Disk taşıyıcı + 7\" disk", "2+2", "CNC / satın alma", (XA, YA - 88, 457 + IZ_EK)),
    (13, "Jant + 5 kollu merkez + Michelin 95/80 R16", "2", "Satın alma / CNC", (XA, YA + 270, 540)),
]

@eng_drawing(out=str(OUT / "VCN-v12-500_arka_tahrik_montaji.pdf"))
def tahrik_montaji():
    P = montaj_parcalari()
    sol = bd.Compound(children=list(P.values()), label="tahrik_sol")
    k = KIN["kinematik"]; a = {r["hareket"]: r for r in k}
    s = Sheet("A0", scale=0.5, title="ARKA TAHRİK MONTAJI (SOL; SAĞ AYNA)", part_number="VCN-v12-500", material="MONTAJ — PARÇA LİSTESİ NOTLARDA",
              revision="A", revisions=[("A", TARIH, "İLK YAYIN: DIN 808 20/42/82 İĞNELİ MAFSAL, ARAÇ ÇERÇEVESİ (İZ 1080)")], **ORT,
              notes=[f"PARÇA LİSTESİ (BALON NO · AD · ADET ARAÇ · MALZEME/TEDARİK):"] +
                    [f"({n}) {ad} · {adet} · {mz}" for n, ad, adet, mz, _ in LISTE] +
                    ["AYRICA: P10 kardan körüğü ×4 (mafsal göbeğine kelepçeli), P11 mil muhafazası 1 mm Al U kanal ×2 (madde 34f), P13 pim ISO 8734 Ø6×14 ×6, mafsal pimleri Ø6 ×8 (görünüşte yok).",
                     f"MAFSAL MERKEZLERİ ARASI {KIN['mafsal_merkezleri_arasi_mm']:.0f} mm (STATİK). İÇ MAFSAL z {Z_IC:.0f}, DIŞ z {Z_DIS:.0f} (ARAÇ).",
                     f"YAYLANMA −25 / +25 mm: İÇ AÇI {a[-25]['ic_aci']:.2f}° / {a[25]['ic_aci']:.2f}°, DIŞ AÇI {a[-25]['dis_aci']:.2f}° / {a[25]['dis_aci']:.2f}°; EN ÇOK {KIN['maks_aci_derece']:.2f}°.",
                     f"DALMA (KAYAR KAMA) {KIN['dalma_araligi_mm'][0]:+.2f} … {KIN['dalma_araligi_mm'][1]:+.2f} mm; KAMA TEMASI 60 mm, PAY ±10 mm. TEK MAFSAL HIZ DALGALANMASI %{KIN['hiz_dalgalanmasi_tek_mafsal_yuzde']:.2f}.",
                     "İKİ MAFSALIN ÇATALLARI AYNI FAZDA TAKILIR (ARA MİL ÜZERİNDEKİ İKİ ÇATAL AYNI DÜZLEMDE): HIZ DALGALANMASI SIFIRLANIR.",
                     "PİMLER Ø6 H8, MAFSAL İLE MİL BİRLİKTE DELİNİR; MİL UÇLARI Ø20 h7.",
                     "[VARSAYIM] MOTOR/DİFERANSİYEL YAN YÜZ 4×M8 DELİK ÇEMBERİ (PCD 62) ÖLÇÜLMEDİ: ASMA PLAKASI DELİKLERİ ÖLÇÜMDEN SONRA KESİLİR.",
                     "[VARSAYIM] ÜNİTE AKS AĞZI 20 mm, KEÇE YÜZÜ z ±61 (BEYAN). MAFSAL GÖBEK DELİK DERİNLİĞİ ≥25 mm ÜRÜNLE TEYİT."])
    vp = ciz(sol)
    on = s.view(vp, "right", at=(720, 600), label="ARKADAN GÖRÜNÜŞ (AKS EKSENİ DÜZLEMİ, x 2475)")
    ust = s.view(vp.rotate(bd.Axis.Z, -90), "top", at=(720, 240), label="ÜSTTEN GÖRÜNÜŞ (90° DÖNDÜRÜLMÜŞ: TEKER SOLDA)")
    on.dim(T((XA, YA, Z_IC)), T((XA, YA, Z_DIS)), offset=-140, text="MAFSAL MERKEZLERİ <>")
    on.dim(T((XA, YA, 0)), T((XA, YA, Z_IC)), offset=-120)
    on.dim(T((XA, YA, 0)), T((XA, YA, 540)), offset=-160, text="TEKER MERKEZİ <>")
    for n, ad, adet, mz, p in LISTE:
        on.note(f"({n})", T(p), offset=(8 * (n % 3 - 1), 55 if n % 2 else -55))
    return s

@eng_drawing(out=str(OUT / "VCN-v12-505_kardan_mafsal.pdf"))
def kardan_mafsal():
    D, D1, L, L1 = 20.0, 42.0, 82.0, 41.0
    g = bd.Solid.make_cylinder(D1 / 2, L - 0.0)
    g = g - bd.Solid.make_cylinder(D / 2, 28.0) - bd.Solid.make_cylinder(D / 2, 28.0).moved(bd.Location((0, 0, L - 28.0)))
    capraz = bd.Box(D1 + 2, 14, 14).moved(bd.Location((0, 0, L1))) + bd.Box(14, D1 + 2, 14).moved(bd.Location((0, 0, L1)))
    g = g - bd.Box(D1 + 4, 6, 10).moved(bd.Location((0, 0, L1))) + capraz            # haç bölgesi (temsili)
    for z in (10.0, L - 10.0):
        g = g - bd.Solid.make_cylinder(3.0, D1 + 4).moved(bd.Location((0, (D1 + 4) / 2, z), (90, 0, 0)))
    s = Sheet("A2", scale=1.5, title="KARDAN MAFSAL DIN 808 TEKLİ İĞNE YATAKLI, DELİK 20", part_number="VCN-v12-505",
              material="SATIN ALMA: norelem 23406-20082 (ÇELİK, TAŞLANMIŞ)", revision="A",
              revisions=[("A", TARIH, "İLK YAYIN (Ø40×104 TEMSİLİ YERİNE GERÇEK 20/42/82)")], **ORT,
              notes=["ÜRÜN: norelem 23406-20082, DIN 808 TEKLİ, İĞNE YATAKLI, DÜZ DELİK Ø20 (norelem Türkiye). D 20, D1 42, L 82, L1 41 [Ürün].",
                     "4 ADET (HER MİLDE İÇ + DIŞ). TEDARİKÇİ: İĞNE YATAKLI TİP 1000–4000 dev/dk İÇİN; KAYMALI (GLEIT) TİP KULLANILMAZ.",
                     "TORK [Ürün, Mädler WE 20H7×82 benzeri]: 312 N·m @100, 156 N·m @300, 78 N·m @700 dev/dk → 450 dev/dk ≈117 N·m [Hesap, ara değer].",
                     "YÜK: MOTOR TEPE 32 N·m/TEKER → SF ≈3,7 (450 dev/dk). TEKER KAYMA SINIRI 149 N·m KISA SÜRELİ, DÜŞÜK HIZDA (≤312 N·m @100).",
                     f"AÇI: KATALOG ≤45°; ÇALIŞMA ≤{KIN['maks_aci_derece']:.1f}° (aks_mili_v12). KÜÇÜK AÇIDA TORK DÜŞÜMÜ YOK.",
                     "İŞLEME (BİZDE): HER GÖBEĞE Ø6 H8 PİM DELİĞİ, UÇTAN 10 mm, MİL İLE BİRLİKTE DELİNİR; ÇATALLAR AYNI FAZDA.",
                     "[VARSAYIM] GÖBEK DELİK DERİNLİĞİ 28 mm (MİL 25 mm GİRER); ÜRÜN GELİNCE ÖLÇÜLÜR. KÖRÜK P10 Ø72 GÖBEĞE KELEPÇELİ."])
    top, front, right = s.three_views(g, gap=45)
    front.overall()
    front.dim((-D1 / 2, 0, L), (D1 / 2, 0, L), offset=12, text="⌀<>")
    front.dim((-D / 2, 0, 0), (D / 2, 0, 0), offset=-12, text="⌀<> (DELİK)")
    front.dim((D1 / 2, 0, 0), (D1 / 2, 0, L1), offset=14)
    front.dim((D1 / 2, 0, 0), (D1 / 2, 0, 10.0), offset=28)
    return s

if __name__ == "__main__":
    for fn in (kardan_mafsal, tahrik_montaji):
        if len(sys.argv) > 1 and not fn.__name__.startswith(sys.argv[1]): continue
        try: print(fn(), flush=True)
        except Exception as e: print("HATA", fn.__name__, repr(e)[:800], flush=True)
