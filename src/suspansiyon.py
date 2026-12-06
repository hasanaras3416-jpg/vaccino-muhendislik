"""Vaccino çift salıncak süspansiyonu — 3B kinematik, direksiyon, yükler, coilover seçimi.
Koordinatlar şase ile aynı: X boyuna (0 burun), Y düşey (0 = taban borusu ekseni, zemin -135), Z yanal. Sol köşe (z>0).
Teker: R=250 (16" + lastik, VARSAYIM), merkez y=115. Dingiller ön x=475, arka x=2475, iz 1010/1010."""
import json, sys
import numpy as np
from scipy.optimize import brentq, minimize

R_T, Y_ZEMIN = 274.0, -159.0   # Michelin 95/80 R16: Ø558, yüklü yarıçap ≈274 [VARSAYIM 5 mm çökme]; teker merkezi y=115 → zemin -159
def rot(p, a, b, ang):
    """p noktasını a→b ekseni etrafında ang radyan döndür."""
    k = (b - a) / np.linalg.norm(b - a); v = p - a
    return a + v*np.cos(ang) + np.cross(k, v)*np.sin(ang) + k*(k @ v)*(1 - np.cos(ang))

def rot_mat(axis, ang):
    k = axis/np.linalg.norm(axis); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(ang)*K + (1 - np.cos(ang))*K @ K

def align(u, v):
    """u'yu v'ye çeviren en küçük dönme matrisi."""
    u = u/np.linalg.norm(u); v = v/np.linalg.norm(v); c = np.cross(u, v); s = np.linalg.norm(c); d = u @ v
    if s < 1e-12: return np.eye(3)
    return rot_mat(c, np.arctan2(s, d))

def kok(f, lim, n=120):
    """0'a en yakın kök (tarama + brentq)."""
    gs = np.linspace(-lim, lim, n); vals = [f(g) for g in gs]
    roots = [gs[i] for i in range(n) if vals[i] == 0.0]
    roots += [brentq(f, gs[i], gs[i+1]) for i in range(n-1) if vals[i]*vals[i+1] < 0]
    if not roots: raise ValueError("kök yok")
    return min(roots, key=abs)

class Kose:
    def __init__(self, hp, ad):
        self.ad = ad; self.hp = {k: np.array(v, float) for k, v in hp.items()}
        h = self.hp
        self.d_kp = np.linalg.norm(h["UBJ"] - h["LBJ"]); self.L_tr = np.linalg.norm(h["TRo"] - h["TRi"])
        self.sp = np.array([0, 0, 1.0])          # aks ekseni (dış yön +z), statik kamber/toe 0
    def poz(self, alfa, rack=0.0):
        h = self.hp
        LBJ = rot(h["LBJ"], h["LF"], h["LR"], alfa)
        def f(b): return np.linalg.norm(rot(h["UBJ"], h["UF"], h["UR"], b) - LBJ) - self.d_kp
        beta = kok(f, 0.6); UBJ = rot(h["UBJ"], h["UF"], h["UR"], beta)
        R1 = align(h["UBJ"] - h["LBJ"], UBJ - LBJ)
        TRi = h["TRi"] + np.array([0, 0, rack])
        def body(g):
            R = rot_mat(UBJ - LBJ, g) @ R1
            return R, (lambda p: LBJ + R @ (p - h["LBJ"]))
        def ftr(g): return np.linalg.norm(body(g)[1](h["TRo"]) - TRi) - self.L_tr
        g = kok(ftr, 0.9); R, T = body(g)
        WC = T(h["WC"]); ax = R @ self.sp
        down = np.array([0, -1.0, 0]); dn = down - ax*(down @ ax); dn /= np.linalg.norm(dn)
        CP = WC + R_T*dn
        kamber = -np.degrees(np.arcsin(ax[1]))           # + : teker üstü dışa (aks dışa doğru aşağı eğik)
        toe = np.degrees(np.arctan2(ax[0], ax[2]))       # + : teker önü içe (toe-in) sol köşe için
        out = dict(LBJ=LBJ, UBJ=UBJ, WC=WC, CP=CP, kamber=kamber, toe=toe, R=R, T=T, TRo=T(h["TRo"]))
        if "SH_L" in h: out["SH_L"] = rot(h["SH_L"], h["LF"], h["LR"], alfa)
        return out
    def alfa_for(self, dy, rack=0.0):
        y0 = self.hp["WC"][1]
        return brentq(lambda a: self.poz(a, rack)["WC"][1] - (y0 + dy), -0.22, 0.22)
    def rc(self, p):
        """Ön görünüş anlık merkez ve roll merkezi (z=0 düzleminde yükseklik, zeminden)."""
        h = self.hp
        def line(piv_a, piv_b, bj):
            # salıncak ekseni ile bilyeli mafsal düzleminin ön görünüş izdüşümü (y,z)
            m = (piv_a + piv_b)/2; return np.array([m[2], m[1]]), np.array([bj[2], bj[1]])
        a1, b1 = line(h["LF"], h["LR"], p["LBJ"]); a2, b2 = line(h["UF"], h["UR"], p["UBJ"])
        d1, d2 = b1 - a1, b2 - a2; A = np.c_[d1, -d2]
        try: t = np.linalg.solve(A, a2 - a1); IC = a1 + t[0]*d1
        except np.linalg.LinAlgError: return None, None
        cp = np.array([p["CP"][2], p["CP"][1]]); d = IC - cp
        if abs(d[0]) < 1e-9: return IC, None
        s = (0 - cp[0])/d[0]; rcy = cp[1] + s*d[1]
        return IC, rcy - Y_ZEMIN

def analiz(k, araliklar=np.arange(-25, 25.1, 5)):
    rows = []
    for dy in araliklar:
        a = k.alfa_for(dy); p = k.poz(a); IC, rc = k.rc(p)
        r = dict(hareket=float(dy), kamber=round(p["kamber"], 3), toe=round(p["toe"], 4),
                 iz_degisim=round(2*(p["CP"][2] - k.hp["WC"][2]), 2), RC=round(rc, 1) if rc is not None else None)
        if "SH_L" in k.hp: r["amortisor_boy"] = round(np.linalg.norm(p["SH_L"] - k.hp["SH_U"]), 2)
        rows.append(r)
    return rows

def mr(k, dy=0.0, e=0.5):
    L = lambda d: np.linalg.norm(k.poz(k.alfa_for(d))["SH_L"] - k.hp["SH_U"])
    return (L(dy - e) - L(dy + e))/(2*e)

def kingpin(k):
    h = k.hp; ax = h["UBJ"] - h["LBJ"]
    kpi = np.degrees(np.arctan((h["LBJ"][2] - h["UBJ"][2])/ax[1]))
    kaster = np.degrees(np.arctan((h["UBJ"][0] - h["LBJ"][0])/ax[1]))
    t = (Y_ZEMIN - h["LBJ"][1])/ax[1]; g = h["LBJ"] + t*ax
    return dict(KPI=round(kpi, 2), kaster=round(kaster, 2), scrub_mm=round(h["WC"][2] - g[2], 1),
                mekanik_iz_mm=round(h["WC"][0] - g[0], 1))

if __name__ == "__main__":
    pass
