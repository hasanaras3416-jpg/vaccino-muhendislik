"""Sürücü oturma basıncı ve yük paylaşımı [Ölçüm, model varsayımlarıyla].
Mesh: ekibin 174 cm sürücüsü (input/surucu), sürücü 70 kg (Madde 20). Kollar ADC duruşunda (kucakta).
Model: iki rijit gövde, kalça ekleminde serbest mafsal (gevşek kas):
  Gövde = baş+kask, gövde, kollar (Dempster 47,0 kg) — oturak (X≥1450: kalça/oturma kemikleri) + sırtlık
  Bacaklar = uyluklar + bacak/ayak (23,0 kg) — oturak (X<1450: uyluk altı) + topuklar
Temas: yüzey başına doğrusal yay (Winkler), yalnız basınç (aktif küme), sürtünme yok, kemer yükü yok. İki koltuk tipi:
  A) kontur (kalıp) koltuk: koltuk vücuda birebir oturur (açıklık 0), basınç dağılımı rijitlikten bağımsız
  B) düz kabuk koltuk: düz oturak (önü 12° yukarı) + düz sırtlık; etkin katman doku+köpük ≈40 mm, k ≈ 0,0025 N/mm³ [VARSAYIM]"""
import json, sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, "src")
import ic_donanim as ID
G_ = 9.81; M_SURUCU = 70.0; X_AYIR = 1450.0; HIP = np.array([ID.HIP[0], ID.HIP[1]])
surum = sys.argv[1] if len(sys.argv) > 1 else "adc"
d = np.load(f"input/surucu/surucu_{surum}.npz")
V, F, ADI = [], [], []
for k in sorted({x.split("__")[0] for x in d.files}):
    if k.startswith(("Helmet", "Emblem", "SafetyDevices")): continue
    v, f = d[f"{k}__v"], d[f"{k}__f"]; o = sum(len(x) for x in V); V.append(v); F.append(f + o); ADI += [k] * len(f)
V = np.vstack(V); F = np.vstack(F); ADI = np.array(ADI)
cr = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); alan = np.linalg.norm(cr, axis=1) / 2
n = cr / np.maximum(np.linalg.norm(cr, axis=1), 1e-12)[:, None]; c = V[F].mean(1)
alt = (c[:, 1] < 45) & (np.abs(c[:, 2]) < 150) & (c[:, 0] > 1400) & (c[:, 0] < 1600)
if np.average(n[alt, 1], weights=alan[alt]) > 0: n = -n
PP = ID.KOLTUK_PROFIL; sirt_pp = PP[PP[:, 0] > 1590]
sirt_x = np.interp(c[:, 1], sirt_pp[:, 1], sirt_pp[:, 0])
gen = np.abs(c[:, 2]) < 220
BOLGE = {"oturak_kalca": (c[:, 0] >= X_AYIR) & (c[:, 0] < 1600) & (n[:, 1] < -0.3) & gen & (c[:, 1] < 130),
         "oturak_uyluk": (c[:, 0] > 1355) & (c[:, 0] < X_AYIR) & (n[:, 1] < -0.3) & gen & (c[:, 1] < 130),
         "sirtlik": (c[:, 1] > 120) & (c[:, 1] < 520) & (n[:, 0] > 0.3) & (c[:, 0] > sirt_x - 30) & (np.abs(c[:, 2]) < 180),
         "topuklar": (ADI == "shoes06") & (n[:, 1] < -0.5) & (c[:, 1] < 60)}
BOLGE["sirtlik"] &= ~BOLGE["oturak_kalca"]
GOVDE_ICI = {"oturak_kalca": 0, "sirtlik": 0, "oturak_uyluk": 1, "topuklar": 1}
# segment kütleleri → iki gövdenin kütle/AM'si
seg = [(k["kg"], ID.kalem_ozellik(k)[0][:2], k["ad"]) for k in ID.K if k["ad"].startswith("surucu_")]
grp = lambda ad: 1 if ("uyluk" in ad or "bacak" in ad) else 0
mb = [sum(s[0] for s in seg if grp(s[2]) == g) for g in (0, 1)]
cgb = [sum(s[0] * s[1] for s in seg if grp(s[2]) == g) / mb[g] for g in (0, 1)]
olc = M_SURUCU / sum(mb); mb = [m * olc for m in mb]
# düz koltuk düzlemleri (B)
cf = np.polyfit(sirt_pp[:, 1], sirt_pp[:, 0], 1); nb = np.array([1.0, -cf[0]]); nb /= np.linalg.norm(nb)
ALFA = np.radians(12.0)    # düz oturak önü 12° yukarı (sürtünmesiz düz oturakta yatık sürücü öne kayar: denge yok)
n_ot = -np.array([np.sin(ALFA), np.cos(ALFA)])   # gövdenin dış normali (oturağa doğru)
def gap_ot(r): return -(r[:, :2] @ n_ot)          # düzleme olan uzaklık (sabit sonradan kaydırılır)
_m = BOLGE["oturak_kalca"] | BOLGE["oturak_uyluk"]; G_OT0 = gap_ot(c[_m]).min()
Y_TOP = float(c[BOLGE["topuklar"], 1].min())
def gap_duz(ad, r):
    if ad.startswith("oturak"): return gap_ot(r) - G_OT0
    if ad == "topuklar": return r[:, 1] - Y_TOP
    return ((cf[0] * r[:, 1] + cf[1]) - r[:, 0]) * nb[0]
g_s = gap_duz("sirtlik", c[BOLGE["sirtlik"]]); cf[1] -= g_s.min() / nb[0]

def coz(tip, g_vec=(0, -1), K=1.0):
    """Toplam potansiyel enerji minimumu (dışbükey): E(q) = Σ ½·K·A·max(δ,0)² − Σ W_b·u_b(AM_b).
    q = [ux, uy, θ0, θ1]: gövdenin AM'sinin yer değiştirmesi ve dönüşü, bacakların kalça etrafında dönüşü
    (kalça mafsalı uyumluluğu bu parametrelemeyle kendiliğinden sağlanır). Yarı-düzgün Newton + geri adımlı çizgi araması."""
    W = [mb[b] * G_ * np.array(g_vec, float) for b in (0, 1)]
    rh0 = HIP - cgb[0]
    def nokta_J(b, r):              # r noktasının yer değiştirmesi = Jx·q, Jy·q
        if b == 0:
            rr = r - cgb[0]
            Jx = np.c_[np.ones(len(r)), np.zeros(len(r)), -rr[:, 1], np.zeros(len(r))]
            Jy = np.c_[np.zeros(len(r)), np.ones(len(r)), rr[:, 0], np.zeros(len(r))]
        else:
            rr = r - HIP
            Jx = np.c_[np.ones(len(r)), np.zeros(len(r)), -rh0[1] * np.ones(len(r)), -rr[:, 1]]
            Jy = np.c_[np.zeros(len(r)), np.ones(len(r)), rh0[0] * np.ones(len(r)), rr[:, 0]]
        return Jx, Jy
    rows = []; gs = []; Ks = []; kim = []
    for ad, m_ in BOLGE.items():
        idx = np.where(m_)[0]; b = GOVDE_ICI[ad]
        if tip == "kontur": npl = n[idx, :2]; g = np.zeros(len(idx))
        else:
            npl = np.tile(n_ot if ad.startswith("oturak") else (np.array([0, -1.0]) if ad == "topuklar" else nb), (len(idx), 1)); g = gap_duz(ad, c[idx])
        Jx, Jy = nokta_J(b, c[idx, :2])
        rows.append(npl[:, :1] * Jx + npl[:, 1:2] * Jy); gs.append(g); Ks.append(K * alan[idx]); kim += [(ad, i, tuple(-npl[j])) for j, i in enumerate(idx)]
    J = np.vstack(rows); g = np.concatenate(gs); Kv = np.concatenate(Ks)
    Fext = np.zeros(4)
    for b in (0, 1):
        Jx, Jy = nokta_J(b, cgb[b][None]); Fext += W[b][0] * Jx[0] + W[b][1] * Jy[0]
    E = lambda q: 0.5 * (Kv * np.maximum(J @ q - g, 0) ** 2).sum() - Fext @ q
    q = np.zeros(4)
    for it in range(2000):
        dl = J @ q - g; a_ = dl > 0
        gr = J[a_].T @ (Kv[a_] * dl[a_]) - Fext
        H = J[a_].T @ (Kv[a_, None] * J[a_]) + 1e-9 * np.eye(4) * max(1.0, Kv.mean())
        step = -np.linalg.solve(H, gr); t = 1.0; e0 = E(q)
        while E(q + t * step) > e0 + 1e-4 * t * (gr @ step) and t > 1e-8: t *= 0.5
        q = q + t * step
        if np.linalg.norm(gr) < 1e-9 * (1 + np.abs(Fext).sum()): break
    dl = np.maximum(J @ q - g, 0); p = Kv / np.repeat([1.0], len(Kv)) * dl / np.concatenate([alan[np.where(m_)[0]] for m_ in BOLGE.values()])
    sonuc, pmap = {}, np.zeros(len(c)); k0 = 0; Fb = {0: np.zeros(2), 1: np.zeros(2)}
    for ad, m_ in BOLGE.items():
        idx = np.where(m_)[0]; sl = slice(k0, k0 + len(idx)); k0 += len(idx)
        pk = p[sl]; pmap[idx] = pk
        dirs = np.array([kim[i][2] for i in range(sl.start, sl.stop)]).reshape(-1, 2)
        Fv = ((pk * alan[idx])[:, None] * dirs).sum(0); Fb[GOVDE_ICI[ad]] += Fv; ak = pk > 0
        sonuc[ad] = dict(dusey_N=round(float(Fv[1]), 1), boyuna_N=round(float(Fv[0]), 1), kuvvet_N=round(float(np.hypot(*Fv)), 1),
                         agirlik_yuzde=round(float(100 * Fv[1] / (M_SURUCU * G_)), 1), temas_alani_cm2=round(float(alan[idx][ak].sum() / 100)),
                         ort_kPa=round(float((pk * alan[idx]).sum() / max(alan[idx][ak].sum(), 1e-9) * 1000), 2), tepe_kPa=round(float(pk.max() * 1000), 1))
        if tip != "kontur": sonuc[ad]["cokme_maks_mm"] = round(float(dl[sl].max()), 1)
    H_bacak = -(Fb[1] + W[1])
    sonuc["kalca_eklem_kuvveti_bacaga_N"] = np.round(H_bacak, 1).tolist()
    sonuc["denge_hatasi_N"] = round(float(np.linalg.norm(Fb[0] + Fb[1] + W[0] + W[1])), 3)
    sonuc["toplam_dusey_N"] = round(float(Fb[0][1] + Fb[1][1]), 1)
    return sonuc, pmap

out = dict(surum=surum, surucu_kg=M_SURUCU, govde_kg=round(mb[0], 1), bacak_kg=round(mb[1], 1),
           govde_AM=np.round(cgb[0], 1).tolist(), bacak_AM=np.round(cgb[1], 1).tolist(), kalca=HIP.tolist())
A_, pA = coz("kontur", K=1.0)
B_, pB = coz("duz", K=0.0025)
out["A_kontur_koltuk_1g"] = A_; out["B_duz_kabuk_12derece_doku_kopuk_40mm_1g"] = B_
koltuk = lambda r: M_SURUCU * G_ - r["topuklar"]["dusey_N"] + 3.0 * G_
out["koltuk_baglantilarina_dusey_N"] = {"A_1g": round(koltuk(A_), 1), "A_3g_cukur": round(3 * koltuk(A_), 1), "B_1g": round(koltuk(B_), 1), "B_3g_cukur": round(3 * koltuk(B_), 1)}
fig, axs = plt.subplots(2, 2, figsize=(17, 11))
for row, (ttl, pm) in enumerate((("A) kontur koltuk", pA), ("B) düz kabuk (oturak 12°), doku+köpük 40 mm", pB))):
    kp = pm * 1000; mm_ = kp > 0
    for ax, (i, j, yon) in zip(axs[row], ((0, 1, "yandan"), (0, 2, "alttan"))):
        ax.scatter(c[~mm_, i], c[~mm_, j], s=0.4, c="#d1d5db")
        sc = ax.scatter(c[mm_, i], c[mm_, j], s=5, c=kp[mm_], cmap="inferno_r", vmin=0)
        ax.set_aspect("equal"); ax.invert_xaxis(); ax.grid(alpha=.3); ax.set_title(f"{ttl} — {yon}, 1 g, {M_SURUCU:.0f} kg", fontsize=10)
        ax.set_xlabel("X (mm)  ← ön"); ax.set_ylabel("Y (mm)" if j == 1 else "Z (mm)")
    fig.colorbar(sc, ax=axs[row], label="basınç (kPa)", shrink=.85)
fig.savefig(f"out/oturma_basinci_{surum}.png", dpi=110, bbox_inches="tight")
json.dump(out, open(f"out/oturma_basinci_{surum}.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
