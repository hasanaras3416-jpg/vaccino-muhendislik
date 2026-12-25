"""VACCİNO V12 toplu çizim paketi (16 Ara 2026): kapak + içindekiler + V12 için geçerli tüm paftalar tek PDF'te.
Çalıştır: python3 araclar/v12_cizim_paketi.py  →  cizim/VACCINO_V12_Cizim_Paketi.pdf"""
import io
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent.parent
C = ROOT / "rapor/plan/cizim"
LISTE = [  # (dosya, no, ad, rev, durum)
    (C / "VCN-v12-000_genel.pdf", "VCN-v12-000", "Genel görünüş (kabuksuz), A3 1:15", "A", "V12 CAD'inden"),
    (C / "VCN-v8-100_sase.pdf", "VCN-v8-100", "Kaynaklı şase v4 + 46h sökülebilir boru (3 sayfa)", "B", "Değişmedi, geçerli"),
    (C / "VCN-v11-210_alt_salincak_on_sol.pdf", "VCN-v11-210", "Ön sol alt salıncak Ø25×3,5", "D", "23 Ara: GE 10 E iç pivot, kulak plakası 100 + yarım kovan"),
    (C / "VCN-v11-220_ust_salincak_on_sol.pdf", "VCN-v11-220", "Ön sol üst salıncak Ø20×2", "C", "23 Ara: GE 10 E iç pivot"),
    (C / "VCN-v12-230_alt_salincak_arka_sol.pdf", "VCN-v12-230", "Arka sol alt salıncak Ø25×3,5 (t4 takviye)", "B", "25 Ara: FEA SF 2,8 takviyesi"),
    (C / "VCN-v12-240_ust_salincak_arka_sol.pdf", "VCN-v12-240", "Arka sol üst salıncak Ø20×2", "A", "23 Ara: yeni pafta"),
    (C / "VCN-v12-470_ic_pivot_GE10E.pdf", "VCN-v12-470", "Salıncak iç pivotu (GE 10 E, 16 adet)", "B", "23 Ara: yeni pafta"),
    (C / "VCN-v11-410_rot_ic_adaptor.pdf", "VCN-v11-410", "Rot iç uç adaptörü 1/4-28 / M10 SOL", "A", "QA1 GMR4T ile uyumlu"),
    (C / "VCN-v11-420_rot_cubugu.pdf", "VCN-v11-420", "Ön rot çubuğu Ø14 (boy pim–göze göre)", "C", "V12: boy 271,8"),
    (C / "VCN-v12-430_kremayer_braketi.pdf", "VCN-v12-430", "Kremayer braketi sol (sağ ayna)", "A", "V12: yeni pafta"),
    (C / "VCN-v12-440_mc2_besik_braketi.pdf", "VCN-v12-440", "MC2 ünitesi taban plakası (enine)", "B", "19 Ara: enine yerleşim"),
    (C / "VCN-v12-445_mc2_aktuator_unitesi.pdf", "VCN-v12-445", "MC2 aktüatör ünitesi (montaj, satın alma)", "B", "19 Ara: yeni"),
    (C / "VCN-v12-445_mc2_aktuator_parcalari.pdf", "VCN-v12-445-A1…A5", "MC2 aktüatör kap parçaları", "B", "19 Ara: yeni"),
    (C / "VCN-v12-450_kemer_kulagi_bel_sol.pdf", "VCN-v12-450", "Kemer kulağı bel sol (sağ ayna)", "A", "Yeni pafta (A2)"),
    (C / "VCN-v12-451_kemer_kulagi_bacak.pdf", "VCN-v12-451", "Kemer kulağı bacak arası", "A", "Yeni pafta (A2)"),
    (C / "VCN-v12-460_rot_ara_burcu.pdf", "VCN-v12-460", "Rot başı konik ara burcu", "A", "Yeni pafta (B1)"),
    (C / "VCN-v12-500_arka_tahrik_montaji.pdf", "VCN-v12-500", "Arka tahrik montajı (balonlu, parça listeli)", "A", "Yeni pafta (19 Ara)"),
    (C / "VCN-v12-505_kardan_mafsal.pdf", "VCN-v12-505", "Kardan mafsal DIN 808 iğneli 20/42/82", "A", "Yeni pafta, satın alma"),
    (ROOT / "cizim/tahrik_parcalari.pdf", "VAC-TAH-P1/P4–P8", "Tahrik parçaları: asma plakaları, saplamalar, ara mil, kovan", "C", "19 Ara: mafsal 20/42/82"),
    (ROOT / "cizim/gobek_cnc_parcalari.pdf", "VAC-GBK-*", "Göbek CNC: porya ön G / arka E, disk taşıyıcı C, göbek, jant merkezi", "—", "V12: porya ön Rev G"),
]
ACIK = ["Koltuk kesinleşmedi (kemer kulakları konumu koltukla teyit)", "Motor delik çemberi (PCD) ölçülmedi: asma plakası delikleri [VARSAYIM] PCD 62",
        "MC2 aktüatörü: SFU1605 + BK12 + 57BLDC ölçüleri ürünle teyit (organizatör sorusu taslak)", "DNM göz genişliği, M10 redüksiyon burcu (yay 550 lb/in, dört köşe)",
        "SIKAC 10 M 13° eğim ve dış uç payı 23 mm [VARSAYIM]", "Kaz gövde çapı Ø38 ve trunyon konumu ürünle teyit"]

def kapak(sayfalar):
    fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.axis("off")
    ax.add_patch(plt.Rectangle((10, 10), 400, 277, fill=False, lw=1.2))
    ax.text(24, 262, "VACCİNO V12 — TEKNİK RESİM PAKETİ", fontsize=22, fontweight="bold")
    ax.text(24, 250, "OİB VACCİNO · 16.12.2026 · Shell Eco-marathon 2027 Urban Concept / TEKNOFEST Robotaksi 2027", fontsize=10)
    ax.text(24, 241, "Tek gerçek kaynak: depo (src/, export/vaccino_v12/). Çizim ile STEP çelişirse STEP geçerlidir. Sipariş verilmemiştir.", fontsize=9)
    y = 226; ax.text(24, y, "No", fontsize=9, fontweight="bold"); ax.text(70, y, "Parça", fontsize=9, fontweight="bold")
    ax.text(250, y, "Rev", fontsize=9, fontweight="bold"); ax.text(268, y, "Durum", fontsize=9, fontweight="bold"); ax.text(360, y, "Sayfa", fontsize=9, fontweight="bold")
    ax.plot([24, 395], [y - 2.5, y - 2.5], lw=0.6, color="k")
    for (f, no, ad, rev, durum), sf in zip(LISTE, sayfalar):
        y -= 8.5
        for x, t in ((24, no), (70, ad), (250, rev), (268, durum), (360, sf)): ax.text(x, y, t, fontsize=8.5)
    y -= 16; ax.text(24, y, "Açık kalanlar (çizimi durdurmadı):", fontsize=10, fontweight="bold")
    for a in ACIK:
        y -= 7.5; ax.text(28, y, "• " + a, fontsize=8.5)
    b = io.BytesIO(); fig.savefig(b, format="pdf"); plt.close(fig); b.seek(0); return PdfReader(b)

if __name__ == "__main__":
    eksik = [str(f) for f, *_ in LISTE if not f.exists()]
    if eksik: raise SystemExit(f"eksik pafta: {eksik}")
    okur = [PdfReader(str(f)) for f, *_ in LISTE]
    sf, n = [], 2
    for r in okur:
        k = len(r.pages); sf.append(f"{n}" if k == 1 else f"{n}–{n + k - 1}"); n += k
    w = PdfWriter(); w.append(kapak(sf))
    for (f, no, *_), r in zip(LISTE, okur): w.append(r, outline_item=no)
    out = ROOT / "cizim/VACCINO_V12_Cizim_Paketi.pdf"
    with open(out, "wb") as fh: w.write(fh)
    print(out, n - 1, "sayfa")
