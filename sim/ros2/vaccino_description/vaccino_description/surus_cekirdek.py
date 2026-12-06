"""Vaccino sürüş çekirdeği (ROS'tan bağımsız; test: python3 -m vaccino_description.surus_cekirdek).
Bisiklet modeli + Ackermann teker açıları, teker dönüş açıları, basit boyuna dinamik (motor/fren/yuvarlanma),
süspansiyon görsel tepkisi (boyuna/yanal ivmeden yay oranlarıyla). Çerçeve REP-103: x ileri, y sol, z yukarı; base_link arka aks ortası zemin.
Parametreler sim/arac_parametreleri.json ile aynı (kopya burada sabit)."""
import math

P = dict(L=2.0, t=1.01, r=0.274, m=219.4, h_cg=0.414, x_cg=0.863, d_ic_max=math.radians(24.5),
         T_motor_max=2 * 32.0 * 1.0, v_max=46.0 / 3.6, F_fren_max_g=0.8, Crr=0.0013, CdA=0.25, rho=1.2,
         k_on=8449.0, k_arka=11397.0, strok=(-0.025, 0.020), g=9.81, h_rc=0.049)
EKLEMLER = ["fl_suspension", "fl_steering", "fl_wheel", "fr_suspension", "fr_steering", "fr_wheel",
            "rl_suspension", "rl_wheel", "rr_suspension", "rr_wheel"]

def ackermann(delta):
    """Bisiklet modeli açısı δ (rad, + = sola) → (δ_sol, δ_sağ). İç teker daha çok döner."""
    if abs(delta) < 1e-6: return 0.0, 0.0
    R = P["L"] / math.tan(abs(delta)); s = 1.0 if delta > 0 else -1.0
    ic = math.atan(P["L"] / (R - P["t"] / 2)); dis = math.atan(P["L"] / (R + P["t"] / 2))
    ic = min(ic, P["d_ic_max"])
    return (s * ic, s * dis) if s > 0 else (s * dis, s * ic)

def delta_sinir():
    """İç teker sınırından bisiklet açısı sınırı."""
    R = P["L"] / math.tan(P["d_ic_max"]) + P["t"] / 2
    return math.atan(P["L"] / R)

class Arac:
    def __init__(self):
        self.x = self.y = self.yaw = 0.0; self.v = 0.0; self.delta = 0.0
        self.teker = [0.0] * 4          # fl, fr, rl, rr dönüş açısı (rad)
        self.ax = self.ay = 0.0

    def adim(self, dt, tork_tahrik=0.0, fren_g=0.0, delta_hedef=0.0, delta_hiz=math.radians(60)):
        """tork_tahrik: arka aks toplam N·m (≥0); fren_g: 0..0,8; delta_hedef: bisiklet açısı (rad)."""
        dmax = delta_sinir(); delta_hedef = max(-dmax, min(dmax, delta_hedef))
        dd = max(-delta_hiz * dt, min(delta_hiz * dt, delta_hedef - self.delta)); self.delta += dd
        F = tork_tahrik / P["r"] - P["Crr"] * P["m"] * P["g"] - 0.5 * P["rho"] * P["CdA"] * self.v ** 2
        if self.v >= P["v_max"] and F > 0: F = 0.0
        F -= fren_g * P["m"] * P["g"] * (1 if self.v > 0 else 0)
        a = F / P["m"]; v2 = max(0.0, self.v + a * dt); self.ax = (v2 - self.v) / dt; self.v = v2
        w = self.v * math.tan(self.delta) / P["L"]
        if abs(self.v * w) > 0.9 * P["g"]: w = math.copysign(0.9 * P["g"] / max(self.v, 0.1), w)   # tutunma sınırı (μ ≈ 0,9)
        self.ay = self.v * w
        self.yaw += w * dt; self.x += self.v * math.cos(self.yaw) * dt; self.y += self.v * math.sin(self.yaw) * dt
        # teker hızları: her teker kendi yarıçapındaki hızla
        if abs(self.delta) > 1e-6:
            R = P["L"] / math.tan(self.delta)                       # işaretli (sola +)
            vr = [abs(w) * math.hypot(P["L"], R - s * P["t"] / 2) for s in (1, -1)] + [abs(w) * abs(R - s * P["t"] / 2) for s in (1, -1)]
        else:
            vr = [self.v] * 4
        for i in range(4): self.teker[i] += vr[i] / P["r"] * dt

    def suspansiyon(self):
        """Görsel yaylanma (m, + = teker yukarı / basma): fren → ön basar; hızlanma → arka basar; viraj → dış basar."""
        m, g = P["m"], P["g"]
        dFx = m * self.ax * P["h_cg"] / P["L"]                     # ön → arka yük aktarımı
        dFy = m * self.ay * (P["h_cg"] - P["h_rc"]) / P["t"]       # iç → dış
        z = []
        for on, s in ((1, 1), (1, -1), (0, 1), (0, -1)):            # fl, fr, rl, rr (s=+1 sol)
            k = P["k_on"] if on else P["k_arka"]
            dF = (-dFx / 2 if on else dFx / 2) - s * dFy / 2
            z.append(max(P["strok"][0], min(P["strok"][1], dF / k)))
        return z

    def eklem_durumu(self):
        dl, dr = ackermann(self.delta); z = self.suspansiyon()
        return dict(fl_suspension=z[0], fl_steering=dl, fl_wheel=self.teker[0], fr_suspension=z[1], fr_steering=dr, fr_wheel=self.teker[1],
                    rl_suspension=z[2], rl_wheel=self.teker[2], rr_suspension=z[3], rr_wheel=self.teker[3])

SENARYO = [  # (süre s, tork N·m, fren g, bisiklet açısı derece) — Shell Eco-marathon pisti tipi tur, ≈25 km/sa
    (8.5, 50.0, 0.0, 0.0),      # kalkış, hızlanma
    (4.0, 4.0, 0.0, 0.0),       # sabit hız (yuvarlanma + hava direnci kadar tork)
    (2.0, 4.0, 0.0, 3.0),       # sola dönüşe giriş
    (7.0, 4.5, 0.0, 3.0),       # sola geniş viraj (R ≈ 38 m)
    (2.0, 4.0, 0.0, 0.0),       # çıkış
    (2.5, 0.0, 0.2, 0.0),       # keskin dönüş öncesi yavaşla
    (4.0, 2.0, 0.0, -12.0),     # sağa keskin dönüş (R ≈ 9,4 m)
    (3.0, 20.0, 0.0, 0.0),      # tekrar hızlan
    (5.0, 0.0, 0.3, 0.0),       # fren, dur
    (2.0, 0.0, 0.0, 0.0),
]

def senaryo_komutu(t):
    T = sum(s[0] for s in SENARYO); t = t % T
    for sure, tork, fren, d in SENARYO:
        if t < sure: return tork, fren, math.radians(d)
        t -= sure
    return 0.0, 0.0, 0.0

if __name__ == "__main__":
    a = Arac(); dt = 0.02; t = 0.0; vmax = 0; zmax = 0
    while t < sum(s[0] for s in SENARYO):
        a.adim(dt, *senaryo_komutu(t)); t += dt; vmax = max(vmax, a.v); zmax = max(zmax, max(abs(z) for z in a.suspansiyon()))
        e = a.eklem_durumu()
        assert abs(e["fl_steering"]) <= P["d_ic_max"] + 1e-9 and abs(e["fr_steering"]) <= P["d_ic_max"] + 1e-9
    dl, dr = ackermann(delta_sinir())
    print(f"tur {t:.0f} s, son konum ({a.x:.1f}, {a.y:.1f}) m, yaw {math.degrees(a.yaw):.0f}°, v_max {vmax*3.6:.1f} km/sa, son hız {a.v*3.6:.2f} km/sa, "
          f"süsp. en çok {zmax*1000:.1f} mm; tam kilit sol {math.degrees(dl):.1f}° sağ {math.degrees(dr):.1f}°, "
          f"dış teker dönüş yarıçapı {P['L']/math.sin(abs(dr)):.2f} m")
