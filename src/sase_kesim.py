"""Şase kesim listesi, boy (6 m) yerleşimi, kaynak dikişi ve sarf hesabı (A planı, v3.1).
Çalıştır: cad run src/sase_kesim.py → out/sase_kesim.json, out/sase_kesim_listesi.csv"""
import sys, json, csv, re
from pathlib import Path
import numpy as np
sys.path.insert(0, "src")
import sase_v3 as S
D, T = 30.0, 2.0; RHO = 2.70e-6; BOY = 6000.0; TESTERE = 3.0; UC_PAY = 5.0   # ağız (fishmouth) işleme payı / uç
X = S.X; MEM = S.MEM

def yon(k, nd):
    a, b = MEM[k]; o = b if a == nd else a; v = X[o] - X[nd]; return v / np.linalg.norm(v)
# düğüm → o düğüme uğrayan fiziksel borular
dugum_boru = {}
for i, p in enumerate(S.BORULAR):
    for k in p["uyeler"]:
        for nd in MEM[k]: dugum_boru.setdefault(nd, set()).add(i)

satir = []; dikis_top = 0.0; uc_sayisi = 0
for i, p in enumerate(S.BORULAR, 1):
    a, b = p["a"], p["b"]; L = float(np.linalg.norm(X[b] - X[a]))
    ucs = []
    for nd in (a, b):
        diger = [j for j in dugum_boru.get(nd, ()) if j != i - 1]
        if not diger: ucs.append((0, 0)); continue
        k_bu = next(k for k in p["uyeler"] if nd in MEM[k]); v = yon(k_bu, nd)
        # en dik komşu boruya göre ağız açısı ve geri çekme
        sins = []
        for j in diger:
            for k in S.BORULAR[j]["uyeler"]:
                if nd in MEM[k]:
                    w = X[MEM[k][1]] - X[MEM[k][0]]; w /= np.linalg.norm(w); sins.append(np.linalg.norm(np.cross(v, w)))
        s = max(max(sins), 0.35)
        geri = (D / 2) / s                                   # eksen düğümünden boru yüzeyine geri çekme
        dikis = np.pi * D / 2 * (1 + 1 / s)                  # semer kesişim eğrisi boyu (yaklaşık)
        ucs.append((geri, dikis))
    kes = L - sum(g for g, _ in ucs) + 2 * UC_PAY
    dk = sum(d for _, d in ucs); dikis_top += dk; uc_sayisi += sum(1 for g, _ in ucs if g)
    satir.append(dict(no=f"B{i:03d}", grup=p["grup"].split()[0], eksen_mm=round(L), kesim_mm=round(kes),
                      agiz_A=bool(ucs[0][0]), agiz_B=bool(ucs[1][0]), dikis_mm=round(dk)))

# boy yerleşimi: ilk uyan azalan (FFD)
parca = sorted([(r["kesim_mm"], r["no"]) for r in satir], reverse=True); boylar = []
for L, no in parca:
    for b in boylar:
        if b["kalan"] >= L + TESTERE: b["parcalar"].append(no); b["kalan"] -= L + TESTERE; break
    else: boylar.append(dict(parcalar=[no], kalan=BOY - L - TESTERE))
A = np.pi / 4 * (D**2 - (D - 2 * T)**2)
net = sum(r["kesim_mm"] for r in satir); eksen = sum(r["eksen_mm"] for r in satir)

# kaynaklı levha parçalar (malzeme listesinden)
SK = re.compile(r"^(cekme_kancasi|salincak_kulagi|toe_kulagi|amortisor_ust_braketi|kremayer_braketi|direksiyon_kolon_yatagi|kemer_kulagi|P2_kulak|P3_motor_kelepcesi|pedal_kutusu_taban|fren_motorlu_mc_braketi|fren_mekik_valf_braketi)")
levha = []; sac = []
for r in csv.DictReader(open("out/malzeme_listesi.csv", encoding="utf-8")):
    if SK.match(r["kod"]): levha.append(dict(kod=r["kod"], adet=int(r["adet"]), kg=float(r["kg_toplam"]), imalat=r["imalat"]))
    if r["kod"].startswith(("bolme_saci", "taban_saci")): sac.append(dict(kod=r["kod"], kg=float(r["kg_toplam"])))
levha_kg = sum(l["kg"] for l in levha); sac_kg = sum(s["kg"] for s in sac)
# kulak/braket dikişi: parça başına ~2 × 60 mm köşe kaynağı (çift taraf)
levha_dikis = sum(l["adet"] for l in levha) * 120

# sarf: köşe/semer kaynak, 2 mm et kalınlığı, a≈2,5 mm → kesit ~4 mm² (+%30 takviye), 4043 tel ρ 2,68 g/cm³
dikis_m = (dikis_top + levha_dikis) / 1000
tel_kg = dikis_m * 1000 * 4.0 * 1.3 * 2.68e-3 / 1000 * 1.2   # %20 fire
ark_dk = dikis_m * 1000 / 120                                 # TIG ~120 mm/dk (2 mm Al, el ile, gerçekçi ort.)
argon_L = ark_dk * 14 * 1.5                                   # 14 L/dk + ön/son gaz ve ayar payı
out = dict(
    boru=dict(olcu="Ø30×2 EN AW-6061-T6 dikişsiz/çekme boru (EN 754-7)", adet_parca=len(satir), eksen_toplam_m=round(eksen / 1000, 2),
              kesim_toplam_m=round(net / 1000, 2), boy_6m_gerekli=len(boylar), boy_6m_fire_m=round(sum(b["kalan"] for b in boylar) / 1000, 2),
              net_kg=round(net * A * RHO, 2), satin_alma_kg=round(len(boylar) * BOY * A * RHO, 2),
              en_uzun_mm=max(r["kesim_mm"] for r in satir), en_kisa_mm=min(r["kesim_mm"] for r in satir),
              agizli_uc=uc_sayisi, oneri_yedek_boy=2),
    levha=dict(parca_cesidi=len(levha), adet=sum(l["adet"] for l in levha), kg=round(levha_kg, 2)),
    sac=dict(kg=round(sac_kg, 2), not_="EN AW-5754-H22 1 mm, perçinli (kaynak yok)"),
    kaynak=dict(boru_dugum_dikis_m=round(dikis_top / 1000, 1), levha_dikis_m=round(levha_dikis / 1000, 1), toplam_m=round(dikis_m, 1),
                tel_4043_kg=round(tel_kg, 2), ark_suresi_saat=round(ark_dk / 60, 1), argon_L=round(argon_L), puntalama_dahil_toplam_is_saat=round(ark_dk / 60 * 4, 0)),
    boylar=boylar)
Path("out/sase_kesim.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
with open("out/sase_kesim_listesi.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(satir[0])); w.writeheader(); w.writerows(satir)
print(json.dumps({k: v for k, v in out.items() if k != "boylar"}, ensure_ascii=False, indent=1))
