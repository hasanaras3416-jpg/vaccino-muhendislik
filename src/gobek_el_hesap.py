"""Göbek flanşı, rulman, bijon/saplama el hesapları (köşe yükleri: out/porya_yukler.json, en kötüsü arka viraj ve ön fren)."""
import json, numpy as np
Y = json.load(open("out/porya_yukler.json")); R = 274.0
Fy = max(abs(Y[a]["viraj 1.2g (dış teker)"]["Fcp"][2]) for a in ("on", "arka"))
Fz3 = max(Y[a]["3g çukur"]["Fcp"][1] for a in ("on", "arka"))
Fx = Y["on"]["fren 1g"]["Fcp"][0]; Tb = Fx*R/1000
M_yan = Fy*R/1000                      # N·m: yanal kuvvetin göbek boynunda eğilme momenti
def boru_kesit(D, d): return np.pi/64*(D**4 - d**4), np.pi/32*(D**4 - d**4)
I44, J44 = boru_kesit(44, 26); I35, J35 = boru_kesit(35, 26)
sig_boyun = M_yan*1e3*22/I44; tau_boyun = Tb*1e3*22/J44
sig_mil = M_yan*1e3*17.5/I35 * 0.5     # yatak içinde: moment iki sıra arasında paylaşılır (yaklaşık)
tau_mil = Tb*1e3*17.5/J35
vm_boyun = np.hypot(sig_boyun, np.sqrt(3)*tau_boyun)
Sy_42 = 650.0; Se = 0.5*900*0.8*0.85       # 42CrMo4 ıslah (d<40): Rp0.2≥650, Rm≥900; yorulma sınırı (yüzey/boyut katsayılı)
# rulman (DAC35720033): C ≈ 35 kN, C0 ≈ 30 kN [VARSAYIM, satıcıdan teyit]
C, C0 = 35000.0, 30000.0
# eşdeğer yük: tipik sürüş (statik + 0.3 g viraj): radyal 600 N, eksenel 0.3*600, moment → çift sıra eşdeğeri ≈ (Fr + 2M/e) ; e = sıra arası ≈ 30 mm
def P_esd(Fr, Fa, M, e=55.0): return Fr + 2*M/e + 0.9*Fa   # e: sırt sırta iki sıranın basınç merkezleri arası ≈55 mm (genişlik 33 + temas açısı etkisi) [VARSAYIM]
P_norm = P_esd(600, 180, 180*R)
P_max = P_esd(Fz3, 0, 0); P_viraj = P_esd(1100, Fy, Fy*R)
L10_Mrev = (C/P_norm)**3; dev_km = 1000/(np.pi*0.558)
# saplamalar 4×M10 10.9, PCD 80
F_on = 0.7*0.9*940*58          # ön yükleme ≈ %70 akma × gerilim alanı (N)
F_moment = M_yan*1e3/(80/2)/2  # en çok yüklenen saplamaya ek çekme (yaklaşık)
F_kesme = Tb*1e3/(80/2)/4
out = dict(yanal_kuvvet_N=round(Fy), yanal_moment_Nm=round(M_yan), fren_torku_Nm=round(Tb),
           boyun_egilme_MPa=round(sig_boyun, 1), boyun_burulma_MPa=round(tau_boyun, 1), boyun_vm_MPa=round(vm_boyun, 1),
           boyun_SF_akma=round(Sy_42/vm_boyun, 1), boyun_SF_yorulma_1_2g=round(Se/sig_boyun, 1),
           rulman_P_normal_N=round(P_norm), rulman_L10_milyon_devir=round(L10_Mrev), rulman_L10_km=f"{L10_Mrev*1e6/dev_km:.2e}",
           rulman_statik_s0_viraj=round(C0/P_viraj, 1), rulman_statik_s0_3g=round(C0/P_max, 1),
           saplama_on_yukleme_N=round(F_on), saplama_ek_cekme_N=round(F_moment), saplama_kesme_N=round(F_kesme),
           saplama_kayma_guvenligi=round(0.15*F_on*4/(Tb*1e3/40), 1))
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open("out/gobek_el_hesap.json", "w"), ensure_ascii=False, indent=1)
