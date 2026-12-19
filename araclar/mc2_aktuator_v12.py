"""MC2 (motorlu ana merkez) aktüatör ünitesi — kavram + kap (gövde) çizimi, 19 Ara 2026.
Hazır kit bulunamadı (DEVIR/19); öneri: SFU1605 bilyalı vidalı mil + BK12 sabit yatak + 57 BLDC 24 V 200 W + 2:1 HTD-3M kayış.
Kuvvet halkası kapalı: MC flanşı → adaptör plaka → U kap yanları → arka plaka → BK12 → vida → somun → itme bloğu → itme çubuğu → MC pistonu
(şaseye eksenel yük gitmez). Yerel eksen: x = itme ekseni (MC flanş yüzü x=0, aktüatör +x tarafında), y yukarı, z yana.
Ölçüler: Wilwood 260-14957 flanş 100×46×10, M8 delik aralığı 81,8–86,4 [Ürün]; SFU1605/BK12/57BLDC tipik katalog ölçüleri [VARSAYIM: üreticiye göre ±2 mm].
Çalıştır: cad run araclar/mc2_aktuator_v12.py → rapor/plan/cizim/VCN-v12-445_mc2_aktuator_unitesi.pdf"""
import sys
from pathlib import Path
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from mc2_aktuator import *
OUT = ROOT / "rapor/plan/cizim"; OUT.mkdir(parents=True, exist_ok=True)

@eng_drawing(out=str(OUT / "VCN-v12-445_mc2_aktuator_unitesi.pdf"))
def aktuator():
    P = parcalar(); m = bd.Compound(children=list(P.values()))
    s = Sheet("A2", scale=1.0, title="MC2 AKTÜATÖR ÜNİTESİ (KAVRAM) — KAP VE YERLEŞİM", part_number="VCN-v12-445", material="KAP: EN AW-6061-T6 (10 / 3 / 2 mm)",
              revision="B", revisions=[("A", "2026-12-19", "KAVRAM"), ("B", "2026-12-19", "ENİNE YERLEŞİM + PARÇA PAFTALARI")], author="OİB VACCİNO", general_tolerance="ISO 2768-m",
              notes=["AMAÇ: OTONOM FREN İÇİN MC2'Yİ (WILWOOD 260-14957 7/8\") İTMEK. GEREKEN: 47,5 bar → 1,84 kN; ÇALIŞMA STROKU ≈10 mm, EN ÇOK 28 mm; 10 mm ≤0,25 s (≥40 mm/s).",
                     "SATIN ALMA: SFU1605 BİLYALI VİDA (Ø16, ADIM 5) + SOMUN, BK12 SABİT YATAK, 57BLDC 24 V 200 W 0,64 N·m (TEPE 1,9) + SÜRÜCÜ (BLD-750 SINIFI), HTD-3M 20T/40T KAYIŞ (2:1), LİNEER POT. 50 mm VEYA HALL + BASINÇ SENSÖRÜ.",
                     f"HESAP: VİDADA TORK 1,28 N·m (2:1) → F = 2π·T·η/p = 1,45 kN SÜREKLİ, TEPEDE ≈4,3 kN; VİDA HIZI 1500 dev/dk → 125 mm/s. [Hesap, η 0,9]",
                     "KUVVET HALKASI KAPALI: MC FLANŞI → A1 → U KAP → A3 → BK12 → VİDA → SOMUN → A5 → İTME ÇUBUĞU. ŞASEYE YALNIZ AĞIRLIK GİDER (MC2 FLANŞ SORUNU, DEVIR/17, BU PLAKAYLA ÇÖZÜLÜR).",
                     "A1: 10 mm, 2×M8 OVAL (z ±42, 81,8–86,4), Ø25 İTME ÇUBUĞU DELİĞİ. A3: 10 mm, BK12 4×M6 [ÜRÜNE GÖRE]. U KAP 3 mm BÜKÜM, A1/A3'E 4+4 M5. KAPAK 2 mm.",
                     "A5 İTME BLOĞU: SOMUN FLANŞINA 6×M5; YAN KULAK U KAP YARIĞINDA KAYAR (DÖNME KİLİDİ) VE POT. KOLUNU TAŞIR. ENERJİ KESİLİNCE MC YAYI GERİ İTER (BİLYALI VİDA KENDİNİ TUTMAZ) → FREN BIRAKIR.",
                     "[VARSAYIM] SFU1605 SOMUN Ø28/Ø48×42, BK12 25×60×43, MOTOR 57×57×100: ÜRÜN GELİNCE ÖLÇÜLÜR, ÇİZİM GÜNCELLENİR.",
                     f"YERLEŞİM (19 ARA, KAPTAN ONAYI): ÜNİTE ENİNE — EKSEN x 110, y 60; MC FLANŞI z 0, GÖVDE +z, AKTÜATÖR −z (MC FLANŞINDAN {X_END + 18:.0f} mm). TABAN PLAKASI VCN-v12-440 REV B (B001 + B019 ÜSTÜ).",
                     "PARÇA PAFTALARI: SAYFA 2 A1, 3 A2, 4 A3, 5 A5. SATIN ALMA LİSTESİ VE LİNKLER: DEVIR/19 §4."])
    top, front, right, iso = s.three_views(m, iso=True, gap=40)
    top.overall(); front.overall()
    return s


def _parca(ad, baslik, no, malz, notlar, olcek=1.0, boyut="A2"):
    g = parcalar()[ad]
    s = Sheet(boyut, scale=olcek, title=baslik, part_number=f"VCN-v12-445-{no}", material=malz, revision="B", author="OİB VACCİNO",
              general_tolerance="ISO 2768-m", notes=notlar)
    top, front, right, iso = s.three_views(g, iso=True, gap=35)
    top.overall(); front.overall(); right.overall()
    return s

@eng_drawing(out=str(OUT / "VCN-v12-445_mc2_aktuator_parcalari.pdf"))
def parca_paftalari():
    return [
        _parca("A1_adaptor_plaka", "MC2 AKTÜATÖR A1 ADAPTÖR PLAKA", "A1", "EN AW-6061-T6 LEVHA 10 mm",
               ["1 ADET. LAZER/SU JETİ + DELİK. MC FLANŞI (WILWOOD 260-14957) 2×M8 OVAL: MERKEZLER ±40,9…±43,2 (81,8–86,4 ARALIK), GENİŞLİK 8,5.",
                "MERKEZ Ø25 İTME ÇUBUĞU GEÇİŞİ. KAP BAĞLANTISI: YAN KENARLARDA 2+2 M5 DİŞ, DERİNLİK 10 (U KAP YANLARINA), ALT KENARDA 2 M5.",
                "ÖN YÜZ DÜZLEMSELLİK 0,1 (MC FLANŞI OTURUR). KESKİN KENAR KIRILIR, ELOKSAL TABİİ."]),
        _parca("A2_U_kap", "MC2 AKTÜATÖR A2 U KAP (BÜKÜM)", "A2", "EN AW-5754-H22 SAC 3 mm (BÜKÜLEBİLİR)",
               ["1 ADET. AÇINIM LAZER KESİM, 2 BÜKÜM 90° (İÇ R 3). İÇ ÖLÇÜ 64 × 62.",
                "YAN SACDA KIZAK YARIĞI 38 × 8 (İTME BLOĞU KULAĞI + POT. KOLU): KENARLAR ÇAPAKSIZ.",
                "A1 VE A3'E 2+2 M5 HAVŞA BAŞLI CIVATA (DELİK Ø5,5). KAPAK A4 (2 mm) ÜSTTEN 4 × M4."]),
        _parca("A3_arka_plaka", "MC2 AKTÜATÖR A3 ARKA PLAKA (BK12 + MOTOR)", "A3", "EN AW-6061-T6 LEVHA 10 mm",
               ["1 ADET. VİDA EKSENİNDE Ø26 GEÇİŞ, MOTOR EKSENİNDE Ø40 (MOTOR PİLOTU, ÜRÜNE GÖRE), MOTOR 4×M5 PCD [ÜRÜNE GÖRE].",
                "BK12 BAĞLANTISI 4×M6 [ÜRÜNE GÖRE, TİPİK ARALIK 46 × 25]. VİDA–MOTOR EKSEN ARASI 66 ±0,2 (KAYIŞ GERDİRME İÇİN MOTOR DELİKLERİ 4 mm OVAL).",
                "KUVVET HALKASININ PARÇASI: 1,8 kN ÇEKME — 10 mm 6061 YETERLİ [Hesap]."]),
        _parca("A5_itme_blogu", "MC2 AKTÜATÖR A5 İTME BLOĞU", "A5", "EN AW-7075-T6 ÇUBUK Ø50", [
                "1 ADET. TORNA + FREZE. SOMUN FLANŞINA 6×M5 (SFU1605 FLANŞ PCD 38 [ÜRÜNE GÖRE]).",
                "ÖN YÜZDE MC İTME ÇUBUĞU YUVASI Ø8,2 × 10 (WILWOOD ÇUBUK UCU [ÜRÜNE GÖRE]); YAN KULAK 14 × 8 × 8 KAP YARIĞINDA KAYAR (DÖNME KİLİDİ).",
                "KULAĞA LİNEER POTANSİYOMETRE KOLU M4."], olcek=2.0),
    ]

if __name__ == "__main__":
    print(aktuator()); print(parca_paftalari())
