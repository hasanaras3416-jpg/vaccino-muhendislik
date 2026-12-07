"""Sezon planlama raporu için üretilen grafikler (matplotlib) → rapor/plan/sekil/*.png"""
import json, datetime as dt
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "rapor/plan/sekil"; OUT.mkdir(parents=True, exist_ok=True)
LACI, ALTIN, YESIL, KIRMIZI, GRI, MAVI = "#14213d", "#b8962e", "#2a7f62", "#b23a48", "#8a9099", "#5b6c8f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": "#888888", "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6})
J = lambda p: json.loads((ROOT / p).read_text())
def kaydet(fig, ad): p = OUT / f"{ad}.png"; fig.savefig(p, dpi=200, bbox_inches="tight", facecolor="white"); plt.close(fig); return p
D = dt.date

# ------------------------------------------------------------------ takvim (Gantt)
GOREVLER = [  # (departman, iş, başlangıç, bitiş)
    ("Yönetim", "Sezon planı, idare onayı", D(2026, 12, 7), D(2026, 12, 14)),
    ("Yönetim", "Sponsorluk ve tedarikçi görüşmeleri", D(2026, 12, 7), D(2027, 3, 31)),
    ("Yönetim", "Robotaksi KTR (Şubat şablonları)", D(2027, 2, 1), D(2027, 3, 15)),
    ("Yönetim", "Yarış lojistiği, kayıt, sürücü eğitimi", D(2027, 4, 1), D(2027, 5, 31)),
    ("Mekanik", "Tasarım dondurma (v9 CAD, v5 yük kontrolü)", D(2026, 12, 7), D(2026, 12, 21)),
    ("Mekanik", "Uzun teslimli siparişler (coilover, lastik, rulman)", D(2026, 12, 14), D(2027, 1, 31)),
    ("Mekanik", "Göbek / porya / salıncak CNC ve kaynak", D(2027, 1, 4), D(2027, 2, 7)),
    ("Mekanik", "Şase kesim, fikstür, TIG kaynak", D(2027, 1, 4), D(2027, 1, 31)),
    ("Mekanik", "Şase fiziksel testleri (burulma, 700 N)", D(2027, 2, 1), D(2027, 2, 7)),
    ("Mekanik", "Yürür şase montajı (süspansiyon, fren, tahrik)", D(2027, 2, 8), D(2027, 2, 28)),
    ("Kabuk", "v9 CAD → Konya devri (A-yüzey, flanş)", D(2026, 12, 14), D(2027, 1, 15)),
    ("Kabuk", "Kalıp + laminasyon (Konya)", D(2027, 1, 15), D(2027, 3, 15)),
    ("Kabuk", "Kabuk montajı, camlar, lambalar", D(2027, 3, 16), D(2027, 3, 31)),
    ("Elektronik", "Hücre ölçümü, BMS ve STM32 seçimi", D(2026, 12, 7), D(2026, 12, 21)),
    ("Elektronik", "SEM-G4 PCB sipariş, montaj, bring-up", D(2026, 12, 14), D(2027, 2, 15)),
    ("Elektronik", "Akü paketi (15s3p) + çelik tepsi", D(2027, 1, 11), D(2027, 2, 7)),
    ("Elektronik", "Kablo demeti, güç zinciri, acil durdurma", D(2027, 2, 1), D(2027, 2, 28)),
    ("Elektronik", "Aktüatörler (fren MC2, direksiyon) + STM32 düğümleri", D(2027, 1, 18), D(2027, 3, 14)),
    ("Yazılım", "Tam pist PCD haritası, konumlama", D(2026, 12, 7), D(2027, 1, 10)),
    ("Yazılım", "Rota takibi + engel algılama (sim)", D(2027, 1, 11), D(2027, 2, 21)),
    ("Yazılım", "STOP / turuncu çizgi + 3,5 m durma (sim)", D(2027, 2, 1), D(2027, 3, 7)),
    ("Yazılım", "Simden araca geçiş, kapalı alan testleri", D(2027, 3, 8), D(2027, 4, 15)),
    ("Entegrasyon", "İlk enerji, motor tezgâh testi", D(2027, 2, 22), D(2027, 3, 7)),
    ("Entegrasyon", "Sürüş testleri, enerji optimizasyonu", D(2027, 3, 15), D(2027, 4, 30)),
    ("Entegrasyon", "Tam tur otonom + Robotaksi test videosu", D(2027, 4, 1), D(2027, 5, 10)),
    ("Entegrasyon", "Teknik muayene provası", D(2027, 4, 26), D(2027, 5, 10)),
]
KAPILAR = [("G1", "Tasarım dondurma", D(2026, 12, 21)), ("G2", "Üretim başlar", D(2027, 1, 4)), ("G3", "Yürür şase", D(2027, 2, 28)),
           ("G4", "İlk sürüş", D(2027, 3, 14)), ("G5", "Kabuk takılı", D(2027, 3, 31)), ("G6", "Otonom tam tur", D(2027, 4, 30)),
           ("G7", "Muayene provası", D(2027, 5, 10))]
DRENK = {"Yönetim": GRI, "Mekanik": LACI, "Kabuk": "#3d405b", "Elektronik": ALTIN, "Yazılım": YESIL, "Entegrasyon": KIRMIZI}

def gantt():
    fig, ax = plt.subplots(figsize=(8.6, 8.4))
    y = 0; yt, yl = [], []
    son = None
    for dep, is_, a, b in GOREVLER:
        if dep != son and son is not None: y += 0.6
        son = dep
        ax.barh(y, (b - a).days + 1, left=matplotlib.dates.date2num(a), height=0.62, color=DRENK[dep], alpha=0.92, edgecolor="white")
        yt.append(y); yl.append(f"{is_}"); y += 1
    for i, (k, ad, t) in enumerate(KAPILAR):
        x = matplotlib.dates.date2num(t); ax.axvline(x, color=KIRMIZI, lw=0.8, ls=(0, (3, 3)), alpha=0.7)
        ax.text(x, -1.0 - 1.3 * (i % 2), f"{k} {ad}", ha="center", va="bottom", fontsize=6.8, color=KIRMIZI, fontweight="bold",
                bbox=dict(fc="white", ec="none", pad=0.6))
    bugun = matplotlib.dates.date2num(D(2026, 12, 7)); ax.axvline(bugun, color=LACI, lw=1.4); ax.text(bugun, y + 0.2, "bugün", color=LACI, fontsize=7, ha="center")
    ax.set_yticks(yt); ax.set_yticklabels(yl, fontsize=7.4); ax.invert_yaxis(); ax.set_ylim(y + 0.6, -3.4)
    ax.xaxis_date(); ax.xaxis.set_major_locator(matplotlib.dates.MonthLocator()); ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%b %y"))
    ax.set_xlim(matplotlib.dates.date2num(D(2026, 12, 1)), matplotlib.dates.date2num(D(2027, 6, 5))); ax.grid(axis="y", visible=False)
    for dep, c in DRENK.items(): ax.barh(-10, 1, color=c, label=dep)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.06), fontsize=7.5, ncol=6, frameon=False)
    return kaydet(fig, "takvim_gantt")

# ------------------------------------------------------------------ organizasyon
def organizasyon():
    fig, ax = plt.subplots(figsize=(11, 3.6)); ax.axis("off"); ax.set_xlim(0, 110); ax.set_ylim(8, 46)
    def kutu(x, y, w, h, t, alt, c):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.2", fc=c, ec="none"))
        ax.text(x + w / 2, y + h - 2.2, t, ha="center", va="top", color="white", fontsize=9, fontweight="bold")
        ax.text(x + w / 2, y + h - 6.0, alt, ha="center", va="top", color="white", fontsize=6.3, linespacing=1.45)
    kutu(42, 36, 26, 9, "Takım Kaptanı", "takvim · kararlar · idare · sponsor", LACI)
    deps = [("Mekanik", "şase · süspansiyon · direksiyon\ngöbek · fren · tahrik\nsürücü bölmesi · üretim", LACI),
            ("Dış kabuk", "Blender → CAD v9\nKonya kalıp ve laminasyon\nlambalar · camlar", "#3d405b"),
            ("Elektrik-elektronik", "akü · BMS · güç zinciri\nSEM-G4 motor sürücü\nSTM32 düğümleri · kablo demeti", ALTIN),
            ("Yazılım", "simülasyon · konumlama\nalgılama · planlama · kontrol\ntest ve video", YESIL),
            ("Test ve entegrasyon", "kapı (gate) denetimi\ntest matrisi · kayıtlar\nmuayene provası", KIRMIZI)]
    for i, (t, a, c) in enumerate(deps):
        x = 2 + i * 21.5; kutu(x, 10, 19.5, 15, t, a, c); ax.plot([x + 9.75, x + 9.75, 55, 55], [25.3, 30, 30, 35.7], color="#9aa", lw=0.9)
    return kaydet(fig, "organizasyon")

# ------------------------------------------------------------------ V-modeli
def v_model():
    fig, ax = plt.subplots(figsize=(10.5, 4.2)); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 42)
    sol = [("Gereksinimler\n(şartname + hedefler)", 34), ("Sistem tasarımı\n(araç, arayüzler)", 24), ("Alt sistem tasarımı\n(CAD, şema, yazılım)", 14), ("Parça / modül", 4)]
    sag = [("Yarış + muayene\n(G7–G8)", 34), ("Araç testleri\n(sürüş, otonom tur)", 24), ("Alt sistem testleri\n(şase, fren, sürücü kartı)", 14), ("Birim testleri\n(ölçü, tezgâh, SIL)", 4)]
    for i, (t, y) in enumerate(sol):
        x = 4 + i * 9; ax.add_patch(FancyBboxPatch((x, y), 22, 7, boxstyle="round,pad=0.2", fc=LACI, ec="none")); ax.text(x + 11, y + 3.5, t, ha="center", va="center", color="white", fontsize=7.6)
    for i, (t, y) in enumerate(sag):
        x = 74 - i * 9; ax.add_patch(FancyBboxPatch((x, y), 22, 7, boxstyle="round,pad=0.2", fc=YESIL, ec="none")); ax.text(x + 11, y + 3.5, t, ha="center", va="center", color="white", fontsize=7.6)
        ax.annotate("", xy=(x - 0.5, y + 3.5), xytext=(4 + i * 9 + 22.5, sol[i][1] + 3.5), arrowprops=dict(arrowstyle="<->", color=ALTIN, lw=1, ls="--"))
    ax.text(50, 39.5, "Her tasarım adımının karşısında onu doğrulayan bir test var", ha="center", fontsize=9, color=LACI, fontweight="bold")
    return kaydet(fig, "v_modeli")

# ------------------------------------------------------------------ kütle dağılımı
def kutle():
    d = J("out/kutle_tablosu.json"); g = {}
    def grup(ad):
        a = ad.lower()
        for k, ks in (("Sürücü (70 kg)", ("surucu",)), ("Şase + saclar", ("sase", "taban_saci", "bolme_saci", "on_yapi")), ("Gövde kabuğu + kapılar", ("govde_kabugu", "kapi_", "isik_korna")),
                      ("Köşeler (teker, göbek, fren)", ("kose_",)), ("Süspansiyon + direksiyon", ("salincak", "coilover", "susp_kulak", "rot_", "toe_kolu", "kremayer", "direksiyon")),
                      ("Tahrik", ("motor", "aks_mili")), ("Akü + elektrik", ("aku", "bms", "joulemetre", "semg4", "kablo", "gosterge")), ("Otonom donanım", ("adc_",)),
                      ("Koltuk + kemer + fren", ("koltuk", "kemer", "fren"))):
            if any(x in a for x in ks): return k
        return "Diğer"
    for k in d["kalemler"]: g[grup(k["ad"])] = g.get(grup(k["ad"]), 0) + k["kg"]
    it = sorted(g.items(), key=lambda a: -a[1]); top = sum(v for _, v in it)
    fig, ax = plt.subplots(figsize=(8.6, 4.2))
    cs = [LACI, ALTIN, YESIL, KIRMIZI, MAVI, "#3d405b", "#8c6d1f", "#6b9080", GRI, "#c9ada7"]
    w, _ = ax.pie([v for _, v in it], colors=cs[:len(it)], startangle=90, counterclock=False, wedgeprops=dict(width=0.38, edgecolor="white"))
    ax.text(0, 0.08, f"{top:.0f} kg", ha="center", fontsize=15, fontweight="bold", color=LACI); ax.text(0, -0.16, "sürücü dahil", ha="center", fontsize=7.5, color=GRI)
    ax.legend(w, [f"{k}  {v:.1f} kg" for k, v in it], loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=7.8)
    return kaydet(fig, "kutle_halka"), it, d["toplam"]

# ------------------------------------------------------------------ süspansiyon v5
def suspansiyon():
    v = J("out/susp_kinematik_v5.json"); k = v["on"]["kinematik"]
    h = [r["hareket"] for r in k]
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.1))
    axs[0].plot(h, [r["kamber"] for r in k], color=LACI, lw=2); axs[0].set_title("Kamber değişimi (°)", fontsize=8.5)
    axs[1].plot(h, [r["RC"] for r in k], color=ALTIN, lw=2); axs[1].set_title("Roll merkezi yerden (mm)", fontsize=8.5)
    axs[2].plot(h, [r["iz_degisim"] for r in k], color=YESIL, lw=2); axs[2].set_title("İz değişimi (mm)", fontsize=8.5)
    for a in axs: a.set_xlabel("teker hareketi (mm, + tümsek)"); a.axvline(0, color="#ccc", lw=0.8)
    fig.tight_layout(); p1 = kaydet(fig, "susp_v5_kinematik")
    dr = v["on"]["direksiyon"]
    fig, ax = plt.subplots(figsize=(5.2, 3.1))
    ax.plot([r[0] for r in dr], [r[1] for r in dr], color=LACI, lw=2)
    ax.axvspan(-48, 48, color=ALTIN, alpha=0.08); ax.set_xlabel("kremayer stroku (mm)"); ax.set_ylabel("teker açısı (°)"); ax.set_title("Direksiyon: kremayer → teker açısı (sol teker)", fontsize=8.5)
    p2 = kaydet(fig, "direksiyon_v5")
    return p1, p2

# ------------------------------------------------------------------ fren ve güç
def fren():
    f = J("out/elektrik_fren_hesap.json")["fren"]
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.2))
    axs[0].bar(["Ön sol", "Ön sağ", "Arka sol", "Arka sağ"], [f["on_teker_tork_Nm"]] * 2 + [f["arka_teker_tork_Nm"]] * 2, color=[LACI, LACI, ALTIN, ALTIN])
    axs[0].set_title(f"0,8 g frenlemede teker torku (N·m), toplam {f['toplam_tork_Nm']:.0f}", fontsize=8.5)
    for i, v in enumerate([f["on_teker_tork_Nm"]] * 2 + [f["arka_teker_tork_Nm"]] * 2): axs[0].text(i, v + 3, f"{v:.0f}", ha="center", fontsize=8)
    g = np.linspace(0, 1.0, 50); axs[1].plot(g, f["hat_basinci_on_bar"] * g / 0.8, color=LACI, lw=2, label="ön hat")
    axs[1].plot(g, f["hat_basinci_arka_bar"] * g / 0.8, color=ALTIN, lw=2, label="arka hat"); axs[1].axvline(0.8, color=KIRMIZI, ls="--", lw=0.9)
    axs[1].set_xlabel("yavaşlama (g)"); axs[1].set_ylabel("hat basıncı (bar)"); axs[1].legend(frameon=False); axs[1].set_title("Hat basıncı ihtiyacı", fontsize=8.5)
    fig.tight_layout(); return kaydet(fig, "fren_hesap")

def guc():
    gb = [r for r in J("out/elektrik_fren_hesap.json")["guc_butcesi"] if "i7" not in r["yuk"]]
    fig, ax = plt.subplots(figsize=(10, 3.4))
    ad = [r["yuk"].split("(")[0].strip() for r in gb]; y = np.arange(len(gb))
    ax.barh(y, [r["tepe_W"] for r in gb], color="#e6dcc0", label="tepe"); ax.barh(y, [r["ort_W"] for r in gb], color=LACI, label="ortalama")
    ax.set_yticks(y); ax.set_yticklabels(ad, fontsize=7.4); ax.invert_yaxis(); ax.set_xscale("log"); ax.set_xlabel("güç (W, logaritmik)"); ax.legend(frameon=False, loc="lower right")
    ax.set_title("Güç bütçesi: her tüketici joulemetreden geçer (Madde 56d)", fontsize=8.5)
    p1 = kaydet(fig, "guc_butcesi")
    # menzil: 864 Wh
    mod = [("Mileage\n(otonom yığın kapalı)", 230 + 12 + 1.5), ("ADC\n(Orin + LiDAR + aktüatörler)", 230 + 40 + 12 + 2 + 1.5 + 10 + 2 + 12)]
    fig, ax = plt.subplots(figsize=(6.2, 3.0))
    km = [864 / w * 25 for _, w in mod]
    ax.bar([m for m, _ in mod], km, color=[YESIL, ALTIN], width=0.5)
    for i, (k_, (_, w)) in enumerate(zip(km, mod)): ax.text(i, k_ + 2, f"{k_:.0f} km\n({w:.0f} W)", ha="center", fontsize=8)
    ax.set_ylabel("menzil (km), 25 km/sa"); ax.set_title("864 Wh ile tahmini menzil [VARSAYIM: seyir 230 W]", fontsize=8.5); ax.set_ylim(0, max(km) * 1.3)
    return p1, kaydet(fig, "menzil")

# ------------------------------------------------------------------ risk matrisi
RISKLER = [("R1", "Robotaksi test videosu geç kalır", 3, 5), ("R2", "Kabuk kütlesi hedefi aşar (≈32 kg)", 4, 3), ("R3", "Mekik valf kural yorumu (51c)", 2, 5),
           ("R4", "Hücre kimyası LFP çıkmaz", 2, 4), ("R5", "Şase atölye / kaynak gecikmesi", 3, 4), ("R6", "SEM-G4 ilk kart hatası", 3, 3),
           ("R7", "Uzun teslimli sensör tedariki", 3, 3), ("R8", "Kabuk üretim süresi (Konya)", 3, 3), ("R9", "Konumlama açık alanda zayıf", 2, 4)]
def risk():
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    for i in range(1, 6):
        for j in range(1, 6):
            s = i * j; c = YESIL if s <= 6 else (ALTIN if s <= 12 else KIRMIZI)
            ax.add_patch(plt.Rectangle((i - 0.5, j - 0.5), 1, 1, color=c, alpha=0.18 + 0.03 * s / 5))
    yer = {}
    for k, t, o, e in RISKLER:
        n = yer.get((o, e), 0); yer[(o, e)] = n + 1
        ax.text(o - 0.28 + 0.28 * (n % 3), e + 0.18 - 0.3 * (n // 3), k, fontsize=8, fontweight="bold", color=LACI, ha="center")
    ax.set_xlim(0.5, 5.5); ax.set_ylim(0.5, 5.5); ax.set_xlabel("olasılık (1 düşük – 5 yüksek)"); ax.set_ylabel("etki (1 küçük – 5 elenme)"); ax.grid(False)
    ax.set_title("Risk matrisi", fontsize=9); return kaydet(fig, "risk_matrisi")

def tahrik():
    rpm = np.linspace(0, 450, 50); v = rpm * np.pi * 0.558 * 60 / 1000
    fig, ax = plt.subplots(figsize=(5.4, 3.0)); ax.plot(rpm, v, color=LACI, lw=2)
    ax.axhline(25, color=ALTIN, ls="--", lw=1); ax.text(10, 26, "seyir hedefi 25 km/sa", fontsize=7.5, color=ALTIN)
    ax.set_xlabel("diferansiyel çıkış devri (dev/dk)"); ax.set_ylabel("araç hızı (km/sa)"); ax.set_title("Hız – devir (Michelin Ø558)", fontsize=8.5)
    return kaydet(fig, "tahrik_hiz")

def hepsi():
    r = dict(gantt=gantt(), org=organizasyon(), v=v_model(), risk=risk(), fren=fren(), tahrik=tahrik())
    r["kutle"], r["kutle_gruplar"], r["kutle_toplam"] = kutle()
    r["susp"], r["dir"] = suspansiyon(); r["guc"], r["menzil"] = guc()
    return r

if __name__ == "__main__":
    print(hepsi())
