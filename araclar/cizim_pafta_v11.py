"""v11 (12 Ara): cizim_pafta.py kopyası. Girdi: araclar/glb_parcala.py + cizim_gorunus.py (v11 GLB'den).
Blender ortografik görünüşlerinden (1 px = 1 mm) ölçülendirilmiş A3 pafta: genel görünüş ve şase. Ölçüler model koordinatından.
python3 araclar/cizim_pafta.py GORUNUS_KLASORU PARCA_JSON CIKIS_KLASORU"""
import sys, json, fnmatch
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

G, PJ, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); OUT.mkdir(parents=True, exist_ok=True)
P = json.loads(PJ.read_text())
OL = 15.0                                   # ölçek 1:15
# piksel eşlemeleri (cizim_gorunus.py kamerasından): yan/üst sütun = 3335 − X; yan satır = 1186 − Y; üst satır = 700 − Z; ön sütun = 750 + Z
def kutu(desen):
    S = [p for p in P if any(fnmatch.fnmatch(p["ad"], d) for d in desen)]
    mn = np.min([p["min"] for p in S], 0); mx = np.max([p["max"] for p in S], 0); return mn, mx

import os
SETLER_ = os.environ.get("CIZIM_SET", "genel,sase").split(",")
def pafta(set_ad, baslik, no, desen, notlar, ek_olculer, rev="A", tarih="12.12.2026"):
    if set_ad not in SETLER_: return None
    mn, mx = kutu(desen)
    fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4), dpi=200); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.axis("off")
    ax.add_patch(plt.Rectangle((10, 10), 400, 277, fill=False, lw=1.2))
    yer = {"yan": (22, 172, 3700, 1400), "ust": (22, 52, 3700, 1400), "on": (285, 172, 1500, 1400)}
    def img(g):
        x0, y0, rx, ry = yer[g]; im = Image.open(G / f"{set_ad}_{g}.png").convert("L")
        ax.imshow(np.asarray(im), cmap="gray", extent=(x0, x0 + rx / OL, y0, y0 + ry / OL), vmin=0, vmax=255, interpolation="lanczos")
    for g in yer: img(g)
    # model → kâğıt
    def yan(X, Y): x0, y0, rx, ry = yer["yan"]; return x0 + (3335 - X) / OL, y0 + (ry - (1186 - Y)) / OL
    def ust(X, Z): x0, y0, rx, ry = yer["ust"]; return x0 + (3335 - X) / OL, y0 + (ry - (700 - Z)) / OL
    def on(Z, Y): x0, y0, rx, ry = yer["on"]; return x0 + (750 + Z) / OL, y0 + (ry - (1186 - Y)) / OL
    def olcu(a, b, ofs, deger, yatay=True, kucuk=False):
        (x1, y1), (x2, y2) = a, b
        if yatay:
            y = min(y1, y2) + ofs if ofs < 0 else max(y1, y2) + ofs
            for x, yy in ((x1, y1), (x2, y2)): ax.plot([x, x], [yy, y + (1.5 if ofs > 0 else -1.5)], lw=0.35, color="k")
            ax.annotate("", (x1, y), (x2, y), arrowprops=dict(arrowstyle="<|-|>", lw=0.5, color="k", mutation_scale=6))
            ax.text((x1 + x2) / 2, y + 1.0, deger, ha="center", va="bottom", fontsize=6.5 if kucuk else 7.5)
        else:
            x = max(x1, x2) + ofs if ofs > 0 else min(x1, x2) + ofs
            for xx, y in ((x1, y1), (x2, y2)): ax.plot([xx, x + (1.5 if ofs > 0 else -1.5)], [y, y], lw=0.35, color="k")
            ax.annotate("", (x, y1), (x, y2), arrowprops=dict(arrowstyle="<|-|>", lw=0.5, color="k", mutation_scale=6))
            ax.text(x + (1.2 if ofs > 0 else -1.2), (y1 + y2) / 2, deger, ha="left" if ofs > 0 else "right", va="center", rotation=90, fontsize=7.5)
    # genel ölçüler
    L = mx[0] - mn[0]; H = mx[1] - mn[1]; W = mx[2] - mn[2]
    olcu(yan(mx[0], mn[1]), yan(mn[0], mn[1]), -9, f"{L:.0f}")
    olcu(yan(mn[0] - 0, mn[1]), yan(mn[0], mx[1]), 0, "", yatay=False) if False else None
    olcu(yan(mx[0], mn[1]), yan(mx[0], mx[1]), 8, f"{H:.0f}", yatay=False)
    olcu(ust(mn[0], mn[2]), ust(mn[0], mx[2]), -8, f"{W:.0f}", yatay=False)
    olcu(on(mn[2], mn[1]), on(mx[2], mn[1]), -9, f"{W:.0f}")
    olcu(on(mx[2], mn[1]), on(mx[2], mx[1]), 8, f"{H:.0f}", yatay=False)
    for f_ in ek_olculer: f_(yan, ust, on, olcu)
    for g, t in (("yan", "YAN GÖRÜNÜŞ"), ("ust", "ÜST GÖRÜNÜŞ"), ("on", "ÖN GÖRÜNÜŞ")):
        x0, y0, rx, ry = yer[g]; ax.text(x0 + 4, y0 + ry / OL - 4, t, ha="left", va="top", fontsize=8, fontweight="bold")
    # başlık bloğu
    bx, by, bw, bh = 250, 10, 160, 36
    ax.add_patch(plt.Rectangle((bx, by), bw, bh, fill=False, lw=1.0))
    for yy in (by + 12, by + 24): ax.plot([bx, bx + bw], [yy, yy], lw=0.5, color="k")
    ax.plot([bx + 100, bx + 100], [by, by + 24], lw=0.5, color="k")
    ax.text(bx + 3, by + 30, baslik, fontsize=10, fontweight="bold", va="center")
    ax.text(bx + 3, by + 18, f"NO: {no}    REV: {rev}    ÖLÇEK: 1:{OL:.0f}", fontsize=7.5, va="center")
    ax.text(bx + 103, by + 18, "ÜÇÜNCÜ AÇI · mm", fontsize=7.5, va="center")
    ax.text(bx + 3, by + 6, f"OİB VACCİNO · {tarih} · KAYNAK: v11 CAD (GLB)", fontsize=7, va="center")
    ax.text(bx + 103, by + 6, "ISO 2768-m", fontsize=7.5, va="center")
    for i, n in enumerate(notlar): ax.text(14, 47 - i * 3.6, f"{i + 1}. {n}", fontsize=6.0, va="center")
    p = OUT / f"{no}_{set_ad}.png"; fig.savefig(p, dpi=200); fig.savefig(OUT / f"{no}_{set_ad}.pdf"); plt.close(fig)
    Image.open(p).rotate(90, expand=True).save(OUT / f"{no}_{set_ad}_dikey.png"); return p

def dingil_iz(yan, ust, on, olcu):
    olcu(yan(2475, -164), yan(475, -164), -17, "DİNGİL 2000")
    olcu(ust(2475, 540), ust(2475, -540), 10, "İZ 1080", yatay=False)
GENEL = ["B[0-9]*", "*salincak_*", "coilover*", "jant*", "lastik*", "porya*", "kollu_merkez*", "motor_diferansiyel*", "kremayer*", "toe_kolu*", "rot_*",
         "direksiyon*", "koltuk*", "*saci*", "fren_diski*", "kaliper*", "aku_*", "semg4_kutu*", "P1_*", "P5_*", "P6_*", "P7_*", "P8_*"]
pafta("genel", "VACCINO v11 — GENEL GÖRÜNÜŞ (KABUKSUZ)", "VCN-v11-000", GENEL,
      ["Ölçüler mm, v11 CAD'den (12 Ara). Araç koordinatı: X geri, Y yukarı (zemin −164), Z sola.",
       "Kabuklu araç [Ölçüm, mesh_kural_v11]: 3239,6 × 1222 × 1210 (LiDAR dahil).",
       "Teker merkezleri: X 475 / 2475, Z ±540. Michelin 95/80 R16 (Ø558).",
       "Şase v4 (6061-T6 Ø30×2); ön köşe v11 (GE 10 E rotil, porya çatalı); arka süspansiyon v5. Salıncaklar borulu (12 Ara düzeltmesi)."], [dingil_iz])
def sase_ek(yan, ust, on, olcu):
    olcu(yan(2475, -164), yan(475, -164), -17, "TEKER MERKEZLERİ 2000")
    import matplotlib.pyplot as plt_
    ax_ = plt_.gca()
    for (px, py) in (yan(2680, 722), ust(2680, 0)):                 # 46h detay işareti
        ax_.add_patch(plt_.Circle((px, py), 5.5 if (px, py) == yan(2680, 722) else 0, fill=False, lw=0.8, color="k"))
    (ux0, uy0), (ux1, uy1) = ust(2680, 225), ust(2680, -225)
    ax_.add_patch(plt_.Rectangle((min(ux0, ux1) - 3, min(uy0, uy1) - 2), abs(ux1 - ux0) + 6, abs(uy1 - uy0) + 4, fill=False, lw=0.8, ls="--", color="k"))
    px, py = yan(2680, 722); ax_.annotate("DETAY A: 46h SÖKÜLEBİLİR BORU\n(SAYFA 2–3)", (px, py), (px - 30, py + 14), fontsize=6.5, arrowprops=dict(arrowstyle="-", lw=0.5))
    ax_.text(min(ux0, ux1) - 3, max(uy0, uy1) + 3, "A", fontsize=7, fontweight="bold")
pafta("sase", "KAYNAKLI ŞASE v4 (46h REV B)", "VCN-v8-100", ["B[0-9]*", "salincak_kulagi*", "amortisor_ust_braketi*", "P2_*", "sase_46h_*", "civata_M8_46h*"],
      ["Malzeme EN AW-6061-T6 boru Ø30×2; kesim listesi export/kesim_listesi_v32.csv + export/kesim_46h_ek.csv, düğümler out/v4_graph.json.",
       "TIG kaynak; tasarım kaynaklı akma 103 MPa ile yapıldı. Köşebent 3 mm, uçlar R≥10.",
       "Hardpoint toleransı ±1,5 mm; köşegen farkı ≤3 mm. Penetrant muayenesi.",
       "Salıncak kulakları, amortisör üst braketleri ve motor kulakları dahil gösterildi.",
       "REV B (15.12.2026), madde 46h: B066 (düğüm 33–35, x 2680, y 722) KAYNAKLANMAZ; yerine sökülebilir boru (DETAY A, sayfa 2–3).",
       "DETAY A: düğüm 33/35'e Ø30×2 manşon 15 mm + Ø64×6 sabit flanş; sökülür Ø30×2 boru 396 + 2× Ø64×6 flanş; 4× M8×30 10.9 + nyloc.",
       "Kaynak sırası: sökülebilir boru cıvatalı takılıyken manşonlar düğüme puntalanır (eksen hizası), sonra tam kaynak; flanş yüzü düzlemselliği 0,1.",
       "Şase FEM (src/fem_46h.py): boru sökülü 3 g SF 1,32, takılı 1,31; burulma −%5,5 (sökülü). Bagaj kabı (5754, 1 mm) ayrı paftasız, kesim listesinde."],
      [sase_ek], rev="B", tarih="15.12.2026")
print("ok")
