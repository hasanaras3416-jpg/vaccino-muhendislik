"""Sunum / flaş bellek klasörü (19 Ara 2026): VACCİNO'ya ait gösterilebilecek her şey tek klasörde + zip.
Çıktı: export/Vaccino_Sunum/ (klasör) ve export/Vaccino_Sunum.zip (STEP hariç; STEP ayrı zip: export/vaccino_v12/Vaccino_v12_STEP.zip).
İçinde: 00_BASLA_BURADAN.html (çevrimdışı açılan dizin), Vaccino_V12_Bir_Bakista.pdf (2 sayfa özet), görseller, çizimler, raporlar, elektronik, hesaplar.
Çalıştır: python3 araclar/sunum_klasoru.py"""
import json, shutil, zipfile, html, io
from pathlib import Path
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

K = Path(__file__).resolve().parents[1]
OUT = K / "export/Vaccino_Sunum"
if OUT.exists(): shutil.rmtree(OUT)
GRUP = {
    "01_Arac_Gorselleri/Kabuklu_GT_V10": sorted((K / "export/vaccino_v10/goruntu").glob("*.png")) + [K / "tasarim/gt3d/render/v10" / f for f in ("gt_on_34.png", "gt_yan.png", "gt_arka_34.png", "gt_ust_34.png", "gt_on.png", "gt_arka.png")],
    "01_Arac_Gorselleri/V12_CAD": sorted((K / "export/vaccino_v12/goruntu").glob("*.png")),
    "01_Arac_Gorselleri/Mekanik_Fotograflar": sorted((K / "rapor/plan/foto").glob("*.png")) + sorted((K / "rapor/sunum").glob("*.png")),
    "02_Teknik_Cizimler": [K / "cizim/VACCINO_V12_Cizim_Paketi.pdf", K / "rapor/plan/cizim/VCN-v12-000_genel.png", K / "rapor/plan/cizim/VCN-v12-000_genel.pdf",
                           K / "rapor/plan/cizim/VCN-v12-500_arka_tahrik_montaji.pdf", K / "rapor/plan/cizim/VCN-v12-445_mc2_aktuator_unitesi.pdf", K / "rapor/plan/cizim/VCN-v12-445_mc2_aktuator_parcalari.pdf", K / "rapor/plan/cizim/VCN-v12-440_mc2_besik_braketi.pdf", K / "rapor/plan/cizim/VCN-v11-210_alt_salincak_v11_on_sol.pdf",
                           K / "cizim/gobek_cnc_parcalari.pdf", K / "cizim/tahrik_parcalari.pdf", K / "cizim/Malzeme_Sartnamesi.pdf"],
    "03_Siparis_Paketleri": [K / "cizim/Aks_Mili_Siparis_Paketi.pdf", K / "cizim/Gobek_CNC_Siparis.pdf"],
    "04_Raporlar": [K / "rapor/Vaccino_V12_Proje_Dosyasi.pdf", K / "rapor/Vaccino_Teknik_Rapor_Cilt1_Mekanik.pdf", K / "rapor/Vaccino_Teknik_Rapor_Cilt2_Elektronik.pdf", K / "rapor/Vaccino_V12_Neden_Boyle.pdf",
                    K / "rapor/plan/Vaccino_Sezon_Planlama_Raporu.pdf", K / "rapor/sezon/Vaccino_Sezon_Durum_Raporu_2026-12.pdf"],
    "05_Robotaksi_2027": [K / "robotaksi/Vaccino_Robotaksi_2027_TYF.pdf", K / "robotaksi/Vaccino_Robotaksi_2027_KTR.pdf"],
    "06_Tahrik_ve_Mekanik_Detay": sorted((K / "rapor/tahrik_hat").glob("*.png")) + sorted((K / "rapor/kabuk").glob("*.png")) + sorted((K / "rapor/sekil_v2").glob("*.png")),
    "07_Elektronik": [K / "elektrik" / f for f in ("mimari_v1.pdf", "mimari_v1.png", "fren_v1.pdf", "fren_v1.png")] + sorted((K / "rapor/elektronik").glob("*.png")),
}
ACIKLAMA = {"01_Arac_Gorselleri/Kabuklu_GT_V10": "Karbon kabuklu GT tasarım (sunum için en güzel görseller)",
            "01_Arac_Gorselleri/V12_CAD": "Güncel V12 CAD görüntüleri (kabuklu, 3/4, yan, üst, detay)",
            "01_Arac_Gorselleri/Mekanik_Fotograflar": "Kabuksuz mekanik: şase, ön köşe, arka tahrik, fren, kokpit, koltuk/kemer",
            "02_Teknik_Cizimler": "Toplu çizim paketi (34 sayfa), genel görünüş, tahrik montajı, MC2 aktüatörü, CNC ve tahrik paftaları",
            "03_Siparis_Paketleri": "Atölyeye verilecek dosyalar: aks mili (şaft) paketi, göbek CNC siparişi",
            "04_Raporlar": "V12 proje dosyası (genel anlatım için ilk açılacak), teknik rapor Cilt 1 (mekanik) / Cilt 2 (elektronik), 'Bu parça neden böyle?', sezon planı ve durum raporu",
            "05_Robotaksi_2027": "TEKNOFEST Robotaksi 2027 TYF ve KTR",
            "06_Tahrik_ve_Mekanik_Detay": "Tahrik hattı (etiketli + kesit), kabuk/koltuk detayları, hesap grafikleri",
            "07_Elektronik": "Elektrik mimarisi, fren mimarisi, PCB görselleri"}

# --------------------------------------------------------------- 2 sayfa "bir bakışta"
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
MAVI = colors.HexColor("#1e3a5f")
st = lambda n, f, s, c=colors.black: ParagraphStyle(n, fontName=f, fontSize=s, leading=s * 1.3, textColor=c)
B, A, H, Pp, T, TB = st("b", "DVB", 22, MAVI), st("a", "DV", 10, colors.HexColor("#5b6472")), st("h", "DVB", 12, MAVI), st("p", "DV", 9), st("t", "DV", 8.5), st("tb", "DVB", 8.5, colors.white)
def tablo(r, w):
    t = Table([[Paragraph(str(c), TB) for c in r[0]]] + [[Paragraph(str(c), T) for c in x] for x in r[1:]], colWidths=[v * mm for v in w])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), MAVI), ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c7cfd9")),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef2f7")]), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return t
kural = json.loads((K / "out/mesh_kural_v12.json").read_text()); kut = json.loads((K / "out/kutle_v11.json").read_text())
ak = json.loads((K / "out/aks_mili_v12.json").read_text())
b = kural["45abc_boyut"]
h = [Paragraph("VACCİNO V12 — bir bakışta", B), Paragraph("OİB VACCİNO · Shell Eco-marathon 2027 Urban Concept · TEKNOFEST Robotaksi 2027 · Aralık 2026", A), Spacer(1, 4),
     Image(str(K / "export/vaccino_v10/goruntu/v10_on34.png"), width=180 * mm, height=95 * mm), Spacer(1, 4),
     tablo([["Konu", "Değer", "Kural / not"],
            ["Boyut (U × G × Y)", f"{b['uzunluk']:.0f} × {b['genislik_aynalar_haric']:.0f} × {b['yukseklik']:.0f} mm", "Madde 45 ✓ (G 1200–1300, Y 1000–1300)"],
            ["Dingil / ön iz", "2000 / 1080 mm", "Madde 45d–e ✓"],
            ["Yerden yükseklik", f"{kural['45g_yerden_yukseklik']['mm']:.0f} mm", "≥100 ✓"],
            ["Kütle (sürücüsüz)", "≈168 kg (sandviç kabuk) / 179 kg (monolitik)", "Madde 45h ≤225 ✓ [Hesap]"],
            ["Dönüş yarıçapı", "5,88 m", "Madde 47 ≤6 m ✓ [Hesap]"],
            ["Şase", "6061-T6 Ø30×2 boru uzay kafes, 25,7 kg; 1 g SF 3,9 · 700 N çatı SF 1,7 · burulma 706 N·m/°", "Madde 26 ✓ [Hesap, kiriş FEM]"],
            ["Süspansiyon", "Çift salıncak, DNM RCP2S 190×51 coilover, GE 10 E rotiller, kingpin cıvatalı ön köşe", "Bump steer ≤0,23°"],
            ["Direksiyon", "Kremayer + 113,9 mm kısa porya kolu, tek kardanlı kolon; otonom için kavramalı step motor", "Madde 32d"],
            ["Tahrik", f"48 V 1 kW motor + diferansiyel; DIN 808 iğneli kardanlı aks milleri (açı ≤{ak['maks_aci_derece']:.1f}°)", "450 dev/dk"],
            ["Fren", "4 disk (7\"), 2 tandem ana merkez: pedal MC1 + otonom MC2, mekik valf, arka oransal valf", "Madde 51 ✓; 0,8 g'de ayak ≈292 N"],
            ["Enerji", "15s3p LiFePO₄ (HDA 32700), ≈54,8 V, ≈864 Wh, BMS paket içinde", "Madde 56–57 ✓"],
            ["Kabuk", "GT tarzı çok parçalı karbon fiber (sandviç ≈33 kg); üretim Konya", "Madde 46 ✓"],
            ["Otonom", "LiDAR + ZED 2i + ayna kameraları, sensör tacı; ROS 2 / MuJoCo simülasyonu", "SEM Bölüm IV / Robotaksi"]],
           [35, 95, 50]),
     PageBreak(),
     Paragraph("Neredeyiz? (Aralık 2026)", H)] + [Paragraph(x, Pp, bulletText="•") for x in (
        "<b>Tasarım:</b> V12 tam araç CAD'i, çakışma ve şartname kontrolleri tamam (595 parça, boşta parça 0). Toplu çizim paketi 29 sayfa.",
        "<b>Üretime hazır:</b> şase kesim listesi, göbek CNC paketi (porya, flanş, kollu merkez, disk taşıyıcı), aks mili (şaft) sipariş paketi.",
        "<b>Seçilen ürünler:</b> DNM RCP2S coilover, Wilwood PS-1 kaliper + 7\" disk, tandem ana merkezler, DIN 808 iğneli kardan mafsal.",
        "<b>Devam eden:</b> coilover bağlantı geometrisi (550 lb yayla 2,1 Hz için), otonom fren aktüatörü (kendin-kur bilyalı vidalı ünite), koltuk, motor delik çemberi ölçümü, kabuk A-yüzeyi (Konya).",
        "<b>Kaynak:</b> tüm hesaplar ve CAD tek depoda; her sayı [Ölçüm]/[Hesap]/[VARSAYIM] etiketli.")] + [
     Spacer(1, 6), Image(str(K / "rapor/plan/cizim/VCN-v12-000_genel.png"), width=180 * mm, height=127 * mm),
     Spacer(1, 4), Image(str(K / "rapor/tahrik_hat/tahrik_hat_1_izometrik.png"), width=150 * mm, height=94 * mm)]
OUT.mkdir(parents=True)
SimpleDocTemplate(str(OUT / "Vaccino_V12_Bir_Bakista.pdf"), pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=12 * mm, bottomMargin=12 * mm,
                  title="VACCİNO V12 bir bakışta").build(h)

# --------------------------------------------------------------- kopyala + dizin
satirlar = []
for g, dosyalar in GRUP.items():
    d = OUT / g; d.mkdir(parents=True, exist_ok=True); n = 0
    for f in dosyalar:
        if f.exists(): shutil.copy2(f, d / f.name); n += 1
        else: print("YOK", f)
    satirlar.append((g, ACIKLAMA[g], sorted(p.name for p in d.iterdir())))
def li(g, ad):
    yol = f"{g}/{ad}"; resim = ad.lower().endswith(".png")
    return f'<li><a href="{html.escape(yol)}">{html.escape(ad)}</a></li>' if not resim else f'<a href="{html.escape(yol)}"><img src="{html.escape(yol)}" title="{html.escape(ad)}"></a>'
gov = []
for g, ac, adlar in satirlar:
    pdf = [a for a in adlar if not a.lower().endswith(".png")]; png = [a for a in adlar if a.lower().endswith(".png")]
    gov.append(f"<h2>{html.escape(g.replace('_', ' '))}</h2><p>{html.escape(ac)}</p>" + (f"<ul>{''.join(li(g, a) for a in pdf)}</ul>" if pdf else "")
               + (f"<div class=g>{''.join(li(g, a) for a in png)}</div>" if png else ""))
(OUT / "00_BASLA_BURADAN.html").write_text(f"""<!doctype html><html lang=tr><meta charset=utf-8><title>VACCİNO sunum klasörü</title>
<style>body{{font-family:system-ui,sans-serif;max-width:1100px;margin:24px auto;padding:0 16px;color:#1f2937}}h1{{color:#1e3a5f}}h2{{color:#1e3a5f;border-bottom:2px solid #e5e7eb;padding-bottom:4px;margin-top:28px}}
a{{color:#1d4ed8}}.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px}}.g img{{width:100%;border:1px solid #e5e7eb;border-radius:6px}}.k{{background:#eef2f7;padding:10px 14px;border-radius:8px}}</style>
<h1>VACCİNO V12 — sunum klasörü</h1><p class=k>Önce <a href="Vaccino_V12_Bir_Bakista.pdf"><b>Vaccino_V12_Bir_Bakista.pdf</b></a> (2 sayfa özet). Görsellere tıklayınca büyük açılır.
CAD (STEP, 85 MB) bu klasörde yok: depoda <code>export/vaccino_v12/Vaccino_v12_STEP.zip</code>. Hazırlanma: 19.12.2026.</p>
{''.join(gov)}</html>""", encoding="utf-8")
(OUT / "OKU_BENI.txt").write_text("VACCİNO sunum klasörü (19.12.2026)\n\n1) 00_BASLA_BURADAN.html dosyasını tarayıcıda açın (internet gerekmez).\n2) Hızlı özet: Vaccino_V12_Bir_Bakista.pdf\n"
                                  + "".join(f"- {g}: {ac}\n" for g, ac, _ in satirlar) + "\nCAD/STEP: depoda export/vaccino_v12/Vaccino_v12_STEP.zip (85 MB, ayrı indirilir).\n", encoding="utf-8")
PARCA = {"1_Gorseller": ["01_Arac_Gorselleri"], "2_Cizim_Detay": ["02_Teknik_Cizimler", "03_Siparis_Paketleri", "05_Robotaksi_2027", "06_Tahrik_ve_Mekanik_Detay", "07_Elektronik", ""],
         "3_Raporlar": ["04_Raporlar/Vaccino_Teknik", "04_Raporlar/Vaccino_V12", "04_Raporlar/Vaccino_Sezon_Durum"], "4_Sezon_Plani": ["04_Raporlar/Vaccino_Sezon_Planlama"]}
for f in (K / "export").glob("Vaccino_Sunum*.zip"): f.unlink()
for ad, onek in PARCA.items():   # GitHub 100 MB sınırı: 4 parça; hepsi aynı Vaccino_Sunum/ klasörüne açılır
    zp = K / f"export/Vaccino_Sunum_{ad}.zip"
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.rglob("*")):
            r = str(f.relative_to(OUT))
            if not f.is_file(): continue
            if any((o == "" and "/" not in r) or (o and r.startswith(o)) for o in onek): z.write(f, Path("Vaccino_Sunum") / r)
    print(zp.name, round(zp.stat().st_size / 1e6, 1), "MB")
