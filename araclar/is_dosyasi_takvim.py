"""İş dosyası takvimi (Ocak 2027): rapor_plan_sekil verisi, Türkçe ay adı, güncel etiket. uv run --with matplotlib,numpy python3 araclar/is_dosyasi_takvim.py"""
import sys, datetime as dt; sys.path[:0] = ["araclar", "src"]
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.dates as md, rapor_plan_sekil as R
D = dt.date; AY = "Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara".split()
G = [(a, b.replace("Tasarım dondurma (V12 ✓)", "Tasarım (V12 → V13 ✓)").replace("fren MC2, ", "fren, "), c, d if "V12" not in b else type(d)(2027, 1, 1) if not hasattr(d, "hour") else type(d)(2027, 1, 1)) for a, b, c, d in R.GOREVLER]
fig, ax = plt.subplots(figsize=(11.6, 6.1)); y = 0; yt, yl, son = [], [], None; X = md.date2num
for dep, i, a, b in G:
    if son and dep != son: y += .5
    son = dep; ax.barh(y, (b - a).days + 1, left=X(a), height=.66, color=R.DRENK[dep]); yt.append(y); yl.append(i); y += 1
for n, (k, ad, t) in enumerate(R.KAPILAR): ax.axvline(X(t), color=R.KIRMIZI, lw=.8, ls=(0, (3, 3)), alpha=.7); ax.text(X(t), -1 - 1.25 * (n % 2), f"{k} {ad}", ha="center", va="bottom", fontsize=8, color=R.KIRMIZI, weight="bold", bbox=dict(fc="white", ec="none", pad=.5))
b = X(D(2027, 1, 2)); ax.axvline(b, color="#111", lw=1.6); ax.text(b, y + .9, "bugün", ha="center", fontsize=8.5, weight="bold"); ax.set_yticks(yt); ax.set_yticklabels(yl, fontsize=8.3); ax.set_ylim(y + 1, -3.3)
m = [D(2026, 12, 1)] + [D(2027, k, 1) for k in range(1, 7)]; ax.set_xticks([X(q) for q in m]); ax.set_xticklabels([f"{AY[q.month - 1]} {q.year % 100}" for q in m], fontsize=9); ax.set_xlim(X(D(2026, 12, 1)), X(D(2027, 6, 5))); ax.grid(axis="x", alpha=.25); ax.grid(axis="y", visible=False); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
ax.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in R.DRENK.values()], list(R.DRENK), loc="upper center", bbox_to_anchor=(.4, -.05), ncol=6, frameon=False, fontsize=8.5)
fig.savefig("pr/is_dosyasi/gorsel/takvim_ocak.png", dpi=190, bbox_inches="tight", facecolor="white"); print("ok")
