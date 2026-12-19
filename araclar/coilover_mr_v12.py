"""Coilover seçenek A: alt amortisör bağlantısını salıncak pivotuna yaklaştırıp hareket oranını (MR) düşürmek — 550 lb/in yayla
2,1 Hz hedefi için gereken MR ve yeni noktalar [Hesap]. 19 Ara 2026. Çıktı: out/coilover_mr_v12.json"""
import json, importlib.util, numpy as np
spec = importlib.util.spec_from_file_location("s", "src/suspansiyon.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
D = json.load(open("out/susp_kinematik_v5.json")); KM = json.load(open("out/kutle_v11.json"))
K550 = 550 * 0.17513                                 # N/mm
HEDEF = {"on": 8.5, "arka": 11.18}                   # 350/475 lb/in ile tasarlanan teker oranları (N/mm) → ≈2,1 Hz
out = {}
for ad in ("on", "arka"):
    hp = {k: np.array(v, float) for k, v in D[ad]["hardpoint"].items()}
    if "coilover_onceki" in D[ad]: hp["SH_L"], hp["SH_U"] = np.array(D[ad]["coilover_onceki"]["SH_L"], float), np.array(D[ad]["coilover_onceki"]["SH_U"], float)
    k0 = S.Kose({kk: list(vv) for kk, vv in hp.items()}, ad); mr0 = S.mr(k0); L0 = np.linalg.norm(hp["SH_L"] - hp["SH_U"])
    mr_hedef = np.sqrt(HEDEF[ad] / K550)
    ax_a, ax_b = hp["LF"], hp["LR"]; u = (ax_b - ax_a) / np.linalg.norm(ax_b - ax_a)
    p = hp["SH_L"]; foot = ax_a + ((p - ax_a) @ u) * u; r = p - foot           # pivot eksenine dik kol
    def dene(f):                                     # 19 Ara düzeltme: göz yüksekliği (y) sabit, yalnız z boyunca pivota yaklaşır (kulak tabanı ile çakışmasın)
        h = {k: v.copy() for k, v in hp.items()}; h["SH_L"] = hp["SH_L"].copy(); h["SH_L"][2] = foot[2] + f * r[2]
        d = h["SH_L"] - hp["SH_U"]; h["SH_U"] = h["SH_L"] - d / np.linalg.norm(d) * L0          # üst nokta amortisör ekseni boyunca: statik boy aynı
        k = S.Kose({kk: list(vv) for kk, vv in h.items()}, ad); return S.mr(k), h
    lo, hi = 0.4, 1.0
    for _ in range(40):
        m = (lo + hi) / 2; v, _ = dene(m)
        lo, hi = (m, hi) if v < mr_hedef else (lo, m)
    mr1, h1 = dene((lo + hi) / 2)
    F0 = KM["frekans"][ad]["yaylanan_kose_kg"] * 9.81 / mr0 if "frekans" in KM else None
    out[ad] = dict(MR_simdi=round(mr0, 4), MR_hedef=round(mr_hedef, 4), MR_yeni=round(mr1, 4), alt_kol_orani=round((lo + hi) / 2, 3),
                   SH_L_eski=[round(x, 1) for x in hp["SH_L"]], SH_L_yeni=[round(x, 1) for x in h1["SH_L"]],
                   SH_U_eski=[round(x, 1) for x in hp["SH_U"]], SH_U_yeni=[round(x, 1) for x in h1["SH_U"]],
                   teker_orani_N_mm=round(K550 * mr1 ** 2, 2), teker_yolu_icin_strok_mm=round(51 / mr1, 1),
                   amortisor_kuvveti_artisi=round(mr0 / mr1, 3))
json.dump(out, open("out/coilover_mr_v12.json", "w"), ensure_ascii=False, indent=1); print(json.dumps(out, ensure_ascii=False, indent=1))
