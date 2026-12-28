"""Salıncak Rev F üretim dosyaları: A3 paftalar, parça STEP + DXF (şablonlar: salincak_sablon.py). cad run --with matplotlib --with scipy --with ezdxf araclar/salincak_cizim.py"""
import os, sys, json, numpy as np, build123d as bd; sys.path[:0] = ["src"]
import salincak_v13 as V, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, ezdxf; from matplotlib.backends.backend_pdf import PdfPages
K0 = "export/v13_RevD/5_SALINCAK"; [os.makedirs(f"{K0}/{a}", exist_ok=True) for a in ("STEP/kaynakli", "STEP/parca", "DXF")]
tr = lambda v, n=1: (f"{v:.{n}f}".rstrip("0").rstrip(".") if n else f"{v:.0f}").replace(".", ",").replace("-0", "0" if abs(v) < .05 else "-0")
NO = {("on", "alt"): ("SA-ON-ALT", "Ön alt salıncak"), ("on", "ust"): ("SA-ON-UST", "Ön üst salıncak"), ("arka", "alt"): ("SA-AR-ALT", "Arka alt salıncak"), ("arka", "ust"): ("SA-AR-UST", "Arka üst salıncak")}
SF = {("on", "alt"): "2,6", ("on", "ust"): "12", ("arka", "alt"): "2,0", ("arka", "ust"): "23"}; ozet = []
def cati(ad, ki):
    h = V.HP[ad]; P1, P2, J = [h[k] for k in (("LF", "LR", "LBJ") if ki == "alt" else ("UF", "UR", "UBJ"))]; X = np.array([1.0, 0, 0]); w = J - P1; w = w - X * (w @ X); H = np.linalg.norm(w); w /= H; n = np.cross(w, X); n = n if n[1] > 0 else -n
    return h, P1, P2, J, X, w, n, H
def izdus(s, o, u, v):
    """Paralel izdüşüm: u sağ, v yukarı; (görünür, gizli) çizgi noktaları."""
    import scipy.spatial as sp                                               # parça parça izdüşüm (bütünde HLR boru sınırlarını kaçırıyor); örtme 1 mm derinlik haritasıyla
    z = np.cross(u, v); c = o + z * 3000; R = [[], []]; tm = [q.tessellate(.3, .3) for q in s]; V3 = [np.array([[a.X, a.Y, a.Z] for a in w]) for w, _ in tm]; UV = [np.c_[(a - o) @ u, (a - o) @ v, (a - o) @ z] for a in V3]; TR = [np.array(t) for _, t in tm]
    mn = np.min([a[:, :2].min(0) for a in UV], 0) - 2; mx = np.max([a[:, :2].max(0) for a in UV], 0) + 2; Zb = np.full(tuple((mx - mn).astype(int) + 3), -1e9)
    for a, t in zip(UV, TR):
        for tri in a[t]:
            lo = np.floor(tri[:, :2].min(0) - mn).astype(int); hi = np.ceil(tri[:, :2].max(0) - mn).astype(int); xx, yy = np.meshgrid(np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1), indexing="ij"); qx, qy = xx + mn[0], yy + mn[1]
            A, B, C = tri[:, :2]; dt = (B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1])
            if abs(dt) < 1e-9: continue
            b = ((qx - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (qy - A[1])) / dt; c_ = ((B[0] - A[0]) * (qy - A[1]) - (qx - A[0]) * (B[1] - A[1])) / dt; ic = (b >= -1e-9) & (c_ >= -1e-9) & (b + c_ <= 1 + 1e-9)
            zz = tri[0, 2] + b * (tri[1, 2] - tri[0, 2]) + c_ * (tri[2, 2] - tri[0, 2]); Zb[xx[ic], yy[ic]] = np.maximum(Zb[xx[ic], yy[ic]], zz[ic])
    for a, q in zip(UV, s):
        vis, _ = q.project_to_viewport(tuple(map(float, c)), tuple(map(float, v)), tuple(map(float, o))); k2 = sp.cKDTree(a[:, :2])
        for e in vis:
            m = max(int(e.length / 2), 2) if e.geom_type == bd.GeomType.LINE else 40; w = np.array([[p.X, p.Y] for p in (e.position_at(t) for t in np.linspace(0, 1, m))]); _, ix = k2.query(w, k=min(6, len(a))); zt = a[ix, 2].max(1); g = np.round(w - mn).astype(int)
            zb = np.array([np.sort(Zb[max(i - 1, 0):i + 2, max(j - 1, 0):j + 2].ravel())[2] for i, j in g]); gz = zb > zt + 4.0
            for d_ in (0, 1): y = w.copy(); y[gz != bool(d_)] = np.nan; R[d_].append(y)
    return R
def ok(ax, a, b, y, dik=False, off=0, fs=9):
    a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2
    ax.annotate("", a, b, arrowprops=dict(arrowstyle="<->", lw=.8, shrinkA=0, shrinkB=0)); ax.text(m[0] + (off if dik else 0), m[1] + (0 if dik else off), y, ha="center", va="center", fontsize=fs, rotation=90 if dik else 0, bbox=dict(fc="w", ec="none", pad=1))
def cerceve(f, sayfa, no, ad, satir):
    f.add_artist(plt.Rectangle((.015, .02), .97, .96, fill=False, lw=1.2, transform=f.transFigure)); f.add_artist(plt.Rectangle((.70, .035), .275, .155, fill=False, lw=.8, transform=f.transFigure))
    for i, (a, b) in enumerate([("Parça", f"{no}  {ad}")] + satir + [("Durum", f"Rev F · 28.12.2026 · " + ("ONAYLI; K1–K2 BEKLER" if "ALT" in no or "SAC" in no else "İMALAT ONAYLI") + f" · {sayfa}")]): f.text(.708, .172 - .0235 * i, a, fontsize=8, color="#667", va="top"); f.text(.765, .172 - .0235 * i, b, fontsize=10 if i == 0 else 8.5, weight="bold" if i == 0 else None, va="top")
with PdfPages(f"{K0}/Salincak_RevF_paftalari.pdf") as pdf:
    for sy, ((ad, ki), (no, bas)) in enumerate(NO.items(), 1):
        h, P1, P2, J, X, w, n, H = cati(ad, ki); s = V.kol(ad, ki); PR = V.parcalar(ad, ki); Kq = V.KP[ad]; al = ki == "alt"; kg = s.volume * 7.85e-6; O = P1
        bd.export_step(s, f"{K0}/STEP/kaynakli/{no}_SOL.step"); m = s.mirror(bd.Plane.XY); m.label = no + "_SAG"; bd.export_step(m, f"{K0}/STEP/kaynakli/{no}_SAG.step"); at = lambda q: np.array([(q - O) @ X, (q - O) @ w, (q - O) @ n])
        for k, t, q, mm in PR:
            q.label = f"{no}-{k}"; bd.export_step(q, f"{K0}/STEP/parca/{no}-{k}.step")
        f = plt.figure(figsize=(16.5, 11.7)); jx, jy, _ = at(J); L12 = (P2 - P1) @ X
        ax = f.add_axes([.03, .22, .36, .72]); vis, hid = izdus([q for _, _, q, _ in PR], O, -X, w)                                 # plan: kol düzlemine dik, üstten
        sgn = np.sign(np.cross(-X, w) @ n); jx, L12 = -jx, -L12
        for q in vis: ax.plot(q[:, 0], q[:, 1], "k-", lw=.8)
        for q in hid: ax.plot(q[:, 0], q[:, 1], "--", c="#99a", lw=.35)
        bak = "üstten" if sgn > 0 else "alttan"; ax.set_title(f"Plan (kol düzlemine dik, {bak} bakış; sağ = aracın önü, yukarı = teker)", fontsize=9, color="#445")
        ax.plot([30, L12 - 30], [0, 0], "-.", c="#c22", lw=.7); ax.plot([jx], [jy], "+", c="#c22", ms=14); [ax.plot([q] * 2, [-28, 28], "-.", c="#c22", lw=.7) for q in (0, L12)]
        ok(ax, (0, -42), (L12, -42), f"{tr(-L12)} ±0,3", fs=11); ok(ax, (0, H + 34), (jx, H + 34), tr(-jx), fs=11); ax.plot([jx, jx], [jy + 16, H + 40], c="#889", lw=.4); ax.plot([0, 0], [28, H + 40], c="#889", lw=.4)
        ok(ax, (52, 0), (52, H), f"{tr(H)} ±0,3", True, fs=11); ax.plot([58, jx + 16], [H, H], c="#889", lw=.4)
        if al:
            sx, sz, sy_ = at(h["SH_L"]); sx = -sx; ax.plot([sx], [sz], "x", c="#246", ms=9); ok(ax, (L12 - 40, 0), (L12 - 40, sz), tr(sz), True, fs=11); ax.plot([sx, L12 - 46], [sz, sz], c="#246", lw=.4); ok(ax, (0, -62), (sx, -62), f"{tr(-sx)} (amortisör)", fs=9); ax.plot([sx, sx], [sz, -66], c="#246", lw=.4)
        ax.plot([-20, L12 - 20], [-68 if al else -50] * 2, alpha=0); ax.set_aspect("equal"); ax.axis("off"); ax.margins(.04)
        ax = f.add_axes([.40, .56, .29, .32]); vis, hid = izdus([q for _, _, q, _ in PR], O, w, n)                                  # yan görünüş: pivot ekseni boyunca
        for q in vis: ax.plot(q[:, 0], q[:, 1], "k-", lw=.8)
        ax.plot([-25, H + 25], [0, 0], "-.", c="#c22", lw=.7); kw, kn = Kq @ w, Kq @ n; aci = np.degrees(np.arctan2(kw, kn)); ax.plot([H - kw * 45, H + kw * 45], [-kn * 45, kn * 45], "-.", c="#c22", lw=.8); ax.text(H + kw * 48, kn * 48 + 4, f"rotil ekseni\n{tr(abs(aci))}° (yandan)", ha="center", fontsize=9, color="#c22")
        if al: ok(ax, (sz, 0), (sz, sy_), "", True); ax.plot([sz, sz - 30], [sy_, sy_ + 22], c="#246", lw=.5); ax.text(sz - 32, sy_ + 28, f"göz merkezi pivot düzleminden {tr(sy_)}", ha="center", fontsize=9, color="#246")
        ax.set_aspect("equal"); ax.axis("off"); ax.margins(.06); f.text(.545, .915, "Yan görünüş (pivot ekseni boyunca)", ha="center", fontsize=9, color="#445")
        T = [["", "x (arkaya)", "dışa (teker)", "yukarı", "eksen yönü (x; dışa; yukarı)"]]; yon = lambda e: "; ".join(tr(float(e @ q), 4) for q in (X, w, n))
        for a, p, e in [("Ön pivot", P1, X), ("Arka pivot", P2, X), ("Rotil", J, Kq)] + ([("Amortisör gözü", h["SH_L"], V.SC.goz_ekseni(h["SH_U"], h["SH_L"]))] if al else []): T.append([a] + [tr(v, 2) for v in at(p)] + [yon(e)])
        ax = f.add_axes([.40, .37, .29, .16]); ax.axis("off"); ax.set_title("Kaynak mastarı koordinatları (sol kol; sıfır: ön pivot merkezi, mm)", fontsize=9, color="#445"); t = ax.table(T, loc="upper center", cellLoc="center", colWidths=[.2, .14, .16, .12, .38]); t.auto_set_font_size(False); t.set_fontsize(8.5); t.scale(1, 1.45)
        T = [["Poz", "Parça", "Malzeme", "kg"]] + [[k, t_, mm.split(" (")[0].replace(" dikişsiz", ""), tr(q.volume * 7.85e-6, 3)] for k, t_, q, mm in PR]
        ax = f.add_axes([.705, .50, .27, .44]); ax.axis("off"); ax.set_title("Parça listesi (1 kol)", fontsize=9, color="#445"); t = ax.table(T, loc="upper center", cellLoc="left", colWidths=[.09, .56, .22, .13]); t.auto_set_font_size(False); t.set_fontsize(8.2); t.scale(1, 1.55)
        N = ["1 SOL + 1 SAĞ. Sağ kol ayna simetriktir (STEP: _SAG).", "Sıra: borular ve kovan → yuvalar mastarda → uç tapaları → plaka/kulak. Önce puntala, ölç, sonra çapraz sırayla kaynat.", "TIG, dolgu ER70S-6 ya da eşdeğeri. Boru ve yuvalar a3 çepeçevre; uç tapası–rotil yuvası a4, tam nüfuziyet hedefi.",
             "Ø19 H7 yuvalar kaynaktan ÖNCE Ø18,7 bırakılır, kaynaktan SONRA H7'ye raybalanır; segman kanalları (Ø20 H12 × 1,1 H13, aralık 6) tornada.", "Pivot yuvaları eşeksenliliği Ø0,1; rotil konumu ±0,3.", "Yatak GE 10 E + 2 × DIN 472-19×1. Penetrant kontrol, sonra boya; yuva içleri boyanmaz, açık boru uçları kapatılır."]
        if al: N[3:3] = ["K1–K2 KULAKLARI AMORTİSÖR ELDE ÖLÇÜLMEDEN KESİLMEZ/KAYNATILMAZ: iç aralık (şimdi 23) ve delik (şimdi Ø10,5) göz burcuna göre kesinleşir.", "AMORTİSÖR KULAĞI: a4, dış yüz boydan ve UÇLARDA KULAĞIN ÇEVRESİNİ DÖNER (iç yüzde uçlardan 11 mm). Cıvata başı altında 20 mm boşluk. Bu dönüş yapılmazsa emniyet 2'nin altına düşer.", "KOVAN (H): bacağa kaynaktan önce geçer; geçmezse içi honlanır. Pivot ucu şablondan 3 mm kısa kesilir: tek dikiş (a5) yuvayı, bacağı ve kovanı birlikte tutar. Öbür ucu a3 çepeçevre.", "Taban plakası iki parça: kovanın iki yanına oturur, üst ve alttan kaynatılır; oturma yüzü R15 taşlanır.", "Amortisör alt cıvatası M10×55 İMBUS 10.9 + nyloc; başı aracın önüne bakar (altıgen baş plakaya değer)."]
        f.text(.035, .195, "NOTLAR", fontsize=10, weight="bold", va="top"); f.text(.035, .18, "\n".join(f"{i + 1}. {q}" for i, q in enumerate(N)), fontsize=8.6 if not al else 7.1, va="top", linespacing=1.32)
        cerceve(f, f"{sy}/6", no, bas, [("Kütle", f"{tr(kg, 2)} kg (1 kol)"), ("Emniyet", f"{SF[ad, ki]} kat [Hesap: 3 g + fren / viraj; akma 355]"), ("Tolerans", "ISO 2768-m, kaynak ISO 13920-A"), ("Malzeme", "E355+N boru, S355J2 plaka ve torna")]); pdf.savefig(f); plt.close(f); ozet.append((no, kg, PR)); print(no, round(kg, 3), "açı", round(aci, 2), bak)
    # 5: torna parçaları
    f = plt.figure(figsize=(16.5, 11.7)); G = f.add_gridspec(2, 3, left=.05, right=.97, top=.90, bottom=.24, hspace=.3, wspace=.15)
    def kesit(ax, prof, bas):                                                                                # prof: [(x, dış r, iç r)] basamak
        for (a, b, R, r) in prof:
            for q in (1, -1): ax.add_patch(plt.Polygon([(a[0], q * r), (b[0], q * r), (b[0], q * b[1]), (a[0], q * a[1])], fc="#eef1f5", ec="k", hatch="///", lw=1))
        x0, x1 = prof[0][0][0], prof[-1][1][0]; ax.plot([x0 - 4, x1 + 4], [0, 0], "-.", c="#c22", lw=.8); ax.set_title(bas, fontsize=10); ax.set_aspect("equal"); ax.axis("off"); return x0, x1
    for i, (D, L, t) in enumerate(((27, 20, "R rotil yuvası · 8 adet (S355J2)"), (30, 36, "B alt salıncak pivot yuvası · 8 adet (S355J2)"), (27, 36, "B üst salıncak pivot yuvası · 8 adet (S355J2)"))):
        ax = f.add_subplot(G[0, i]); hL = L / 2; pr = []
        for a, b, r in ((-hL, -4.1, 9.5), (-4.1, -3, 10), (-3, 3, 9.5), (3, 4.1, 10), (4.1, hL, 9.5)): pr.append(((a, D / 2), (b, D / 2), D / 2, r))
        kesit(ax, pr, t); ok(ax, (-hL, -D / 2 - 5), (hL, -D / 2 - 5), f"{L} ±0,1", fs=11); ax.text(0, D / 2 + 3, f"Ø{D} · iç Ø19 H7 (son işlem kaynaktan sonra)", ha="center", fontsize=10); ax.text(0, 0, "2 × kanal Ø20 H12 × 1,1 H13\niç aralık 6 (ortalı)", ha="center", va="center", fontsize=9, bbox=dict(fc="w", ec="none")); ax.set_xlim(-26, 26); ax.set_ylim(-27, 24)
    for i, (D, id_, rs, t) in enumerate(((25, 18, 48, "T ön alt uç tapası · 4 adet"), (25, 18, 40, "T arka alt uç tapası · 4 adet"), (20, 16, 38, "T ön üst uç tapası · 4 adet (arka üst: 36, 4 adet)"))):
        ax = f.add_subplot(G[1, i]); r2 = 31 + (D / 2 - 7.5) * 1.4; kesit(ax, [((5, 7.5), (31, 7.5), 0, 0), ((31, 7.5), (r2, D / 2), 0, 0), ((r2, D / 2), (rs, D / 2), 0, 0), ((rs, id_ / 2), (rs + 18, id_ / 2), 0, 0)], t)
        ax.text(17, 10, "Ø15", ha="center", fontsize=11); ax.text((r2 + rs) / 2, D / 2 + 2, f"Ø{D}", ha="center", fontsize=11); ax.text(rs + 9, id_ / 2 + 2, f"Ø{id_} −0,1/−0,2\n(boruya geçer)", ha="center", fontsize=10)
        y = -D / 2 - 4; ok(ax, (0, y), (31, y), "31", fs=10); ok(ax, (0, y - 6), (rs, y - 6), f"{rs} (rotil merkezinden)", fs=10); ok(ax, (rs, y), (rs + 18, y), "18", fs=10); ax.plot([0], [0], "+", c="#c22", ms=14); ax.set_xlim(-6, 72); ax.set_ylim(-28, 22)
    f.text(.05, .20, "T parçaları S355J2 çubuk, konik geçiş 31'den sonra düzgün, Ra 1,6, basamak dibi R1. Uç tarafı (sol) rotil yuvasının Ø27 silindirine balık ağzı işlenir (parmak freze Ø27,\neğim paftadaki rotil ekseni); iki tapa birbirine değdiği yerde ikincisi birinciye göre kesilir. Hazır biçimler STEP/parca klasöründe (…-T1, …-T2).", fontsize=10, va="top"); f.text(.5, .95, "Salıncak torna parçaları", ha="center", fontsize=15, weight="bold"); cerceve(f, "5/6", "SA-TORNA", "Yuvalar ve uç tapaları", [("Tolerans", "ISO 2768-m"), ("Malzeme", "S355J2 çubuk / boru")]); pdf.savefig(f); plt.close(f)
    # 6: sac parçalar 1:1 + DXF
    f = plt.figure(figsize=(16.5, 11.7)); ax = f.add_axes([.02, .19, .96, .75]); ax.set_xlim(0, .96 * 419.1); ax.set_ylim(-9, .75 * 297.2 - 9); ax.axis("off"); cx = 6; cy = 126
    for no, kg, PR in ozet:
        ad, ki = next(k for k, v in NO.items() if v[0] == no)
        for k, t, q, mm in PR:
            if k[0] not in "KPG": continue
            if k[0] == "P": pl = bd.Plane(origin=(q.center().X, V.Y0 + V.T_P - .05, q.center().Z), x_dir=(1, 0, 0), z_dir=(0, -1, 0)); kal = V.T_P
            elif k[0] == "K":
                e = V.SC.goz_ekseni(V.HP[ad]["SH_U"], V.HP[ad]["SH_L"]); o = V.HP[ad]["SH_L"] + e * (11.5 + V.T_K / 2) * (1 if k == "K2" else -1); pl = bd.Plane(origin=tuple(o), x_dir=tuple(V.bi(np.cross([0, 1, 0], e))), z_dir=tuple(e)); kal = V.T_K
            else:
                _, P1, P2, J, X, w, n, H = cati(ad, ki); pl = bd.Plane(origin=tuple(J), x_dir=tuple(X), z_dir=tuple(n)); kal = 3.0
            fc = q & bd.Solid.extrude(bd.Face.make_rect(900, 900, pl), pl.z_dir * .02); fc = max((a for a in fc.faces() if abs(a.normal_at().dot(pl.z_dir)) > .99), key=lambda a: a.area); W = [np.array([[(v := pl.to_local_coords(e_.position_at(t_))).X, v.Y] for e_ in wi.order_edges() for t_ in (np.linspace(0, 1, 2 if e_.geom_type == bd.GeomType.LINE else 40)[:-1])]) for wi in [fc.outer_wire()] + (list(fc.inner_wires()) if k[0] == 'K' else [])]
            mn, mx = W[0].min(0), W[0].max(0); W = [a - mn for a in W]; b = mx - mn; dx = ezdxf.new("R2010"); dx.units = 4; ms = dx.modelspace(); [ms.add_lwpolyline(a.tolist(), close=True) for a in W]; dx.saveas(f"{K0}/DXF/{no}-{k}_{kal:.0f}mm_S355_1sol1sag.dxf")
            if cx + b[0] > 392: cx, cy = 6, cy - 113
            for a in W: ax.plot(*np.vstack([a, a[:1]]).T.__add__(np.array([[cx], [cy - 10]])), "k-", lw=.9)
            ax.text(cx + b[0] / 2, cy - 17, f"{no[3:]}-{k} · {kal:.0f} mm\n{tr(b[0])}×{tr(b[1])}", ha="center", va="top", fontsize=7.5); cx += b[0] + 16
    f.text(.5, .95, "Salıncak sac parçaları, 1:1 (A3'e %100 basılırsa)", ha="center", fontsize=15, weight="bold"); f.text(.035, .17, "Her parçadan 1 sol + 1 sağ (sağ, sacı ters çevirerek aynı DXF'ten çıkar). S355J2. Konturlar DXF klasöründe.\nG üçgeninin sivri ucu sığmazsa kısaltılır, arası kaynakla dolar.\nP plakalarının kovan ve boru oturma yüzleri lazerden sonra taşlanır (R15 kovan; bağ borusu R10 ön, R12,5 arka; payanda R10).\nK kulaklarının tabanı plakaya göre birkaç derece eğiktir, ağız kaynak öncesi alıştırılır.\nØ10,5 delikler matkapla açılır; kaynakta iki kulak M10 mil ve 23 mm ara parça ile hizalanır.", fontsize=9.5, va="top", linespacing=1.4)
    cerceve(f, "6/6", "SA-SAC", "Kulak, plaka, takviye", [("Tolerans", "ISO 2768-m, lazer ±0,1"), ("Malzeme", "S355J2")]); pdf.savefig(f); plt.close(f)
