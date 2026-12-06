"""Vaccino 26/27 mekanik tasarım raporu (PDF). Sayılar analiz çıktılarından (out/*.json, sim/*.json) okunur; elle yazılanlar
kaynak raporlardan alınmış ve öyle işaretlenmiştir. Çalıştır: python3 src/rapor_pdf.py → rapor/Vaccino_Mekanik_Rapor.pdf"""
import json, math, datetime
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image,
                                PageBreak, KeepTogether, NextPageTemplate)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "rapor"; OUT.mkdir(exist_ok=True); FIG = OUT / "sekil"; FIG.mkdir(exist_ok=True)
J = lambda p: json.loads((ROOT / p).read_text())
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": "#999999", "axes.labelcolor": "#191919",
                     "xtick.color": "#666666", "ytick.color": "#666666", "axes.spines.top": False, "axes.spines.right": False})
MAVI, TURUNCU, GRI = "#257de0", "#f47230", "#666666"

# ---------------- veriler
KT = J("out/kutle_tablosu.json"); KF = J("out/konfig_karsilastirma.json"); KV = J("out/kapi_varyant.json")
SK = J("out/susp_kinematik.json"); SY = J("out/susp_yukler.json"); AM2 = J("out/aks_mili_v2.json"); TKU = J("out/tahrik_kutle.json")
TSK = J("out/tahrik_sase_kontrol.json"); OB = J("out/oturma_basinci_adc.json"); SB = J("out/surucu_bosluk.json")
ST = J("sim/test_sonuclari.json"); AP = J("sim/arac_parametreleri.json")
def f1(x, n=1): return f"{x:.{n}f}".replace(".", ",")

# ---------------- stiller
S = {}
S["body"] = ParagraphStyle("body", fontName="DV", fontSize=9.2, leading=12.6, spaceAfter=4)
S["small"] = ParagraphStyle("small", parent=S["body"], fontSize=7.8, leading=10, textColor=colors.HexColor("#555555"))
S["h1"] = ParagraphStyle("h1", fontName="DVB", fontSize=16, leading=20, spaceBefore=4, spaceAfter=8, textColor=colors.HexColor("#0b3d91"))
S["h2"] = ParagraphStyle("h2", fontName="DVB", fontSize=11.5, leading=15, spaceBefore=8, spaceAfter=4, textColor=colors.HexColor("#191919"))
S["bul"] = ParagraphStyle("bul", parent=S["body"], leftIndent=10, bulletIndent=2)
S["cell"] = ParagraphStyle("cell", fontName="DV", fontSize=7.8, leading=9.6)
S["cellb"] = ParagraphStyle("cellb", fontName="DVB", fontSize=7.8, leading=9.6)
S["cap"] = ParagraphStyle("cap", fontName="DV", fontSize=7.8, leading=10, alignment=TA_CENTER, textColor=colors.HexColor("#555555"), spaceAfter=8)
S["title"] = ParagraphStyle("title", fontName="DVB", fontSize=26, leading=32, alignment=TA_CENTER, textColor=colors.HexColor("#0b3d91"))
S["sub"] = ParagraphStyle("sub", fontName="DV", fontSize=12, leading=16, alignment=TA_CENTER, textColor=colors.HexColor("#333333"))

def P(t, st="body"): return Paragraph(t, S[st])
def B(items): return [Paragraph(t, S["bul"], bulletText="•") for t in items]
def H1(t): p = Paragraph(t, S["h1"]); p._bm = t; return p
def H2(t): return Paragraph(t, S["h2"])
def tablo(rows, widths=None, bas=True, vurgu=()):
    data = [[Paragraph(str(c), S["cellb"] if (bas and i == 0) else S["cell"]) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if bas else 0)
    st = [("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c8c8c8")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3), ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]
    if bas: st.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eef8")))
    for r in vurgu: st.append(("BACKGROUND", (0, r), (-1, r), colors.HexColor("#fff4e5")))
    t.setStyle(TableStyle(st)); return t
def resim(p, w=170, cap=None, maxh=115):
    from reportlab.lib.utils import ImageReader
    p = ROOT / p if not str(p).startswith("/") else Path(p)
    iw, ih = ImageReader(str(p)).getSize(); h = w * ih / iw
    if h > maxh: w, h = w * maxh / h, maxh
    out = [Image(str(p), width=w * mm, height=h * mm)]
    if cap: out.append(P(cap, "cap"))
    return KeepTogether(out)

# ---------------- şekiller
def grup_adi(ad):
    if ad.startswith("surucu"): return "Sürücü (70 kg)"
    if ad.startswith("sase"): return "Şase (Ø30×2 Al)"
    if ad.startswith("govde"): return "Gövde kabuğu [tahmin]"
    if ad.startswith("kose_"): return "Teker + göbek + fren (4 köşe)"
    if ad.startswith(("salincak", "coilover", "rot_", "toe_kolu")): return "Süspansiyon"
    if ad.startswith(("motor_", "aks_mili")): return "Tahrik (motor, yuva, miller)"
    if ad.startswith(("aku", "BMS", "joulemetre", "semg4", "kablolar", "ADC")): return "Enerji + elektronik"
    if ad.startswith(("direksiyon", "kremayer", "fren")): return "Direksiyon + fren donanımı"
    return "Kabin: koltuk, saclar, kapılar, ışıklar"
gr = {}
for k in KT["kalemler"]: gr[grup_adi(k["ad"])] = gr.get(grup_adi(k["ad"]), 0) + k["kg"]
grs = sorted(gr.items(), key=lambda t: t[1])
fig, ax = plt.subplots(figsize=(7.2, 3.4))
y = np.arange(len(grs)); ax.barh(y, [v for _, v in grs], color=MAVI, height=0.62)
for i, (n, v) in enumerate(grs): ax.text(v + 1, i, f"{v:.1f} kg  (%{100 * v / KT['toplam']['kg']:.0f})".replace(".", ","), va="center", fontsize=8, color="#191919")
ax.set_yticks(y, [n for n, _ in grs]); ax.set_xlabel("kg"); ax.grid(axis="x", color="#e6e6e6", lw=0.6); ax.set_axisbelow(True)
ax.set_xlim(0, max(gr.values()) * 1.32); ax.tick_params(axis="y", length=0)
ax.set_title(f"Kütle dağılımı — toplam {KT['toplam']['kg']:.1f} kg (sürücü dahil)".replace(".", ","), loc="left", fontsize=10, color="#191919")
fig.tight_layout(); fig.savefig(FIG / "kutle_gruplar.png", dpi=200); plt.close(fig)

# köşe yükleri şeması
T_ = KT["toplam"]; m = T_["kg"]; xcg, ycg, zcg = T_["AM_mm"]; L, t = 2000.0, 1010.0
on, arka = T_["on_aks_kg"], T_["arka_aks_kg"]
sol_pay = 0.5 + zcg / t
kose = {"ön sol": on * sol_pay, "ön sağ": on * (1 - sol_pay), "arka sol": arka * sol_pay, "arka sağ": arka * (1 - sol_pay)}
fig, ax = plt.subplots(figsize=(7.2, 3.0))
ax.add_patch(plt.Rectangle((0, -615), 2830, 1230, fill=False, ec="#999999", lw=0.8))
for (xx, zz, nm) in ((475, 505, "ön sol"), (475, -505, "ön sağ"), (2475, 505, "arka sol"), (2475, -505, "arka sağ")):
    ax.add_patch(plt.Rectangle((xx - 279, zz - 48), 558, 96, color="#cfd8e6"))
    ax.text(xx, zz + (90 if zz > 0 else -130), f"{nm}\n{kose[nm]:.1f} kg".replace(".", ","), ha="center", fontsize=8, color="#191919")
ax.plot([xcg], [zcg], marker="o", ms=9, color=TURUNCU, mec="white", mew=1.5)
ax.annotate(f"AM: x={xcg:.0f}, yerden {T_['AM_zeminden_mm']:.0f} mm".replace(".", ","), (xcg, zcg), (xcg + 180, 180), fontsize=8, color="#191919",
            arrowprops=dict(arrowstyle="-", color="#999999", lw=0.6))
ax.text(475, 0, f"ön aks\n{on:.1f} kg (%{100 * on / m:.1f})".replace(".", ","), ha="center", va="center", fontsize=8)
ax.text(2475, 0, f"arka aks\n{arka:.1f} kg (%{100 * arka / m:.1f})".replace(".", ","), ha="center", va="center", fontsize=8)
ax.annotate("", (2475, -700), (475, -700), arrowprops=dict(arrowstyle="<->", color=GRI, lw=0.6)); ax.text(1475, -760, "dingil mesafesi 2000", ha="center", fontsize=7.5, color=GRI)
ax.text(-40, 0, "burun", rotation=90, va="center", ha="right", fontsize=7.5, color=GRI)
ax.set_xlim(-150, 2950); ax.set_ylim(-820, 760); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Üstten: aks ve köşe yükleri (statik, sürücü dahil)", loc="left", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "kose_yukleri.png", dpi=200); plt.close(fig)

# süspansiyon kinematiği: kamber ve roll merkezi
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.6))
for ad, renk, et in (("on", MAVI, "ön"), ("arka", TURUNCU, "arka")):
    r = SK[ad]["kinematik"]; h = [x["hareket"] for x in r]
    axs[0].plot(h, [x["kamber"] for x in r], color=renk, lw=2, label=et); axs[1].plot(h, [x["RC"] for x in r], color=renk, lw=2, label=et)
    axs[0].text(h[-1] + 1, r[-1]["kamber"], et, color="#191919", fontsize=8, va="center")
    axs[1].text(h[-1] + 1, r[-1]["RC"], et, color="#191919", fontsize=8, va="center")
axs[0].set_title("Kamber (°) — teker hareketine göre", loc="left", fontsize=9); axs[1].set_title("Roll merkezi yerden (mm)", loc="left", fontsize=9)
for a in axs: a.set_xlabel("teker hareketi (mm, + basma)"); a.grid(color="#eeeeee", lw=0.6); a.axvline(0, color="#cccccc", lw=0.6)
axs[0].legend(frameon=False, fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "kinematik.png", dpi=200); plt.close(fig)

# ---------------- belge
class Doc(BaseDocTemplate):
    def afterFlowable(self, fl):
        if hasattr(fl, "_bm"):
            self.notify("TOCEntry", (0, fl._bm, self.page))
            key = f"b{self.page}_{abs(hash(fl._bm))}"; self.canv.bookmarkPage(key); self.canv.addOutlineEntry(fl._bm, key, 0)
TARIH = "2 Aralık 2026"
def sayfa(c, d):
    c.saveState(); c.setFont("DV", 7.5); c.setFillColor(colors.HexColor("#777777"))
    c.drawString(18 * mm, 10 * mm, f"Vaccino 26/27 — Mekanik Tasarım Raporu v3.3 · {TARIH}")
    c.drawRightString(192 * mm, 10 * mm, f"{d.page}"); c.setStrokeColor(colors.HexColor("#dddddd")); c.line(18 * mm, 13 * mm, 192 * mm, 13 * mm); c.restoreState()
doc = Doc(str(OUT / "Vaccino_Mekanik_Rapor.pdf"), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
          title="Vaccino 26/27 Mekanik Tasarım Raporu", author="Vaccino mekanik")
fr = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
doc.addPageTemplates([PageTemplate("kapak", [fr]), PageTemplate("normal", [fr], onPage=sayfa)])
E = []

# ---------- kapak
E += [Spacer(1, 30 * mm), P("Vaccino 26/27", "title"), Spacer(1, 4 * mm),
      P("Shell Eco-marathon 2027 · Urban Concept · Batarya-Elektrik", "sub"),
      P("Mekanik Tasarım Raporu — şase, süspansiyon, göbek, tahrik, kabin, kütle", "sub"), Spacer(1, 8 * mm),
      resim("out/montaj/arac_v33_-130_25.png", 165, None, 110), Spacer(1, 8 * mm),
      P(f"Sürüm v3.3 · {TARIH}", "sub"),
      P("Bu rapordaki sayılar proje deposundaki analiz betiklerinin çıktılarından (out/*.json, sim/*.json) üretilmiştir. "
        "<b>[Ölçüm]</b> hesaplanan, <b>[Beyan]</b> ekipten gelen, <b>[VARSAYIM]</b> doğrulanması gereken değerdir.", "small"),
      NextPageTemplate("normal"), PageBreak()]

# ---------- içindekiler
toc = TableOfContents(); toc.levelStyles = [ParagraphStyle("t0", fontName="DV", fontSize=10, leading=15, leftIndent=6)]
E += [P("İçindekiler", "h1"), toc, PageBreak()]

# ---------- 0 özet
ty = KF["B paketi"]
E += [H1("Yönetici özeti"), P("Temel mimari oturdu: şase, süspansiyon, göbek/teker, tahrik, kapı ve kabin modellenip test edildi. "
      "Araç tam montajı çakışma kontrolünden geçiyor; yazılım ekibi için simülasyon modeli hazır. Sıradaki aşama detaylandırma ve imalat resimleri.")]
ozet = [["Konu", "Değer", "Durum"],
        ["Toplam kütle (sürücü 70 kg dahil)", f"{f1(T_['kg'])} kg · sürücüsüz {f1(T_['surucusuz_kg'])} kg", "Kural ≤225 kg (sürücüsüz) ✓"],
        ["Ağırlık dağılımı (ön / arka)", f"%{f1(T_['on_yuzde'])} / %{f1(100 - T_['on_yuzde'])}", "—"],
        ["Ağırlık merkezi yüksekliği", f"{f1(T_['AM_zeminden_mm'], 0)} mm (yerden)", "—"],
        ["Dingil mesafesi / iz", "2000 mm / 1010 – 1010 mm", "45d, 45e ✓"],
        ["Şase (v3.2, B paketi)", f"{f1(ty['kutle_kg'])} kg · burulma {ty['burulma_Nm_derece']} N·m/° (×{f1(ty['burulma_roll_orani'], 2)} roll)", "Tüm yük durumları ✓"],
        ["Şase dayanım (1g/3g/fren/viraj/700 N)", f"SF {f1(ty['SF_1g'], 2)} / {f1(ty['SF_3g'], 2)} / {f1(ty['SF_fren'], 2)} / {f1(ty['SF_viraj'], 2)} / {f1(ty['SF_700N_min'], 2)}", "✓ (3g çukur ve 26d köşebentle ↑)"],
        ["Süspansiyon", "Çift salıncak, 250 / 350 lb/in, 2,18 / 2,31 Hz, RC 49 mm", "✓"],
        ["Teker / göbek (Rev B)", "Michelin 95/80 R16, CNC kollu merkez, DAC35720033", "En küçük garanti akmayla SF ≥ 2,2 (4 parça × 2–3 yük) ✓"],
        ["Tahrik", f"48 V 1000 W diferansiyelli motor; mil zinciri SF {f1(AM2['SF_akma_kayma_siniri'], 2)} (kayma sınırında)", "Motor ölçüleri bekleniyor ⚠"],
        ["Kabin", "Kapı tabandan çatıya (≈970×920), kask–çatı 131 mm", "26b, 46d ✓"],
        ["Simülasyon (MuJoCo)", f"Ön aks %{ST[[k for k in ST if k.startswith('1_on_aks')][0]]}, R10 m → {ST[[k for k in ST if k.startswith('3_donus')][0]]} m", "URDF/MJCF kontrolleri temiz ✓"]]
E += [tablo(ozet, [50 * mm, 72 * mm, 52 * mm]), Spacer(1, 4 * mm)]
E += [H2("Bu turda kararlaştırılan ve düzeltilenler")] + B([
    "<b>B paketi gerekli:</b> kapı için D6 yan eşiği kaldırılınca temel şasenin burulması 385 N·m/°'ye düştü (×2,1 roll). B paketiyle 591 N·m/°.",
    "<b>Kask–çatı kontrolü düzeltildi:</b> önceki tarama yalnız borulara bakıyordu. Ekibin sürücü modeliyle kask çatının 131 mm altında.",
    "<b>Tahrik detaylandırıldı:</b> gerçek mafsal boylarıyla mil zinciri, motor yuvası FEA, imalat resimleri ve DXF. Mil zinciri 6,4 kg (önceki tahmin 1,8 kg).",
    "<b>Oturma basıncı:</b> kontur koltuk önerildi (tepe ≈5 kPa); düz koltuk oturma kemiklerine 50 kPa verir.",
    "<b>Montaj temizlendi:</b> 400 hacim çakışması → 0 (balık ağzı boru kesimleri, gerçek jant/lastik kesiti, çatallar, delikler). Amortisör alt gözü bacağın içindeydi: y 30→41, yaylar 250/350 lb/in.",
    "<b>Malzemeler netleşti:</b> her parça için standart, temper, yarı mamul, ısıl işlem ve yüzey (Malzeme_Sartnamesi.pdf). Göbek CNC paketi hazır (segman, KM6 somun, kama/pim tork yolu eklendi).",
    "<b>Rev B — süspansiyon bağlantıları:</b> salıncak iç mafsallarının şase kulakları hiç çizilmemişti (16 yuva boşluktaydı). Çift kesmeli 5 mm 6061 kulaklar, 36 mm mafsal yuvaları, ara burçlar ve M10 cıvata takımları eklendi; ±8° salınımda temas yok.",
    "<b>Rev B — coilover:</b> yay tüpü gövdeye bağlı değildi. Gerçek helis yay, ön yük somunu ve alt tabla; üst braket kutu kesitli çatal, alt bağlantı taban plakası + iki kulak.",
    "<b>Rev B — göbek FEA yeniden koşuldu:</b> arka flanş (hiç çözülmemişti) SF 1,86 çıktı → flanş 7→9 mm, R6, arka kamalı delik yalnız iç uçta (rulman bölgesinde cidar 3,5→6,25 mm). Arka porya SF 1,92 → kol kesiti 16×24→16×28. Sonuç: tüm göbek parçaları SF ≥ 2,2.",
    "<b>Rev B — motor/diferansiyel</b> döküm gövde, ayrım flanşı, tapalar ve flanşlı motorla detaylandı (satıcı ölçüleri korunarak). STEP renksiz ve alt sistem ağacında.",
    "<b>Rev B — arka toe kolu:</b> iç ucu boşta bitiyordu. Rot başı gözü + D5 borusuna kaynaklı çift kesmeli kulak + M10 cıvata eklendi.",
    "<b>Rev B — çekme kancası (Madde 46j):</b> önde zorunlu; araç ağırlığını taşımalı, ağız ≥30 mm, rijitse gövdenin altında. 10 mm 6061 göz plakası (Ø35), burun B001/D14 altına kaynaklı, iki takviye; 2,9 kN'da SF 8,9, yerden 134 mm. Arka çeki noktası kuralda istenmiyor.",
    "<b>Rev C — ön darbe emici kaldırıldı:</b> kural ayrı bir emici istemiyor (26a); burun kafesi ayağa kadar 560 mm ezilme payı veriyor. Çekme kancası rijit kaldı (muayenede ağız ve dayanım net, aşınmaz).",
    "<b>Rev C — boşta parça taraması:</b> her parçanın en az bir komşusuna ≤0,6 mm olduğu otomatik denetlendi (src/baglanti_denetim.py). Bulunan ve düzeltilenler: direksiyon kolonu (kardan + pinyon + kolon yatağı + simit göbeği), kremayer (2 ayak), teker rulmanı (DAC35720033 modellendi), jant–kollu merkez M6 vidaları, kardan körükleri (göbeğe kelepçeli), mil muhafazası (asma plakasına).",
    "<b>Rev C — 5 noktalı kemer:</b> omuz kayışları D8 borusuna sarmalı, bel kayışları taban X borularına, bacak arası D11 rayına; bölme sacında kayış yarıkları (Madde 29).",
    "<b>Rev C — direksiyon × süspansiyon:</b> kremayer −48/0/+48 mm × yaylanma −25/0/+20 mm (9 durum): lastik–salıncak/rot/coilover/şase en küçük açıklık 32,9 mm (lastik–üst salıncak, tam kilitte); bump steer 0,002° (pratikte sıfır); tam kilitte iç 23,3° / dış 20,7°, kamber −2,8…+1,6°. Dönüş animasyonu: export/donus_animasyonu.glb.",
    "<b>Rev C — RViz/MuJoCo sürüş:</b> sim/ros2/vaccino_description (ROS 2 paketi: URDF, meshler, surus.launch.py, cmd_vel modu) ve sim/mujoco_surus.py; aynı tur iki ortamda tutarlı (v_max 26–27 km/sa).",
    "<b>Rev C — kapılar çizimden çıkarıldı</b> (montaj sadeleşti; kapı modeli kapi.py'de duruyor). STEP seti: 01_sase, 02_ciplak_arac (+ 02b sürücülü); 03 kabuk ve 04 tam araç kabukla gelecek."])
E.append(PageBreak())
E += [H2("Mekanik montaj (Rev B, 0 çakışma, 258 parça)"),
      resim("rapor/sunum/arac_iso.png", 170, "Şekil 0a — Mekanik montaj; tonlar malzemeye göre (açık: alüminyum, koyu: çelik).", 108),
      resim("rapor/sunum/arac_surucu_yan.png", 170, "Şekil 0b — Yan görünüş, ADC sürücü modeliyle.", 100), PageBreak(),
      resim("rapor/sunum/arka_aks.png", 170, "Şekil 0c — Arka aks: motor/diferansiyel, asma plakaları, aks milleri, coilover ve şase kulakları.", 110), PageBreak()]

# ---------- 1 şase
E += [H1("1. Şase"), P("Ø30×2 mm yuvarlak boru, EN AW-6061-T6. Kaynaklı bölgede akma 103 MPa (Aluminum Design Manual, Ftyw) alındı. "
      "Koordinatlar: X geri (0 = burun), Y yukarı (0 = taban borusu ekseni, zemin −159), Z sola. Şase kiriş FEM'i numpy ile yazıldı ve PyNite ile "
      "bağımsız doğrulandı (fark 1e-11 mm). Kritik 6 borulu düğüm ayrıca katı FEA ile çözüldü."),
      resim("out/montaj/sase_v32_iso.png", 150, "Şekil 1 — Şase v3.2 B paketi. Gri: Fusion çiziminden kalan; turuncu/kırmızı: v3 eklemeleri; mavi: koltuk rayları; yeşil: B paketi.", 85)]
E += [H2("Konfigürasyonlar (v3.2)")]
tm = KF["Temel"]
E += [tablo([["Ölçüt", "TEMEL", "B PAKETİ"],
             ["Kütle (borular)", f"{f1(tm['kutle_kg'])} kg", f"{f1(ty['kutle_kg'])} kg"],
             ["Burulma rijitliği", f"{tm['burulma_Nm_derece']} N·m/° (×{f1(tm['burulma_roll_orani'], 2)})", f"<b>{ty['burulma_Nm_derece']} N·m/° (×{f1(ty['burulma_roll_orani'], 2)})</b>"],
             ["Eğilme (koltuk)", f"{tm['egilme_N_mm']} N/mm", f"{ty['egilme_N_mm']} N/mm"],
             ["SF 1g / 3g çukur", f"{f1(tm['SF_1g'], 2)} / {f1(tm['SF_3g'], 2)}", f"{f1(ty['SF_1g'], 2)} / {f1(ty['SF_3g'], 2)}"],
             ["SF fren 0,8g / viraj 0,8g", f"{f1(tm['SF_fren'], 2)} / {f1(tm['SF_viraj'], 2)}", f"{f1(ty['SF_fren'], 2)} / {f1(ty['SF_viraj'], 2)}"],
             ["Madde 26d 700 N (en düşük)", f"{f1(tm['SF_700N_min'], 2)}", f"{f1(ty['SF_700N_min'], 2)} (köşebentle ≥1,5)"],
             ["Çeki kancası (46j)", f"{f1(tm['cekme_SF'], 2)}", f"{f1(ty['cekme_SF'], 2)}"]], [55 * mm, 58 * mm, 61 * mm], vurgu=(2,)),
      P("Yayların roll rijitliği " + str(KF["K_roll_yaylar_Nm_derece"]) + " N·m/°. Şasenin bunun en az 3 katı olması önerilir; "
        "B paketi bunu sağlıyor, temel şase sağlamıyor. <b>Öneri: B paketi.</b>", "body")]
E += [H2("Kapı açıklığı: D6 → D16 (8 seçenek aynı FEM ile)")]
satir = [["Seçenek", "Kütle farkı", "Burulma (×roll)", "3g SF", "26d SF"]]
for k, v in KV.items():
    satir.append([k, f"{f1(v['kutle_fark_kg'], 2)} kg", f"{v['burulma']} (×{f1(v['roll_orani'], 2)})", f1(v['SF_3g'], 2), f1(v['SF_26d'], 2)])
E += [tablo(satir, [70 * mm, 22 * mm, 32 * mm, 22 * mm, 22 * mm], vurgu=(7,)),
      P("Seçilen <b>V6</b>: D6 eşiği ve V çaprazı kaldırıldı; ayak bölmesi yan paneline (838,0,±313)→(960,453,±422) çapraz eklendi. "
        "Alçak eşikler (V2–V4) 3g çukurda SF<1 verdiği için elendi. Kapı ön dikmeye (x=1150, düz ve düşey) iki menteşeyle bağlanır; 0–90° açılmada boruya değmez.")]
E += [H2("Şartname uyumu (seçme maddeler)")]
E += [tablo([["Madde", "Şart", "Durum"],
             ["26a", "Ön/yan çarpma, devrilme koruması", "✓/◐ burun kafesi, halkalar, çatı; kapıya yan darbe kirişi önerilir"],
             ["26b", "Kask çevresinde ≥50 mm", f"✓ boru {f1(SB['adc']['kask_boru_mm'][0])} · çatı {f1(SB['adc']['kask_cati_mm'])} · bölme {f1(SB['adc']['kask_bolme_mm'])} mm"],
             ["26d", "700 N, kalıcı şekil değişimi yok", f"✓ en düşük SF {f1(ty['SF_700N_min'], 2)}"],
             ["29", "5 noktalı kemer, omuz bağlantısı omuz altında, 200 N", "✓ D8 y=550; omuz üstü y≈580"],
             ["45a–h", "Boyutlar, iz, dingil, yer yüksekliği, kütle", "✓ (gövde boyutları gövde tasarımında korunmalı)"],
             ["46d", "İki kapı, ≥500×800 şablon", "✓ ≈970×920"],
             ["46h", "Bagaj 500×400×200 (Mileage)", "✓ kuyrukta"],
             ["47", "Dönüş yarıçapı ≤6 m", f"✓ dış teker ≈{f1(AP['direksiyon']['en_kucuk_donus_yaricapi_dis_teker_m'], 2)} m"],
             ["57", "Batarya bölme arkasında, çelik tepsi", "✓"]], [16 * mm, 62 * mm, 96 * mm]), PageBreak()]

# ---------- 2 süspansiyon
k_on, k_ar = SK["on"]["kingpin"], SK["arka"]["kingpin"]
E += [H1("2. Süspansiyon ve direksiyon"),
      P("Dört köşe çift salıncak; ön direksiyonlu, arka toe kolu ile sabit. Pivotlar şase borusunun 32 mm dışında (z=±282). "
        "Kinematik 3B olarak çözüldü (salıncak dönüşleri, king-pin, rot boyu sabit)."),
      tablo([["", "Ön", "Arka"],
             ["King-pin eğimi / kaster", f"{f1(k_on['KPI'], 2)}° / {f1(k_on['kaster'], 1)}°", f"{f1(k_ar['KPI'], 2)}° / {f1(k_ar['kaster'], 1)}°"],
             ["Ovalama yarıçapı / mekanik iz", f"{f1(k_on['scrub_mm'])} / {f1(k_on['mekanik_iz_mm'])} mm", f"{f1(k_ar['scrub_mm'])} / {f1(k_ar['mekanik_iz_mm'])} mm"],
             ["Salıncak boyları alt / üst", f"{SK['on']['salincak_boy']['alt']:.0f} / {SK['on']['salincak_boy']['ust']:.0f} mm", f"{SK['arka']['salincak_boy']['alt']:.0f} / {SK['arka']['salincak_boy']['ust']:.0f} mm"],
             ["Tümsek direksiyonu (maks)", f"{SK['on']['bump_steer_maks_derece']:.4f}°", f"{SK['arka']['bump_steer_maks_derece']:.4f}°"],
             ["Hareket oranı (statik)", f1(SK["on"]["MR"]["0"], 3), f1(SK["arka"]["MR"]["0"], 3)],
             ["Yay / frekans", "250 lb/in · 2,18 Hz", "350 lb/in · 2,31 Hz"],
             ["Coilover", "DNM Burner RCP2S 190×51", "DNM Burner RCP2S 190×51"],
             ["Mafsallar", "SKF GE 10 E (salıncak), SIKAC 10 M (rot)", "aynı (toe kolu)"],
             ["Salıncak boruları", "alt Ø25×2,5 + Ø20×2 ara bağ; üst Ø20×2 (E355+N)", "aynı"]], [50 * mm, 62 * mm, 62 * mm]),
      Spacer(1, 3 * mm), resim(FIG / "kinematik.png", 170, "Şekil 2 — Kamber ve roll merkezinin teker hareketiyle değişimi (src/suspansiyon_tasarim.py).", 70),
      P("Ackermann: tam kilitte iç teker 24,3°, dış 21,6° (stoper 24,5°). Direksiyon kolonu simitten (1268, 525) tek kardan mafsala (420, 124) düz iner; "
        "mafsal açısı ≈6°, enine borulardan ≥64 mm uzakta. Salıncak SF 2,01 (3g çukur), salıncak–şase boşluğu ≥28 mm. Amortisör alt gözü bacak üstünde 26 mm kulakçıkta (y=41; hareket oranı 0,44/0,43)."),
      resim("out/montaj/baglanti_semasi.png", 165, "Şekil 3 — Teker / göbek / salıncak bağlantı noktaları (numaralı şema).", 120), PageBreak()]

# ---------- 3 göbek
E += [H1("3. Teker, göbek ve fren"),
      P("Lastik Michelin 95/80 R16 (Ø558, 500 kPa, Crr 1,3 kg/t); Anlas moped lastikleri ≥80 mm genişlik kuralını karşılamadığı için elendi. "
        "16×2,15 Al jant, CNC 7075-T6 kollu merkez (5 kol). Telli teker Ackermann'ı %61'den %0–11'e düşürdüğü için reddedildi."),
      tablo([["Parça", "Malzeme / imalat", "Kritik durum", "Sonuç"],
             ["Porya ön / arka", "7075-T651 (120 / 90 mm), 5 eksen", "viraj (arka ×1,35)", "126 / 175 MPa → SF 2,86 / 2,23"],
             ["Göbek flanşı ön / arka", "42CrMo4 +QT Ø105, torna", "viraj (arka ×1,35)", "155 / 199 MPa → SF 3,56 / 2,77"],
             ["Arka flanş rulman omzu", "kötümser mesnet modeli", "viraj ×1,35", "283 MPa → sertifika Rp ≥ 650 iste (SF 2,3)"],
             ["Kollu merkez", "7075-T651 65 mm, 3 eksen", "viraj (kol altta)", "94 MPa → SF 4,46"],
             ["Rulman", "DAC35720033 çift sıra eğik bilyeli", "—", "porya yuvası Ø72"],
             ["Fren", "Ø160×3,5 disk, kaliper zarfı", "—", "ürün seçimi açık ⚠"]], [33 * mm, 50 * mm, 45 * mm, 46 * mm]),
      P("SF, ham parçanın standart EN KÜÇÜK akma değerine göre (Rev B FEA, out/fea_v3_ozet.json). Köşe başına yaysız kütle ≈7,2–7,35 kg.", "small"),
      resim("rapor/sunum/on_kose.png", 165, "Şekil 4 — Ön köşe (Rev B): şase kulakları, coilover, porya, göbek, kollu merkez.", 106), PageBreak()]

# ---------- 4 tahrik
g = AM2["gerilmeler_MPa"]; kb = AM2["kama_yuzey_basinci_MPa"]
E += [H1("4. Tahrik"),
      P("Motor: 48 V / 1000 W / 450 dev/dk (etiket), fırçasız, diferansiyelli birim, 7,5 kg [Beyan]. Datasheet bulunamadı; 450 dev/dk çıkış devri kabul edildi "
        "(46,5 km/sa @ R 0,274 m). Nominal çıkış torku 21,2 N·m; tepe 64 N·m [VARSAYIM]. Diferansiyel aracın ortasında, çıkışı arka aksla eş eksenli "
        "(x=2475, y=115); motor sağda, aksın önünde."),
      H2("Mil zinciri"),
      P("Diferansiyel → iç saplama (orijinal mil) → iç kardan (DIN 808 tipi iğne yataklı, delik 20) → kayar kamalı ara mil (6×16×20) ⇄ kovan → "
        "dış kardan → dış saplama (6×23×28 + M20×1,5) → göbek flanşı. Malzeme 42CrMo4 +QT."),
      tablo([["Kontrol", "Değer"],
             ["Mafsal merkezleri (z) / arası", f"±{AM2['yerlesim']['ic_mafsal_z']:.0f} / ±{AM2['yerlesim']['dis_mafsal_z']:.0f} mm · {AM2['yerlesim']['mafsal_merkezleri_arasi_mm']:.0f} mm"],
             ["En büyük mafsal açısı / dalma", f"{f1(AM2['maks_aci_derece'], 2)}° / {f1(AM2['dalma_araligi_mm'][0], 2)}…+{f1(AM2['dalma_araligi_mm'][1], 2)} mm"],
             ["Teker kayma sınırı torku", f"{f1(AM2['tork']['kayma_siniri_teker_Nm'])} N·m/teker"],
             ["Ara mil kama kökü, kayma sınırında", f"{f1(g['ara mil kama kökü Ø16 (6×16×20), kayma sınırında'])} MPa → SF {f1(AM2['SF_akma_kayma_siniri'], 2)}"],
             ["Aynı yer, motor tepe torkunda", f"{f1(g['ara mil kama kökü Ø16, motor tepe torkunda'])} MPa → yorulma SF ≈3,4"],
             ["Kayar kama yüzey basıncı (tepe / kayma)", f"{f1(kb['kayar kama, motor tepe torkunda (kayarken sınır ≈20)'])} / {f1(kb['kayar kama 6×16×20, temas 60 mm, kayma sınırında'])} MPa"],
             ["Kritik devir", f"{AM2['kritik_devir_rpm']} dev/dk (çalışma 450)"]], [80 * mm, 94 * mm]),
      H2("Motor yuvası"),
      P("İki 6 mm 6061-T6 asma plaka diferansiyelin yan yüzlerine 4×M8 (PCD 62 [VARSAYIM]) ile cıvatalanır ve arka çember enine borularına kaynaklı "
        "kulaklara asılır. Sağ plakada motor için R68,5 oyuk var. Motorun dış ucu bant kelepçe + askı ile ön enine boruya bağlanır."),
      tablo([["FEA / kontrol", "Sonuç"],
             ["Sağ plaka, motor tepe ×1,5 (96 N·m) + 3g + 0,8g yanal", "87 MPa → SF 3,17 (sehim 0,46 mm)"],
             ["Sağ plaka, teker kayma sınırı (298 N·m, bilgi)", "227 MPa → SF 1,22 (daha güçlü motorda 8 mm)"],
             ["Enine borular (şase FEM), tepe yük", f"en düşük SF {min(v['SF_min'] for k, v in TSK.items() if k.startswith('tepe'))}"],
             ["Enine borular, kayma sınırı (bilgi)", f"en düşük SF {min(v['SF_min'] for k, v in TSK.items() if k.startswith('kayma'))}"],
             ["Kütle: yuva+muhafaza+kablo / mil zinciri (2 taraf)", f"{f1(TKU['yuva_muhafaza_kablo_kg'], 2)} / {f1(TKU['mil_zinciri_iki_taraf_kg'], 2)} kg"]], [100 * mm, 74 * mm]),
      resim("out/montaj/tahrik_detay_-60_25.png", 140, "Şekil 5 — Tahrik detayı: diferansiyelli motor, asma plakalar, kulaklar, mil zinciri, muhafazalar, faz/akü kabloları.", 80),
      P("İmalat: <i>cizim/tahrik_parcalari.pdf</i> (P1 sol/sağ plaka, P4, P6, P7, P8), lazer kesim DXF'leri <i>cizim/asma_plaka_sol.dxf</i>, "
        "<i>cizim/asma_plaka_sag.dxf</i>. Mil zinciri ≈1,3 kg hafifletilebilir (boşaltma, Al kovan, d16 mafsal)."), PageBreak()]

# ---------- 5 kabin
o = OB["A_kontur_koltuk_1g"]; ob = OB["B_duz_kabuk_12derece_doku_kopuk_40mm_1g"]; kb_ = OB["koltuk_baglantilarina_dusey_N"]
E += [H1("5. Kabin, sürücü ve oturma"),
      P("Ekibin 174 cm Blender sürücü modeli (ADC: eller kucakta; Mileage: eller simitte) araca yerleştirildi. Sırt ≈42° yatık, bacaklar uzanık. "
        "Simit (Ø320) Mileage modelinin ellerine, pedal kutusu sağ ayağın önüne taşındı; koltuk vücut zarfından çıkarılan kontur kabuk."),
      resim("out/montaj/kabin_mileage_yan.png", 165, "Şekil 6 — Kabin, Mileage duruşu (kapılar gizli).", 82),
      tablo([["Boşluk", "ADC", "Mileage"],
             ["Kask → boru / çatı / bölme (≥50)", f"{f1(SB['adc']['kask_boru_mm'][0])} / {f1(SB['adc']['kask_cati_mm'])} / {f1(SB['adc']['kask_bolme_mm'])} mm",
              f"{f1(SB['mileage']['kask_boru_mm'][0])} / {f1(SB['mileage']['kask_cati_mm'])} / {f1(SB['mileage']['kask_bolme_mm'])} mm"],
             ["Vücut → en yakın boru", f"{f1(SB['adc']['vucut_boru_mm'][0])} mm (topuk)", f"{f1(SB['mileage']['vucut_boru_mm'][0])} mm"],
             ["Kolon → vücut / pedal → ayak", f"{f1(SB['adc']['direksiyon_kolonu_mm'])} / {f1(SB['adc']['pedal_kutusu_mm'])} mm", f"{f1(SB['mileage']['direksiyon_kolonu_mm'])} / {f1(SB['mileage']['pedal_kutusu_mm'])} mm"]],
            [64 * mm, 55 * mm, 55 * mm]),
      H2("Oturma basıncı (70 kg, 1 g)"),
      P("İki rijit gövde (gövde+baş+kollar 47 kg, bacaklar 23 kg), kalçada serbest mafsal; temas yalnız basınç taşıyan yaylı zemin. "
        "İki ayrı çözücü aynı sonucu verdi; denge hatası 0 N."),
      tablo([["Bölge", "Kontur koltuk: düşey N (pay)", "tepe kPa", "Düz kabuk: düşey N (pay)", "tepe kPa"]] +
            [[ad, f"{f1(o[k]['dusey_N'])} (%{f1(o[k]['agirlik_yuzde'])})", f1(o[k]["tepe_kPa"]), f"{f1(ob[k]['dusey_N'])} (%{f1(ob[k]['agirlik_yuzde'])})", f1(ob[k]["tepe_kPa"])]
             for k, ad in (("oturak_kalca", "Oturma kemikleri"), ("oturak_uyluk", "Uyluk altı"), ("sirtlik", "Sırtlık"), ("topuklar", "Topuklar"))],
            [38 * mm, 42 * mm, 18 * mm, 42 * mm, 18 * mm]),
      P(f"Koltuk bağlantılarına 1 g'de <b>{f1(kb_['A_1g'], 0)} N</b>, 3 g çukurda <b>{f1(kb_['A_3g_cukur'], 0)} N</b> (şase hesabında 850 N alınmıştı: güvenli taraf). "
        "<b>Öneri: kontur koltuk</b> (vakum torbasında kalıp). Düz oturakta en az 10–12° ön eğim ve kemer şart; aksi halde yatık sürücü öne kayar."),
      resim("out/oturma_basinci_adc.png", 160, "Şekil 7 — Basınç haritası: üstte kontur koltuk, altta düz kabuk.", 95),
      H2("Elektronik"),
      P("SEM-G4 motor sürücü kartı (140×100) 150×110×40 kutuda, bölme sacının arka yüzünde, sağ yarıda: faz kabloları motora ≈0,25 m, "
        "akü ≈0,6 m; sinyal kabloları ayrı rakordan kabine. Modül 0,37 kg."), PageBreak()]

# ---------- 6 kütle
E += [H1("6. Kütle ve ağırlık dağılımı"),
      P("Her kalem CAD hacminden ya da ölçüm/beyandan; tahmin olanlar işaretli. Kaynak: <i>out/kutle_tablosu.json</i> (src/ic_donanim.py)."),
      resim(FIG / "kutle_gruplar.png", 170, "Şekil 8 — Kütle dağılımı (gruplar).", 85),
      resim(FIG / "kose_yukleri.png", 170, "Şekil 9 — Aks ve köşe yükleri, ağırlık merkezi.", 80)]
I_ = np.array(AP["kutle"]["I_AM_kgm2"])
E += [tablo([["Büyüklük", "Değer"],
             ["Toplam / sürücüsüz", f"{f1(T_['kg'])} / {f1(T_['surucusuz_kg'])} kg"],
             ["Ön aks / arka aks", f"{f1(on)} kg / {f1(arka)} kg"],
             ["Köşeler (ön sol, ön sağ, arka sol, arka sağ)", " · ".join(f"{f1(v)}" for v in kose.values()) + " kg"],
             ["AM (şase koordinatı)", f"x {f1(xcg, 0)}, y {f1(ycg, 0)}, z {f1(zcg, 1)} mm · yerden {f1(T_['AM_zeminden_mm'], 0)} mm"],
             ["Yaylanan / yaysız", f"{f1(KT['yaylanan']['kg'])} / {f1(KT['yaysiz_toplam_kg'])} kg"],
             ["Eylemsizlik (AM, ROS ekseni) Ixx / Iyy / Izz", f"{f1(I_[0, 0], 1)} / {f1(I_[1, 1], 1)} / {f1(I_[2, 2], 1)} kg·m²"]], [80 * mm, 94 * mm])]
E += [H2("Kalem listesi")]
rows = [["Kalem", "kg", "AM x / y / z (mm)", "Kaynak"]]
for k in sorted(KT["kalemler"], key=lambda r: -r["kg"]):
    rows.append([k["ad"].replace("_", " "), f1(k["kg"], 2), " / ".join(f"{(v if abs(v) >= 0.5 else 0.0):.0f}" for v in k["AM_mm"]), k["kaynak"]])
E += [tablo(rows, [72 * mm, 14 * mm, 40 * mm, 48 * mm]), PageBreak()]

# ---------- 7 animasyon ve simülasyon
st = {k.split(" ")[0]: v for k, v in ST.items()}
E += [H1("7. Animasyon ve simülasyon"),
      P("Alt takım animasyonu (export/alt_takim_animasyonu.glb, 14 sn): tümsek +20 / boşalma −25 mm, ±20 mm yalpa, tam sol/sağ kilit, dönen tekerler ve "
        "aks milleri. Pozlar kinematik çözücüden; bağlı parçaların ortak noktaları her karede <0,05 mm (aks dış ucunda 1,6 mm = kayar kama dalması). "
        "Tümsek, boşalma ve tam kilit pozlarında hareketli parça şaseye çarpmıyor."),
      resim("out/montaj/anim_tam_kilit_ust.png", 150, "Şekil 10 — Animasyondan tam kilit karesi (üstten).", 70),
      P("Yazılım ekibi için <i>sim/</i>: URDF (ROS 2/Gazebo), MJCF (MuJoCo: yay/sönüm, açık diferansiyel, direksiyon ve fren aktüatörleri, IMU), "
        "<i>arac_parametreleri.json</i>. Süspansiyon düşey kayar mafsal, direksiyon düşey eksen olarak basitleştirildi; Ackermann kontrolcüde."),
      tablo([["MuJoCo testi", "Sonuç"],
             ["Statik oturma (süspansiyon)", "0 ± 0,1 mm"],
             ["Ön aks payı", f"%{st['1_on_aks_yuzde']} (kütle tablosuyla aynı)"],
             ["Tam tork, ilk saniye ivme", f"{f1(st['2_ilk_saniye_ivme_m_s2'], 2)} m/s²"],
             ["20 km/sa, Ackermann R=10 m", f"{f1(st['3_donus_yaricapi_m'], 2)} m · yalpa {f1(st['3_govde_yalpa_derece'], 2)}° @ {f1(st['3_yanal_ivme_g'], 2)} g"],
             ["30 km/sa'dan fren", f"{f1(st['4_ortalama_yavaslama_g'], 2)} g"]], [80 * mm, 94 * mm]),
      P("<b>RViz / ROS 2 sürüş (Rev C):</b> sim/ros2/vaccino_description paketi — surus.launch.py ile araç odom çerçevesinde hazır turu sürer (kalkış, 25 km/sa, viraj, keskin dönüş, fren); tekerler döner, ön tekerler Ackermann ile döner, süspansiyon ivmeyle çalışır; mod:=cmd_vel ile teleop. Aynı tur MuJoCo'da sim/mujoco_surus.py ile gerçek dinamikle koşar (v_max 26,8 km/sa, sonunda durur)."),
      resim("out/montaj/sim_urdf.png", 110, "Şekil 11 — Simülasyon URDF'i (direksiyon 20°, arka sol süspansiyon basmada).", 70), PageBreak()]

# ---------- 8 açık konular
E += [H1("8. Açık konular ve sonraki adımlar"), H2("Ekipten beklenen ölçü ve kararlar")] + B([
    "Diferansiyel: yan yüz 4 deliğin dişi ve PCD'si (M8 / PCD 62 varsayım), motor ekseninin aksa göre konumu, yan dişli kama diş sayısı, boşta devir testi.",
    "B paketi kararı (bu raporun önerisi: gerekli).",
    "Koltuk tipi (öneri: kontur), kardan mafsal ve kayar kama tedarikçisi (katalog tork ≥150 N·m statik).",
    "Lastik viraj rijitliği (Michelin verisi) — simülasyon için.",
    "Gerçek tartı: parça parça kütleler (tablodaki tahminler)."]) + [H2("Detaylandırma sırası")] + B([
    "Fren sistemi: kaliper seçimi, çift devreli ana silindir, pedal kutusu, park freni, hat güzergâhı, fren dengesi hesabı.",
    "Direksiyon: kremayer ürünü, kolon yatak braketi, stoperler, simit çabuk sökme.",
    "Şase bağlantı detayları: salıncak kulakları ve burçlar, köşebentler (6 borulu düğüm, çatı düğümleri), topuk plakası, kapı darbe kirişi.",
    "Gövde: dış kabuk tasarımı (kütle şu an 20 kg tahmin), aerodinamik (CdA), ışıklar/silecek.",
    "İmalat resimleri: porya, göbek flanşı, kollu merkez, salıncaklar, şase kesim listesi ve kaynak fikstürü."]) + [
    H2("Dosyalar"), P("Raporlar: RAPOR_sase_analiz.md, RAPOR_sase_konfigurasyon.md, RAPOR_suspansiyon.md, RAPOR_gobek.md, RAPOR_tahrik.md, "
                     "RAPOR_v32_kapi_ic_sim.md, RAPOR_surucu_oturma.md. CAD/STEP: export/ (sase_v32_B_PAKETI.step, arac_tam_surucusuz.step, tahrik_detay_v2.step …). "
                     "İmalat: cizim/. Simülasyon: sim/vaccino_sim.zip.", "small")]
doc.multiBuild(E)
print("yazıldı:", OUT / "Vaccino_Mekanik_Rapor.pdf")
