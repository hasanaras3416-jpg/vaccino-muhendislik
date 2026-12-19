"""Arka aks mili zinciri v2 (2 Ara 2026): gerçek mafsal boylarıyla yerleşim, kinematik + dayanım.
Zincir (sol; sağ ayna): diferansiyel yan dişlisi ─ iç saplama (orijinal mil, Ø20 kamalı, aks ağzı 20 mm [Beyan]) ─ İÇ KARDAN (DIN 808 tipi,
iğne yataklı, delik 20) ─ kayar kamalı ara mil (DIN ISO 14 6×16×20, 42CrMo4) ─ kayar kovan ─ DIŞ KARDAN ─ dış saplama: kamalı 6×23×28
(göbek flanşı deliği Ø28, v2) + M20×1,5 taçlı somun + kopilya.
Mafsal: delik 20, gövde Ø40, boy 104 [Katalog örneği, DIN 808 iğne yataklı — tedarikçi kataloğundan doğrulanacak]."""
import json, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("s", "src/suspansiyon.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
D = json.load(open("out/susp_kinematik.json")); k = S.Kose(D["arka"]["hardpoint"], "arka")
XA, YA = 2475.0, 115.0
KECE_Z, AGIZ = 61.0, 20.0                 # keçe yüzü (122/2), aks ağzı (Beyan)
MAF_L, MAF_D = 82.0, 42.0                 # mafsal toplam boy, gövde çapı — 19 Ara: DIN 808 iğneli tekli 20/42/82 [Ürün: norelem 23406-20082] (önce 104/40)
FLANS_Z = 440.0                           # göbek flanşı mil kısmının iç ucu (göbek v2)
Z_IC = KECE_Z + AGIZ + 3.0 + MAF_L / 2          # iç mafsal göbeği aks ağzının (20 mm) 3 mm dışında başlar → 136
Z_DIS = FLANS_Z - 3.0 - MAF_L / 2               # dış mafsal göbeği flanşın 3 mm önünde biter → 385
def tarama():
    rows = []
    I = np.array([XA, YA, Z_IC])
    for dy in (-25, -20, -10, 0, 10, 20):
        p = k.poz(k.alfa_for(dy)); O = p["T"](np.array([XA, YA, Z_DIS])); ax = p["R"] @ np.array([0, 0, 1.0])
        v = O - I; L = np.linalg.norm(v); u = v / L
        rows.append(dict(hareket=dy, mafsal_arasi_mm=round(L, 2), ic_aci=round(float(np.degrees(np.arccos(abs(u[2])))), 2),
                         dis_aci=round(float(np.degrees(np.arccos(abs(u @ ax)))), 2)))
    L0 = [r for r in rows if r["hareket"] == 0][0]["mafsal_arasi_mm"]
    for r in rows: r["dalma_mm"] = round(r["mafsal_arasi_mm"] - L0, 2)
    return L0, rows
L0, rows = tarama()
# ---------------- dayanım
T_motor_tepe = 64.0 / 2         # N·m/teker [VARSAYIM: SEM-G4 20 A tepe ≈ 3× nominal toplam]
T_kayma = 1.0 * (111.2 / 2 * 9.81) * 0.274   # μ=1, arka teker statik yükü (kütle tablosu), yüklü R
def tau(T, d): return 16 * T * 1000 / (np.pi * d ** 3)
RP, TAU_Y = 650.0, 650 / np.sqrt(3)          # 42CrMo4 QT
def kama_basinc(T, D, d, n, L):             # DIN ISO 14 düz yanlı kama, taşıma oranı 0,75
    dm, h = (D + d) / 2, (D - d) / 2; return 2 * T * 1000 / (dm * h * L * n * 0.75)
E, rho, dmil, Lmil = 210e3, 7.85e-9, 20.0, L0
I_ = np.pi * dmil ** 4 / 64; A_ = np.pi * dmil ** 2 / 4
w_kritik = (np.pi ** 2 / (Lmil ** 2)) * np.sqrt(E * I_ / (rho * A_))   # rad/s (mm, N, t)
sonuc = dict(
    yerlesim=dict(ic_mafsal_z=Z_IC, dis_mafsal_z=Z_DIS, mafsal_merkezleri_arasi_mm=L0, mafsal=dict(delik=20, govde_cap=MAF_D, boy=MAF_L)),
    kinematik=rows,
    maks_aci_derece=max(max(r["ic_aci"], r["dis_aci"]) for r in rows),
    dalma_araligi_mm=[min(r["dalma_mm"] for r in rows), max(r["dalma_mm"] for r in rows)],
    hiz_dalgalanmasi_tek_mafsal_yuzde=round(100 * (1 / np.cos(np.radians(max(r["ic_aci"] for r in rows))) - 1), 2),
    tork=dict(motor_tepe_teker_Nm=T_motor_tepe, kayma_siniri_teker_Nm=round(T_kayma, 1)),
    gerilmeler_MPa={
        "ara mil Ø20 gövde, kayma sınırında": round(tau(T_kayma, 20), 1),
        "ara mil kama kökü Ø16 (6×16×20), kayma sınırında": round(tau(T_kayma, 16), 1),
        "ara mil kama kökü Ø16, motor tepe torkunda": round(tau(T_motor_tepe, 16), 1),
        "dış saplama kama kökü Ø23 (6×23×28), kayma sınırında": round(tau(T_kayma, 23), 1)},
    akma_kayma_MPa=round(TAU_Y, 0),
    SF_akma_kayma_siniri=round(TAU_Y / tau(T_kayma, 16), 2),
    kama_yuzey_basinci_MPa={
        "kayar kama 6×16×20, temas 60 mm, kayma sınırında": round(kama_basinc(T_kayma, 20, 16, 6, 60), 1),
        "kayar kama, motor tepe torkunda (kayarken sınır ≈20)": round(kama_basinc(T_motor_tepe, 20, 16, 6, 60), 1),
        "flanş kaması 6×23×28, temas 30 mm, kayma sınırında (sınır ≈100)": round(kama_basinc(T_kayma, 28, 23, 6, 30), 1)},
    kritik_devir_rpm=round(w_kritik * 60 / (2 * np.pi)), calisma_devri_rpm=450,
    yorulma_notu="Burulma yorulması: motor tepe torkunda kama kökü 40 MPa; 42CrMo4 QT burulma yorulma sınırı ≈ 270 MPa / Kt(≈2) ≈ 135 MPa → SF ≈ 3,4")
json.dump(sonuc, open("out/aks_mili_v2.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(sonuc, ensure_ascii=False, indent=1))
