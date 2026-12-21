"""Sezon planlama raporu Rev C (sunum sürümü) için yeni şekiller → rapor/plan/sekil/sunum_*.png (22 Ara 2026).
kapilar(): G1–G7 zaman şeridi · olcu_sartname(): V12 ölçüleri ↔ Shell 2027 sınırları · celik_al(): şase malzemesi karşılaştırması ·
fren_semasi(): pedal → ana merkez → mekik valf → oransal valf → T rakoru → kaliper."""
import json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "rapor/plan/sekil"; OUT.mkdir(parents=True, exist_ok=True)
LACI, ALTIN, YESIL, KIRMIZI, GRI, MAVI = "#14213d", "#b8962e", "#2a7f62", "#b23a48", "#8a9099", "#5b6c8f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
J = lambda p: json.loads((ROOT / p).read_text())
def kaydet(fig, ad):
    p = OUT / f"sunum_{ad}.png"; fig.savefig(p, dpi=220, bbox_inches="tight", facecolor="white"); plt.close(fig); return p
def kutu(ax, x, y, w, h, t, fc, tc="white", fs=9, bold=True, ec=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec or fc, lw=1.2))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", color=tc, fontsize=fs, fontweight="bold" if bold else "normal", linespacing=1.25)
def ok(ax, a, b, c="#444", lw=1.6, st="-|>"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=st, mutation_scale=12, color=c, lw=lw, shrinkA=2, shrinkB=2))

def kapilar():
    K = [("G1", "Tasarım\ndondurma", "21 Ara", "V12 modeli,\nçizim paketi", "bitti"), ("G2", "Üretim\nbaşlar", "4 Oca", "Atölye seçildi,\nsiparişler verildi", "sirada"),
         ("G3", "Yürür\nşase", "28 Şub", "Teker, fren, direksiyon\ntakılı; araç yürür", ""), ("G4", "İlk\nsürüş", "14 Mar", "Acil durdurma testi,\nelle sürüş", ""),
         ("G5", "Kabuk\ntakılı", "31 Mar", "Karbon kabuk,\nlamba, cam, kapı", ""), ("G6", "Otonom\ntam tur", "30 Nis", "3 tur müdahalesiz,\n20/20 durma", ""),
         ("G7", "Muayene\nprovası", "10 May", "Kontrol listesi\ntamam, tartı", "")]
    fig, ax = plt.subplots(figsize=(11, 3.9)); ax.set_xlim(0, 14); ax.set_ylim(0, 5.2); ax.axis("off")
    ax.plot([0.5, 13.5], [3.0, 3.0], color="#cfd3da", lw=6, solid_capstyle="round", zorder=0)
    for i, (g, ad, t, olc, d) in enumerate(K):
        x = 1 + i * 2
        c = YESIL if d == "bitti" else (ALTIN if d == "sirada" else LACI)
        ax.add_patch(plt.Circle((x, 3.0), 0.55, color=c, zorder=2)); ax.text(x, 3.0, g, ha="center", va="center", color="white", fontsize=12, fontweight="bold", zorder=3)
        ax.text(x, 4.35, ad, ha="center", va="center", fontsize=10.5, fontweight="bold", color=LACI, linespacing=1.1)
        ax.text(x, 2.15, t, ha="center", va="center", fontsize=10, fontweight="bold", color=c)
        ax.text(x, 1.15, olc, ha="center", va="center", fontsize=7.8, color="#333", linespacing=1.3)
        if d == "bitti": ax.text(x, 0.3, "✓ tamam", ha="center", fontsize=8.5, color=YESIL, fontweight="bold")
        if d == "sirada": ax.text(x, 0.3, "► sıradaki", ha="center", fontsize=8.5, color=ALTIN, fontweight="bold")
    return kaydet(fig, "kapilar")

def sf(x):
    if abs(x - round(x)) < 1e-9: return f"{x:,.0f}".replace(",", ".")
    return f"{x:.2f}".rstrip("0").rstrip(".").replace(".", ",")

def olcu_sartname():
    K = J("out/mesh_kural_v12.json")
    S = [  # (ad, değer, alt sınır, üst sınır, birim, gösterim üst ucu)
        ("Uzunluk", K["45abc_boyut"]["uzunluk"], 2200, 3500, "mm", 3800),
        ("Genişlik (aynalar hariç)", K["45abc_boyut"]["genislik_aynalar_haric"], 1200, 1300, "mm", 1400),
        ("Yükseklik", K["45abc_boyut"]["yukseklik"], 1000, 1300, "mm", 1400),
        ("Ön iz", K["45d_iz_45e_dingil"]["on_iz"], 1000, None, "mm", 1300),
        ("Yerden yükseklik", K["45g_yerden_yukseklik"]["mm"], 100, None, "mm", 200),
        ("Kask boşluğu", K["26b_kask_boslugu"]["en_yakin"][0]["mm"], 50, None, "mm", 150),
        ("Dönüş yarıçapı", 5.88, None, 6.0, "m", 7),
        ("Kütle (sürücüsüz, monolitik)", 179.0, None, 225, "kg", 260),
        ("Akü gerilimi (en yüksek)", 54.75, None, 60, "V", 70),
        ("Akü enerjisi", 864, None, 1000, "Wh", 1150)]
    fig, axs = plt.subplots(len(S), 1, figsize=(9.6, 9.6)); fig.subplots_adjust(hspace=1.25)
    for ax, (ad, v, a, u, b, ust) in zip(axs, S):
        lo = a if a is not None else 0; hi = u if u is not None else ust
        ax.barh(0, hi - lo, left=lo, height=0.8, color="#e3f1ea", edgecolor="#9cc9b4")
        if a is not None: ax.axvline(a, color=KIRMIZI, lw=1.6)
        if u is not None: ax.axvline(u, color=KIRMIZI, lw=1.6)
        ax.plot([v], [0], "o", ms=13, color=LACI, zorder=3)
        kural = (f"{sf(a)}–{sf(u)}" if a is not None and u is not None else (f"≥ {sf(a)}" if a is not None else f"≤ {sf(u)}")) + f" {b}"
        ax.set_xlim(0 if a is None else min(a, v) * 0.85, ust); ax.set_ylim(-0.6, 0.6); ax.set_yticks([])
        for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
        ax.set_xticks([x for x in (a, u) if x is not None]); ax.set_xticklabels([sf(x) for x in (a, u) if x is not None], fontsize=8, color=KIRMIZI); ax.grid(False)
        ax.set_title(f"{ad}:  Vaccino {sf(round(v) if v > 300 else v)} {b}   ·   kural {kural}   ✓", loc="left", fontsize=9.5, fontweight="bold", color=LACI)
    fig.suptitle("Vaccino V12 ölçüleri ve Shell Eco-marathon 2027 sınırları (kırmızı çizgi: kural, yeşil alan: izin verilen, lacivert nokta: Vaccino)", fontsize=10, y=0.995)
    return kaydet(fig, "olcu_sartname")

def celik_al():
    fig, axs = plt.subplots(1, 4, figsize=(11, 3.3))
    V = [("Yoğunluk\n(g/cm³)", 2.70, 7.85), ("Esneklik modülü\n(GPa)", 69, 210), ("Akma dayanımı\n(MPa; Al kaynak bölgesi 103)", 241, 355),
         ("Aynı şase geometrisinde\nkütle (kg)", 25.65, round(25.65 * 7.85 / 2.70, 1))]
    for ax, (ad, al, ce) in zip(axs, V):
        b = ax.bar(["Alüminyum\n6061-T6", "Çelik\nE355"], [al, ce], color=[ALTIN, MAVI], width=0.6)
        for r, v in zip(b, (al, ce)): ax.text(r.get_x() + r.get_width() / 2, v * 1.02, f"{v:g}".replace(".", ","), ha="center", va="bottom", fontsize=10, fontweight="bold")
        ax.set_title(ad, fontsize=9.5, color=LACI, fontweight="bold"); ax.set_ylim(0, max(al, ce) * 1.25)
        ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=8.5); ax.grid(axis="y", alpha=.3)
    fig.suptitle("Alüminyum ve çelik şase: aynı boru ölçüsüyle (Ø30×2) çelik ≈3 kat ağır, ≈3 kat rijit", fontsize=11, fontweight="bold", color=LACI)
    fig.tight_layout(); return kaydet(fig, "celik_al")

def fren_semasi():
    fig, ax = plt.subplots(figsize=(11.5, 6.2)); ax.set_xlim(0, 22.6); ax.set_ylim(0, 12.4); ax.axis("off")
    kutu(ax, 0.3, 8.6, 2.6, 1.6, "Fren pedalı\n(sürücü)", "#475569")
    kutu(ax, 0.3, 3.0, 2.6, 1.6, "Otonom fren\nünitesi\n(motor + vida)", "#475569", fs=8)
    kutu(ax, 4.0, 8.4, 3.6, 2.0, "MC1\nana merkez\n(tandem 7/8\")", LACI)
    kutu(ax, 4.0, 2.8, 3.6, 2.0, "MC2\nana merkez\n(tandem 7/8\")", LACI)
    ok(ax, (2.9, 9.4), (4.0, 9.4)); ax.text(3.45, 9.75, "5,5:1", ha="center", fontsize=8)
    ok(ax, (2.9, 3.8), (4.0, 3.8))
    kutu(ax, 9.2, 7.6, 3.0, 1.5, "Mekik valf\nÖN devre", ALTIN)
    kutu(ax, 9.2, 4.0, 3.0, 1.5, "Mekik valf\nARKA devre", ALTIN)
    ok(ax, (7.6, 9.8), (9.2, 8.6), KIRMIZI); ok(ax, (7.6, 9.0), (9.2, 5.0), "#1d4ed8")
    ok(ax, (7.6, 4.2), (9.2, 8.0), KIRMIZI); ok(ax, (7.6, 3.4), (9.2, 4.5), "#1d4ed8")
    kutu(ax, 13.4, 4.0, 2.8, 1.5, "Oransal valf\n(arka, ayarlı)", "#7c3aed")
    ok(ax, (12.2, 4.75), (13.4, 4.75), "#1d4ed8")
    kutu(ax, 13.9, 7.6, 1.8, 1.5, "T\nrakoru", "#0f766e"); kutu(ax, 17.0, 4.0, 1.8, 1.5, "T\nrakoru", "#0f766e")
    ok(ax, (12.2, 8.35), (13.9, 8.35), KIRMIZI); ok(ax, (16.2, 4.75), (17.0, 4.75), "#1d4ed8")
    kutu(ax, 18.4, 9.6, 3.2, 1.2, "Kaliper ön SOL", "#b91c1c", fs=8.5); kutu(ax, 18.4, 6.6, 3.2, 1.2, "Kaliper ön SAĞ", "#b91c1c", fs=8.5)
    kutu(ax, 19.6, 3.0, 2.4, 1.3, "Kaliper\narka SOL", "#1d4ed8", fs=8); kutu(ax, 19.6, 0.8, 2.4, 1.3, "Kaliper\narka SAĞ", "#1d4ed8", fs=8)
    ok(ax, (15.7, 8.8), (18.4, 10.1), KIRMIZI); ok(ax, (15.7, 7.9), (18.4, 7.2), KIRMIZI)
    ok(ax, (18.8, 4.9), (19.6, 3.6), "#1d4ed8"); ok(ax, (18.0, 4.0), (19.6, 1.4), "#1d4ed8")
    ax.text(11, 11.9, "Fren hidroliği: iki ana merkez, iki bağımsız devre (ön kırmızı, arka mavi)", ha="center", fontsize=12, fontweight="bold", color=LACI)
    ax.text(10.7, 6.55, "yüksek basınç\nhangisindeyse o geçer", ha="center", fontsize=8, color="#7a5d1e", style="italic")
    ax.text(15.6, 2.85, "arkaya giden basıncı\nsınırlar → arka önce kilitlenmez", ha="center", fontsize=7.8, color="#5b21b6", style="italic")
    ax.text(14.8, 10.2, "bir hattı ikiye böler\n(sol + sağ teker)", ha="center", fontsize=7.8, color="#0f766e", style="italic")
    return kaydet(fig, "fren_semasi")

def hepsi(): return dict(kapilar=kapilar(), olcu=olcu_sartname(), celik=celik_al(), fren_sema=fren_semasi())
if __name__ == "__main__": print(hepsi())
