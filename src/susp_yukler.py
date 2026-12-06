"""Köşe yükleri → salıncak/rot/mafsal kuvvetleri, boru gerilmeleri, burkulma; yay/amortisör seçimi.
Malzeme salıncak: E355+N (EN 10305-1) Ø20×2 dikişsiz çelik boru, ReH ≥ 355 MPa (kaynakta düşüş ihmal, düşük C).
Ürün yükleri: SKF GE 10 E (C0 40.5 kN), SKF SIKAC 10 M (C0 12.2 kN) — dağıtıcı verisi."""
import json, numpy as np, importlib.util
spec = importlib.util.spec_from_file_location("s", "src/suspansiyon.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
spec2 = importlib.util.spec_from_file_location("f", "src/fem_v3.py"); F = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(F)
F.E = 210000.0; F.NU = 0.3; F.G_MOD = F.E/(2*1.3)
D = json.load(open("out/susp_kinematik.json"))
g = 9.81
# --- kütleler (ağırlık dengesi hesabı, sürücü+balast dahil 216 kg; ön 99.5 / arka 116.7 kg) [VARSAYIM konumlar]
AKS = {"on": 99.5, "arka": 116.7}; YAYSIZ = {"on": 7.0, "arka": 8.0}
KT = 150.0      # lastik düşey rijitliği N/mm [VARSAYIM, lastik seçilmedi]
H_CG, IZ, L = 0.394, 1.010, 2.000
TUP = dict(D=20.0, t=2.0); A = np.pi/4*(TUP["D"]**2 - (TUP["D"]-2*TUP["t"])**2); I = np.pi/64*(TUP["D"]**4 - (TUP["D"]-2*TUP["t"])**4)
SY = 355.0
sec = dict(tip="boru", A=A, I=I, J=2*I, c=TUP["D"]/2, t=TUP["t"])
def boru(Dd, tt):
    a_ = np.pi/4*(Dd**2-(Dd-2*tt)**2); i_ = np.pi/64*(Dd**4-(Dd-2*tt)**4); return dict(tip="boru", A=a_, I=i_, J=2*i_, c=Dd/2, t=tt)
import os
_lb = [float(v) for v in os.environ.get("ALT", "25,2.5,20,2").split(",")]
ALT_BORU = (boru(_lb[0], _lb[1]), boru(_lb[2], _lb[3]))

def durumlar(ad):
    Fz0 = AKS[ad]*g/2
    dFz_y = 216*g*1.2*H_CG/IZ/2          # 1.2 g yanal yük transferi, akslara eşit (roll rijitliği ≈ eşit)
    dFx = 216*g*1.0*H_CG/L/2              # 1 g fren boyuna transfer, teker başına
    sgn = 1 if ad == "on" else -1
    Fz_b = Fz0 + sgn*dFx
    return {
      "statik 1g": [0, Fz0, 0],
      "3g çukur": [0, 3*Fz0, 0],
      "viraj 1.2g (dış teker)": [0, Fz0 + dFz_y, -1.2*(Fz0 + dFz_y)],
      "fren 1g": [+1.0*Fz_b, Fz_b, 0],
      "fren 0.7g + viraj 0.7g": [0.7*(Fz0 + 0.7/1.2*dFz_y + 0.7*sgn*dFx), Fz0 + 0.7/1.2*dFz_y + 0.7*sgn*dFx, -0.7*(Fz0 + 0.7/1.2*dFz_y + 0.7*sgn*dFx)],
    }

def coz(ad, hp, Fcp):
    k = S.Kose(hp, ad); p = k.poz(0.0)
    h = {kk: np.array(v, float) for kk, v in hp.items()}
    CP, LBJ, UBJ, TRo = p["CP"], h["LBJ"], h["UBJ"], h["TRo"]
    u_uf = (h["UF"]-UBJ)/np.linalg.norm(h["UF"]-UBJ); u_ur = (h["UR"]-UBJ)/np.linalg.norm(h["UR"]-UBJ)
    u_tr = (h["TRi"]-TRo)/np.linalg.norm(h["TRi"]-TRo)
    # dikme dengesi: bilinmeyenler [Lx,Ly,Lz, Fuf, Fur, Ftr] (eksenel + = çekme: kuvvet dikmeyi şaseye doğru çeker)
    M = np.zeros((6, 6)); rhs = np.zeros(6); Fcp = np.array(Fcp, float)
    cols = [(LBJ, np.eye(3)[0]), (LBJ, np.eye(3)[1]), (LBJ, np.eye(3)[2]), (UBJ, u_uf), (UBJ, u_ur), (TRo, u_tr)]
    for j, (pt, d) in enumerate(cols):
        M[:3, j] = d; M[3:, j] = np.cross(pt - LBJ, d)
    rhs[:3] = -Fcp; rhs[3:] = -np.cross(CP - LBJ, Fcp)
    x = np.linalg.solve(M, rhs)
    Lf = x[:3]; Fuf, Fur, Ftr = x[3:]
    # alt salıncak çerçeve modeli: bacaklar LF→LBJ, LR→LBJ + amortisör hizasında (z=SH_L.z) ara bağ;
    # amortisör alt kulağı ara bağın yakın ucuna kulakçıkla bağlı; amortisör = eksenel çubuk (SH_U sabit)
    LF, LR, SHL, SHU = h["LF"], h["LR"], h["SH_L"], h["SH_U"]
    tf = (SHL[2] - LF[2])/(LBJ[2] - LF[2]); Pf = LF + tf*(LBJ - LF)
    tr = (SHL[2] - LR[2])/(LBJ[2] - LR[2]); Pr = LR + tr*(LBJ - LR)
    near = 4 if ad == "on" else 3            # ön: arka bacak ucu (Pr), arka: ön bacak ucu (Pf)
    nodes = [LF, LR, LBJ, Pf, Pr, SHL, SHU]
    mem = [(0, 3), (3, 2), (1, 4), (4, 2), (3, 4), (near, 5), (5, 6)]
    grp = ["bacak", "bacak", "bacak", "bacak", "ara bağ", "kulakçık", "amortisör"]
    leg, brace = ALT_BORU
    secs = [leg, leg, leg, leg, brace, dict(tip="boru", A=300.0, I=8000.0, J=16000.0, c=12, t=6), dict(tip="boru", A=500.0, I=1e4, J=2e4, c=10, t=5)]
    n = len(nodes); X = np.array(nodes); K = np.zeros((6*n, 6*n)); cache = []
    for (a, b), s_ in zip(mem, secs):
        Ll = np.linalg.norm(X[b]-X[a]); T = np.kron(np.eye(4), F.local_frame(X[a], X[b])); kl = F.k_local(Ll, s_)
        idx = np.r_[6*a:6*a+6, 6*b:6*b+6]; K[np.ix_(idx, idx)] += T.T @ kl @ T; cache.append((idx, T, kl, s_))
    Fv = np.zeros(6*n); Fv[6*2:6*2+3] = -Lf
    fix = [6*0+i for i in range(3)] + [6*1+i for i in range(3)] + [6*6+i for i in range(6)]
    free = np.setdiff1d(np.arange(6*n), fix); U = np.zeros(6*n)
    U[free] = np.linalg.solve(K[np.ix_(free, free)], Fv[free])
    vm_leg = 0; shock = None
    for (idx, T, kl, s_), (a, b), gname in zip(cache, mem, grp):
        f_ = kl @ (T @ U[idx])
        if gname == "amortisör": shock = -f_[6]
        if gname in ("bacak", "ara bağ"):
            for e in (0, 6):
                N_, Vy, Vz, Tx, My, Mz = f_[e:e+6]
                sig = abs(N_)/s_["A"] + np.hypot(My, Mz)*s_["c"]/s_["I"]; tau = abs(Tx)*s_["c"]/s_["J"] + 2*np.hypot(Vy, Vz)/s_["A"]
                vm_leg = max(vm_leg, np.sqrt(sig**2 + 3*tau**2))
    R_piv = [np.linalg.norm((K @ U - Fv)[6*i:6*i+3]) for i in (0, 1)]
    def buck(F_, a, b):
        Ll = np.linalg.norm(b - a); Pcr = np.pi**2*F.E*I/Ll**2
        return round(Pcr/abs(F_), 1) if F_ < 0 else None
    return dict(LBJ_N=round(float(np.linalg.norm(Lf)), 0), ust_on_N=round(float(Fuf), 0), ust_arka_N=round(float(Fur), 0),
                rot_N=round(float(Ftr), 0), amortisor_N=round(float(shock), 0), alt_pivot_N=[round(float(r), 0) for r in R_piv],
                alt_bacak_vm_MPa=round(float(vm_leg), 1), alt_SF=round(SY/vm_leg, 2),
                ust_bacak_sig_MPa=round(max(abs(Fuf), abs(Fur))/A, 1),
                ust_burkulma_SF=min([v for v in (buck(Fuf, h["UF"], UBJ), buck(Fur, h["UR"], UBJ)) if v] or [None]) if (Fuf < 0 or Fur < 0) else None,
                rot_burkulma_SF=buck(Ftr, TRo, h["TRi"]))

out = {}
for ad in ("on", "arka"):
    hp = D[ad]["hardpoint"]; out[ad] = {}
    for nm, Fcp in durumlar(ad).items():
        r = coz(ad, hp, Fcp); out[ad][nm] = dict(teker_kuvveti_N=np.round(Fcp, 0).tolist(), **r)
        print(ad, nm.ljust(24), r)
# --- yay / amortisör seçimi
MRS = {"on": D["on"]["MR"]["0"], "arka": D["arka"]["MR"]["0"]}
SEC = {}
lb = 0.17513  # lb/in → N/mm
for ad, adaylar in (("on", (250, 300, 350)), ("arka", (350, 400, 450))):   # 2 Ara: SH_L y 30→41, MR ↑ → yaylar bir kademe yumuşak
    msp = AKS[ad]/2 - YAYSIZ[ad]
    for r in adaylar:
        MR0 = MRS[ad]; Ks = r*lb; Kw = Ks*MR0**2; Kr = Kw*KT/(Kw+KT); fn = np.sqrt(Kr*1000/msp)/(2*np.pi)
        Fst = msp*g/MR0; comp = Fst/Ks
        cc = 2*np.sqrt(Kw*1000*msp)            # kritik sönüm, teker (N·s/m)
        SEC.setdefault(ad, []).append(dict(yay_lb_in=r, yay_N_mm=round(Ks, 1), teker_rijitligi_N_mm=round(Kw, 2), fn_Hz=round(fn, 2),
             statik_yay_kuvveti_N=round(Fst), toplam_yay_basmasi_mm=round(comp, 1), on_yukleme_mm=round(comp - 11.0, 1),
             amortisor_sonum_dusuk_hiz_Ns_m=round(0.65*cc/MR0**2), amortisor_sonum_yuksek_hiz_Ns_m=round(0.3*cc/MR0**2)))
print(json.dumps(SEC, ensure_ascii=False, indent=1))
# roll gradyanı (yaylar): K_phi = sum over axles 0.5*Kw*T^2 (N·mm/rad), m*g*(h-RC)
for sel in ((250, 350),):
    Kwf = sel[0]*lb*MRS["on"]**2; Kwr = sel[1]*lb*MRS["arka"]**2
    Kphi = 0.5*(Kwf + Kwr)*1010**2/1000 * np.pi/180   # N·m/derece
    Mroll = 216*g*(H_CG - 0.040)                       # N·m/g
    print("roll rijitliği", round(Kphi), "N·m/°, roll gradyanı", round(Mroll/Kphi, 2), "°/g", " şase/roll oranı", round(385/Kphi, 1), "(v3.2 temel)", round(591/Kphi, 1), "(v3.2 B paketi)")
    SEC["roll"] = dict(K_roll_Nm_derece=round(Kphi), gradyan_derece_g=round(Mroll/Kphi, 2), sase_orani_temel=round(385/Kphi, 1), sase_orani_B=round(591/Kphi, 1), secilen_yaylar_lb_in=list(sel))
json.dump(dict(yukler=out, yay=SEC, boru=dict(cap=20, et=2, A=round(A, 1), I=round(I), malzeme="E355+N", SY=SY)), open("out/susp_yukler.json", "w"), ensure_ascii=False, indent=1)
