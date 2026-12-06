"""v7 (5 Ara 2026): iz 1080 / süspansiyon v5 / yay önerisi 350-475 lb/in / gerçek sensör çerçeveleri (LiDAR, ZED 2i, ayna kameraları, GPS, IMU) /
fren ve direksiyon aktüatör gecikmesi (MuJoCo filtre dinamiği) / v7 dış ölçüler. Çıktı: sim_v7/. Kaynak: out/susp_kinematik_v5.json, out/sensor_konumlari_v7.json.
Eski açıklama: Vaccino simülasyon dosyaları: sim/vaccino.urdf, sim/vaccino_mjcf.xml (+ sim/scene.xml), sim/arac_parametreleri.json.
Tek kaynak: out/kutle_tablosu.json (kütle/AM/eylemsizlik), out/susp_kinematik.json + out/susp_yukler.json (geometri, yay),
RAPOR_tahrik.md (motor). Elle düzenlemeyin: bu betiği değiştirip yeniden çalıştırın (python3 src/sim_uret.py).
Çerçeve REP-103 (x ileri, y sol, z yukarı), SI. base_link = arka aks ortası, zemin izdüşümü.
Basitleştirme: çift salıncak → köşe başına düşey kayar mafsal (teker oranı yay + sönüm); direksiyon → düşey eksenli döner mafsal
(gerçek king-pin 4° kaster + KPI eğik; kamber/toe değişimi yok sayılır). Ackermann: iki direksiyon mafsalı ayrı, kontrolcü hesaplar
(arac_parametreleri.json → ackermann)."""
import json, math
from pathlib import Path
import numpy as np
ROOT = Path(__file__).parent.parent; OUT = ROOT / "sim_v7"
KT = json.loads((ROOT / "out/kutle_tablosu.json").read_text())
HP = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text())
SN = json.loads((ROOT / "out/sensor_konumlari_v7.json").read_text())
SY = json.loads((ROOT / "out/susp_yukler.json").read_text())
R = np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0]], float); OFS = np.array([2475.0, 0.0, 159.0])
def P(p_mm): return (R @ np.asarray(p_mm, float) + OFS) / 1000.0
def I_ros(I_kgmm2): return R @ np.asarray(I_kgmm2, float) @ R.T * 1e-6
G = 9.81
# ---------------- sayılar
L_WB, TRACK = 2.000, 2 * HP["on"]["hardpoint"]["WC"][2] / 1000.0
R_YUKLU, R_SERBEST, W_TIRE = 0.274, 0.279, 0.095
mS = KT["yaylanan"]["kg"]; cgS = P(KT["yaylanan"]["AM_mm"]); IS = I_ros(KT["yaylanan"]["I_kgmm2"])
LB = 0.17513  # lb/in → N/mm
MR = {ad: HP[ad]["MR"]["0"] for ad in ("on", "arka")}
YAY_LB = {"on": 350, "arka": 475}   # v7 ÖNERİ: iz 1080'de MR 0,37 → v3 teker oranını korumak için ≈×1,38 (yay henüz seçilmedi)
K_TEKER = {ad: YAY_LB[ad] * LB * MR[ad] ** 2 * 1000 for ad in ("on", "arka")}           # N/m, teker oranı
# yaysız: dönen teker grubu + dingil grubu (RAPOR_gobek §4 + yarım salıncak/amortisör/rot [+ yarım aks])
M_TEKER = 0.85 + 1.18 + 0.60 + 2.70 + 0.20                                                # flanş, kollu merkez, disk+taşıyıcı, jant+lastik, cıvata
TK = json.loads((ROOT / "out/tahrik_kutle.json").read_text())
M_DINGIL = {"on": 0.77 + 0.30 + 0.40 + 0.10 + 0.70 + 0.50 + 0.125, "arka": 0.77 + 0.30 + 0.40 + 0.10 + 0.70 + 0.50 + 0.125 + TK["mil_zinciri_iki_taraf_kg"] / 4}   # arka: mil zincirinin yarısı yaysız
I_TEKER_DON = 2.70 * 0.24 ** 2 + 1.18 * 0.09 ** 2 + 0.85 * 0.04 ** 2 + 0.6 * 0.06 ** 2    # kg m², dönme ekseni (ince halka yakl.)
I_TEKER_YAN = 0.5 * I_TEKER_DON + M_TEKER * W_TIRE ** 2 / 12
# köşe statik yaylanan yükü (aks yükleri yaysız düşülerek)
m_on = KT["toplam"]["on_aks_kg"]; m_arka = KT["toplam"]["arka_aks_kg"]
F_KOSE = {"on": (m_on / 2 - M_TEKER - M_DINGIL["on"]) * G, "arka": (m_arka / 2 - M_TEKER - M_DINGIL["arka"]) * G}
ZETA = 0.30
C_TEKER = {ad: 2 * ZETA * math.sqrt(K_TEKER[ad] * F_KOSE[ad] / G) for ad in ("on", "arka")}
STROK = (-0.025, 0.020)                      # sarkma / basma (m), kinematik tarama aralığı
DIREKSIYON_MAX = math.radians(24.5)          # stoper (iç teker)
# aktüatör dinamiği [VARSAYIM — donanım gelince ölçülecek]: birinci derece gecikme (zaman sabiti) + ölü zaman kontrolcüde
AKT = dict(direksiyon_zaman_sabiti_s=0.10, direksiyon_maks_hiz_derece_s_VARSAYIM=60.0, fren_olu_zaman_s=0.15, fren_zaman_sabiti_s=0.20,
           motor_tork_zaman_sabiti_s=0.03,
           not_="Direksiyon: NEMA 34 step motor, kolona kayış + elektromanyetik kavrama (enerjisizken açık). Fren: otonom hat motorlu ana silindir MC2 + mekik valf; pedal MC1 her zaman öncelikli. MJCF'de zaman sabitleri filtre dinamiğiyle uygulanır; ölü zaman ve hız sınırı kontrolcü/köprü düğümünde uygulanmalı.")
# sensör çerçeveleri (şase mm): v7 CAD parçalarından
SENSOR = {"lidar_link": [SN["lidar_hesai_jt128_pencere"][0], SN["lidar_hesai_jt128_pencere"][1], 0.0],
          "zed2i_link": [SN["kamera_zed2i"][0] - 17.0, SN["kamera_zed2i"][1], 0.0],
          "ayna_kamera_sol_link": SN["ayna_kamerasi_sol"][:3], "ayna_kamera_sag_link": SN["ayna_kamerasi_sag"][:3],
          "gps_anten_link": [2000.0, 940.0, 0.0], "imu_link": [1700.0, 40.0, 0.0]}   # GPS ve IMU yeri VARSAYIM (tavan arkası / taban, AM'ye yakın)
MOTOR = dict(nominal_guc_W=1000, gerilim_V=48, cikis_devri_rpm=450, nominal_tork_toplam_Nm=21.2, tepe_tork_toplam_Nm_VARSAYIM=64.0)
W_MAX = MOTOR["cikis_devri_rpm"] * 2 * math.pi / 60
KOSELER = []
for ad, on_mu in (("on", True), ("arka", False)):
    for side, yan in ((1, "sol"), (-1, "sag")):
        wc = np.array(HP[ad]["hardpoint"]["WC"], float); wc[2] *= side
        kod = ("f" if on_mu else "r") + ("l" if side > 0 else "r")
        KOSELER.append(dict(ad=ad, yan=yan, kod=kod, on=on_mu, wc=P(wc), mesh_t=f"teker_{ad}_{yan}", mesh_d=f"dingil_{ad}_{yan}"))

def f(v): return " ".join(f"{x:.6g}" for x in v)
def inertia_xml(I): return f'ixx="{I[0,0]:.6g}" ixy="{I[0,1]:.6g}" ixz="{I[0,2]:.6g}" iyy="{I[1,1]:.6g}" iyz="{I[1,2]:.6g}" izz="{I[2,2]:.6g}"'
def kutu_I(m, a, b, c): return np.diag([m * (b * b + c * c) / 12, m * (a * a + c * c) / 12, m * (a * a + b * b) / 12])

# ---------------- URDF
def urdf():
    L = []
    A = L.append
    A('<?xml version="1.0"?>')
    A('<!-- ÜRETİLDİ: src/sim_uret.py — elle düzenlemeyin.')
    A('  Defter: çerçeve REP-103, base_link = arka aks ortası zemin izdüşümü. Kaynaklar: out/kutle_tablosu.json, out/susp_kinematik.json.')
    A(f'  Yaylanan {mS:.1f} kg (sürücü 70 kg dahil), yaysız {4*M_TEKER+2*M_DINGIL["on"]+2*M_DINGIL["arka"]:.1f} kg. Dingil mesafesi {L_WB} m, iz {TRACK} m.')
    A('  Süspansiyon = düşey prismatic (yay/sönüm URDF\'de yok: arac_parametreleri.json ya da MJCF). Direksiyon = düşey revolute, Ackermann kontrolcüde. -->')
    A('<robot name="vaccino">')
    A('  <material name="gri"><color rgba="0.6 0.65 0.7 1"/></material>\n  <material name="siyah"><color rgba="0.1 0.1 0.12 1"/></material>')
    A('  <link name="base_link">')
    A(f'    <inertial><origin xyz="{f(cgS)}" rpy="0 0 0"/><mass value="{mS:.4g}"/><inertia {inertia_xml(IS)}/></inertial>')
    A('    <visual><origin xyz="0 0 0" rpy="0 0 0"/><geometry><mesh filename="meshes/govde.stl" scale="0.001 0.001 0.001"/></geometry><material name="gri"/></visual>')
    A('    <visual name="kabuk"><origin xyz="0 0 0" rpy="0 0 0"/><geometry><mesh filename="meshes/kabuk.stl" scale="0.001 0.001 0.001"/></geometry><material name="siyah"/></visual>  <!-- v7 dış kabuk (görsel; LiDAR öz-görüş testi için) -->')
    A(f'    <collision><origin xyz="{f([L_WB/2 - 0.0, 0, 0.62])}" rpy="0 0 0"/><geometry><box size="3.2 1.22 1.05"/></geometry></collision>')
    A('  </link>')
    # sensör / referans çerçeveleri
    for ad, xyz in [("cg_link", cgS), ("on_aks", P([475, 115, 0]))] + [(k, P(v)) for k, v in SENSOR.items()]:
        A(f'  <link name="{ad}"/>\n  <joint name="{ad}_joint" type="fixed"><parent link="base_link"/><child link="{ad}"/><origin xyz="{f(xyz)}" rpy="0 0 0"/></joint>')
    for k in KOSELER:
        c, wc = k["kod"], k["wc"]
        tasiyici = f"{c}_steer_link" if k["on"] else f"{c}_knuckle"
        A(f'  <joint name="{c}_suspension" type="prismatic"><parent link="base_link"/><child link="{c}_susp_link"/>'
          f'<origin xyz="{f(wc)}" rpy="0 0 0"/><axis xyz="0 0 1"/><limit lower="{STROK[0]}" upper="{STROK[1]}" effort="5000" velocity="2"/></joint>')
        if k["on"]:
            A(f'  <link name="{c}_susp_link"><inertial><mass value="0.05"/><inertia ixx="1e-5" ixy="0" ixz="0" iyy="1e-5" iyz="0" izz="1e-5"/></inertial></link>')
            A(f'  <joint name="{c}_steering" type="revolute"><parent link="{c}_susp_link"/><child link="{c}_knuckle"/><origin xyz="0 0 0" rpy="0 0 0"/>'
              f'<axis xyz="0 0 1"/><limit lower="{-DIREKSIYON_MAX:.4f}" upper="{DIREKSIYON_MAX:.4f}" effort="200" velocity="3"/></joint>')
        else:
            pass
        kn = f"{c}_knuckle"; md = M_DINGIL[k["ad"]]
        # arka: susp_link = knuckle (aynı gövde)
        if not k["on"]:
            L[-1] = L[-1].replace(f'<child link="{c}_susp_link"/>', f'<child link="{kn}"/>')
        A(f'  <link name="{kn}"><inertial><origin xyz="0 {-0.04 if k["yan"]=="sol" else 0.04} 0"/><mass value="{md:.4g}"/><inertia {inertia_xml(kutu_I(md, .15, .08, .28))}/></inertial>'
          f'<visual><geometry><mesh filename="meshes/{k["mesh_d"]}.stl" scale="0.001 0.001 0.001"/></geometry><material name="gri"/></visual></link>')
        A(f'  <joint name="{c}_wheel" type="continuous"><parent link="{kn}"/><child link="{c}_wheel_link"/><origin xyz="0 0 0" rpy="0 0 0"/><axis xyz="0 1 0"/>'
          f'<limit effort="{150 if not k["on"] else 150}" velocity="{W_MAX*1.2:.3g}"/></joint>')
        Iw = np.diag([I_TEKER_YAN, I_TEKER_DON, I_TEKER_YAN])
        A(f'  <link name="{c}_wheel_link"><inertial><mass value="{M_TEKER:.4g}"/><inertia {inertia_xml(Iw)}/></inertial>'
          f'<visual><geometry><mesh filename="meshes/{k["mesh_t"]}.stl" scale="0.001 0.001 0.001"/></geometry><material name="siyah"/></visual>'
          f'<collision><origin xyz="0 0 0" rpy="{math.pi/2} 0 0"/><geometry><cylinder radius="{R_YUKLU}" length="{W_TIRE}"/></geometry></collision></link>')
    A('</robot>')
    return "\n".join(L)

# ---------------- MJCF
def mjcf():
    L = []; A = L.append
    A('<!-- ÜRETİLDİ: src/sim_uret.py — elle düzenlemeyin. Kaynak ve basitleştirmeler betiğin başında. -->')
    A('<mujoco model="vaccino">')
    A('  <compiler angle="radian" meshdir="meshes"/>')
    A('  <option timestep="0.001" integrator="implicitfast" cone="elliptic" impratio="10"/>')
    A('  <asset>')
    for m in ["govde", "kabuk"] + [k["mesh_t"] for k in KOSELER] + [k["mesh_d"] for k in KOSELER]:
        A(f'    <mesh name="{m}" file="{m}.stl" scale="0.001 0.001 0.001"/>')
    A('  </asset>')
    A('  <default>\n    <geom contype="0" conaffinity="0" solref="0.005 1"/>\n    <default class="lastik"><geom contype="1" conaffinity="1" condim="6" '
      f'friction="0.9 0.005 {0.0013*R_YUKLU:.6f}"/></default>\n  </default>')
    A('  <worldbody>')
    z0 = 0.002
    A(f'    <body name="base_link" pos="0 0 {z0}">')
    A('      <freejoint name="root"/>')
    A(f'      <inertial pos="{f(cgS)}" mass="{mS:.4g}" fullinertia="{IS[0,0]:.6g} {IS[1,1]:.6g} {IS[2,2]:.6g} {IS[0,1]:.6g} {IS[0,2]:.6g} {IS[1,2]:.6g}"/>')
    A('      <geom type="mesh" mesh="govde" rgba="0.6 0.65 0.7 1" mass="0"/>')
    A('      <geom type="mesh" mesh="kabuk" rgba="0.12 0.13 0.15 0.85" mass="0"/>')
    A(f'      <site name="imu" pos="{f(P(SENSOR["imu_link"]))}"/>')
    for k, v in SENSOR.items(): A(f'      <site name="{k}" pos="{f(P(v))}" size="0.02"/>')
    A(f'      <camera name="zed2i_sol" pos="{f(P(SENSOR["zed2i_link"]) + np.array([0, 0.06, 0]))}" xyaxes="0 -1 0 0 0 1" fovy="70"/>')
    for k in KOSELER:
        c, wc, ad = k["kod"], k["wc"], k["ad"]
        sref = -F_KOSE[ad] / K_TEKER[ad]
        A(f'      <body name="{c}_knuckle" pos="{f(wc)}">')
        A(f'        <joint name="{c}_suspension" type="slide" axis="0 0 1" range="{STROK[0]} {STROK[1]}" limited="true" '
          f'stiffness="{K_TEKER[ad]:.1f}" springref="{sref:.5f}" damping="{C_TEKER[ad]:.1f}"/>')
        if k["on"]:
            A(f'        <joint name="{c}_steering" type="hinge" axis="0 0 1" range="{-DIREKSIYON_MAX:.4f} {DIREKSIYON_MAX:.4f}" limited="true" damping="2" armature="0.01"/>')
        A(f'        <inertial pos="0 {-0.04 if k["yan"]=="sol" else 0.04} 0" mass="{M_DINGIL[ad]:.4g}" diaginertia="{f(np.diag(kutu_I(M_DINGIL[ad], .15, .08, .28)))}"/>')
        A(f'        <geom type="mesh" mesh="{k["mesh_d"]}" rgba="0.6 0.65 0.7 1" mass="0"/>')
        A(f'        <body name="{c}_wheel_link">')
        A(f'          <joint name="{c}_wheel" type="hinge" axis="0 1 0" damping="0.002"/>')
        A(f'          <inertial pos="0 0 0" mass="{M_TEKER:.4g}" diaginertia="{I_TEKER_YAN:.5g} {I_TEKER_DON:.5g} {I_TEKER_YAN:.5g}"/>')
        A(f'          <geom class="lastik" type="cylinder" size="{R_YUKLU} {W_TIRE/2}" euler="{math.pi/2} 0 0" rgba="0.1 0.1 0.12 0" mass="0"/>')
        A(f'          <geom type="mesh" mesh="{k["mesh_t"]}" rgba="0.15 0.15 0.18 1" mass="0"/>')
        A('        </body>\n      </body>')
    A('    </body>\n  </worldbody>')
    # açık diferansiyel: iki arka tekere eşit tork (sabit tendon), direksiyon konum aktüatörleri
    A('  <tendon>\n    <fixed name="diferansiyel">\n      <joint joint="rl_wheel" coef="1"/>\n      <joint joint="rr_wheel" coef="1"/>\n    </fixed>\n  </tendon>')
    tep = MOTOR["tepe_tork_toplam_Nm_VARSAYIM"] / 2
    A('  <actuator>')
    A(f'    <motor name="motor" tendon="diferansiyel" gear="1" ctrllimited="true" ctrlrange="{-tep:.1f} {tep:.1f}"/>  <!-- teker başına tork, N·m (toplam = 2×) -->')
    for c in ("fl", "fr"):
        A(f'    <position name="{c}_steer" joint="{c}_steering" kp="400" kv="20" timeconst="{AKT["direksiyon_zaman_sabiti_s"]}" ctrllimited="true" ctrlrange="{-DIREKSIYON_MAX:.4f} {DIREKSIYON_MAX:.4f}"/>')
    for c in ("fl", "fr", "rl", "rr"):
        A(f'    <general name="{c}_fren" joint="{c}_wheel" dyntype="filter" dynprm="{AKT["fren_zaman_sabiti_s"]}" gaintype="fixed" gainprm="1" biastype="none" ctrllimited="true" ctrlrange="-150 0"/>  <!-- fren torku (gecikmeli): kontrolcü teker dönüş yönüne ters uygular; ölü zaman kontrolcüde -->')
    A('  </actuator>')
    A('  <sensor>\n    <framequat name="imu_quat" objtype="site" objname="imu"/>\n    <gyro name="imu_gyro" site="imu"/>\n    <accelerometer name="imu_acc" site="imu"/>')
    for c in ("fl", "fr", "rl", "rr"): A(f'    <jointvel name="{c}_teker_hizi" joint="{c}_wheel"/>')
    A('  </sensor>')
    A(f'  <keyframe>\n    <key name="home" qpos="0 0 {z0} 1 0 0 0 ' + " ".join(["0 0 0", "0 0 0", "0 0", "0 0"]) + '"/>\n  </keyframe>')
    A('</mujoco>')
    return "\n".join(L)

def parametreler():
    m = KT["toplam"]["kg"]; cg = P(KT["toplam"]["AM_mm"])
    # Ackermann: yarıçap → iç/dış açı
    return dict(
        _not="ÜRETİLDİ: src/sim_uret.py. REP-103 (x ileri, y sol, z yukarı), SI. base_link = arka aks ortası, zemin. VARSAYIM etiketliler ölçümle güncellenmeli.",
        geometri=dict(dingil_mesafesi_m=L_WB, iz_on_m=TRACK, iz_arka_m=TRACK, teker_yaricapi_yuklu_m=R_YUKLU, teker_yaricapi_serbest_m=R_SERBEST,
                      lastik_genislik_m=W_TIRE, on_aks_x_m=L_WB, arka_aks_x_m=0.0, arac_boyu_m=3.232, arac_genisligi_m=1.222, yukseklik_lidar_dahil_m=1.210,
                      govde_on_ucu_x_m=round(L_WB + 0.475 + 0.124, 3), govde_arka_ucu_x_m=-0.630, sensorler_m={k: P(v).round(3).tolist() for k, v in SENSOR.items()},
                      sensor_notu="LiDAR Hesai JT128 tavan sensör tacında (pencere merkezi), ZED 2i tavanın önünde ileri bakar, ayna kameraları A direği dibinde. GPS/IMU yeri VARSAYIM."),
        kutle=dict(toplam_kg=m, surucu_kg=70.0, surucusuz_kg=KT["toplam"]["surucusuz_kg"], AM_m=cg.round(4).tolist(),
                   AM_yerden_m=round(cg[2], 3), I_AM_kgm2=np.round(I_ros(KT["toplam"]["I_kgmm2"]), 3).tolist(),
                   on_aks_kg=m_on, arka_aks_kg=m_arka, yaylanan_kg=mS, yaysiz_kose_kg=dict(on=round(M_TEKER + M_DINGIL["on"], 2), arka=round(M_TEKER + M_DINGIL["arka"], 2)),
                   teker_donme_eylemsizligi_kgm2=round(I_TEKER_DON, 4), kaynak="out/kutle_tablosu.json (kalem kalem, VARSAYIM/Ölçüm etiketli)"),
        aktuator_dinamigi=AKT,
        direksiyon=dict(tip="kremayer, tek kardan mafsallı kolon (v5 kinematik)", ic_teker_maks_derece=24.5, dis_teker_maks_derece=21.6,
                        kremayer_strok_mm=[-48, 48], simit_kilit_kilit_tur_VARSAYIM=1.0,
                        ackermann="tan(δ_iç)=L/(R−t/2), tan(δ_dış)=L/(R+t/2); v5 kinematik ölçüm: kremayer ±48 mm'de iç 23,6°/dış 20,7° (R_dış 5,65 m)",
                        en_kucuk_donus_yaricapi_dis_teker_m=round(L_WB / math.sin(math.radians(21.6)) + 0.0, 2)),
        suspansiyon=dict(tip="çift salıncak (simülasyonda düşey kayar mafsal)", strok_m=list(STROK),
                         teker_orani_N_per_m=dict(on=round(K_TEKER["on"]), arka=round(K_TEKER["arka"])),
                         sonum_N_s_per_m_VARSAYIM_zeta_0_3=dict(on=round(C_TEKER["on"]), arka=round(C_TEKER["arka"])),
                         roll_merkezi_m=0.049, hareket_orani=MR, yay_lb_in=YAY_LB),
        lastik=dict(model="Michelin 95/80 R16 (Shell Eco-marathon)", basinc_kPa=500, yuvarlanma_direnci_Crr=0.0013, surtunme_mu_VARSAYIM=0.9,
                    viraj_rijitligi="BİLİNMİYOR — üretici verisi ya da test gerekli; Michelin'den Fz–Cα eğrisi istenmeli"),
        tahrik=dict(**MOTOR, redüksiyon="motor içinde, çıkış devri 450 rpm [VARSAYIM: etiket çıkış devri]", diferansiyel="açık",
                    maks_hiz_kmh=round(W_MAX * R_YUKLU * 3.6, 1), devir_siniri_rad_s=round(W_MAX, 2), devir_siniri_notu="MJCF/URDF motoru devir sınırlamaz; kontrolcü 47 rad/s üstünde torku kesmeli", cekis="arka", teker_basina_tork_ust_siniri_Nm_kayma=143),
        fren=dict(tip="4 diskli hidrolik (Madde 51), Ø160 disk", teker_basina_fren_torku_maks_Nm_VARSAYIM=150,
                  hedef_yavaslama_g=0.8),
        aero=dict(CdA_m2_VARSAYIM=0.30, kaynak="v7 GT kabuk: ön alan ≈1,0 m² × Cd ≈0,30 [VARSAYIM, CFD/rüzgâr tüneli yok]"),
        cerceve_donusumu=dict(sase_mm_to_ros_m="x=(2475−X)/1000, y=Z/1000, z=(Y+159)/1000"))

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "vaccino.urdf").write_text(urdf())
    (OUT / "vaccino_mjcf.xml").write_text(mjcf())
    (OUT / "arac_parametreleri.json").write_text(json.dumps(parametreler(), ensure_ascii=False, indent=1))
    print("K_teker", {k: round(v) for k, v in K_TEKER.items()}, "C", {k: round(v) for k, v in C_TEKER.items()}, "F_kose", {k: round(v) for k, v in F_KOSE.items()},
          "springref", {k: round(-F_KOSE[k] / K_TEKER[k], 4) for k in K_TEKER}, "I_don", round(I_TEKER_DON, 4))
