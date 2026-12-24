"""Arka alt salıncak (VCN-v12-230) FEA girdisi (24 Ara 2026, oturumlar arası kaptan: "FEA yaptır").
Yük durumu ön ile aynı tanım: 3 g çukur + 0,8 g fren. Arkada frende yük transferi aksı boşaltır; burada transfer İHMAL edilip
statik arka aks yükü kullanılır (zarf, muhafazakâr) [VARSAYIM]. Dikme dengesi araclar/rotil_yuk_v11.py yöntemi (LBJ 3 bileşen,
üst salıncak iki eksenel çubuk, rot eksenel). Amortisör kuvveti salıncak pivot ekseni etrafında moment dengesinden.
Çıktılar: out/fea_v12/arka/{yukler.json, alt_salincak_arka.step, calisma.json}. Çalıştır: cad run araclar/arka_alt_salincak_fea_v12.py"""
import sys, json
from pathlib import Path
import numpy as np
import build123d as bd
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import suspansiyon as S
import suspansiyon_cad as SC
OUT = ROOT / "out/fea_v12/arka"; OUT.mkdir(parents=True, exist_ok=True)

# ---- yükler [Hesap]
D = json.loads((ROOT / "out/susp_kinematik.json").read_text()); K = json.loads((ROOT / "out/kutle_v11.json").read_text())
s = next(x for x in K["senaryolar"] if "monolitik" in x["senaryo"])
g = 9.81; Fz0 = s["arka_aks_kg"] * g / 2
DUR = {"3g_cukur_0.8g_fren_zarf": [0.8 * Fz0, 3 * Fz0, 0.0], "3g_cukur": [0.0, 3 * Fz0, 0.0]}
hp = D["arka"]["hardpoint"]; h = {k: np.array(v, float) for k, v in hp.items()}
k = S.Kose(hp, "arka"); CP = k.poz(0.0)["CP"]
re = h["TRo"] - [0, 13.0, 0]
u_uf = (h["UF"] - h["UBJ"]) / np.linalg.norm(h["UF"] - h["UBJ"]); u_ur = (h["UR"] - h["UBJ"]) / np.linalg.norm(h["UR"] - h["UBJ"])
u_tr = (h["TRi"] - re) / np.linalg.norm(h["TRi"] - re)
cols = [(h["LBJ"], np.eye(3)[0]), (h["LBJ"], np.eye(3)[1]), (h["LBJ"], np.eye(3)[2]), (h["UBJ"], u_uf), (h["UBJ"], u_ur), (re, u_tr)]
M = np.zeros((6, 6))
for j, (pt, d) in enumerate(cols): M[:3, j] = d; M[3:, j] = np.cross(pt - h["LBJ"], d)
e = (h["LR"] - h["LF"]) / np.linalg.norm(h["LR"] - h["LF"]); u_sh = (h["SH_U"] - h["SH_L"]) / np.linalg.norm(h["SH_U"] - h["SH_L"])
out = dict(aciklama=__doc__.split("\n")[0], arka_aks_kg=s["arka_aks_kg"], Fz0_N=round(Fz0, 1), durumlar={})
for ad, F in DUR.items():
    F = np.array(F); x = np.linalg.solve(M, np.r_[-F, -np.cross(CP - h["LBJ"], F)])
    F_kol = -x[:3]                                                  # dikmeden salıncağa (LBJ)
    m_lbj = np.dot(np.cross(h["LBJ"] - h["LF"], F_kol), e); m_sh = np.dot(np.cross(h["SH_L"] - h["LF"], u_sh), e)
    c = -m_lbj / m_sh
    out["durumlar"][ad] = dict(teker_N=F.round(1).tolist(), LBJ_salincaga_N=F_kol.round(1).tolist(),
                               LBJ_buyukluk_N=round(float(np.linalg.norm(F_kol)), 1), amortisor_N=round(float(c), 1),
                               amortisor_salincaga_N=(c * u_sh).round(1).tolist())
(OUT / "yukler.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(json.dumps(out["durumlar"], ensure_ascii=False, indent=1))

# ---- geometri: üretim salıncağı (GE 10 E iç yuva, kulak plakası), sadeleştirilmiş tek katı
from OCP.ShapeFix import ShapeFix_Shape, ShapeFix_Wireframe
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.BRepAlgoAPI import BRepAlgoAPI_Defeaturing
p = next(q for q in SC.corner("arka", 1, teker=False) if q.label == "alt_salincak_arka_sol")
s0 = p.solids()[0] if len(p.solids()) == 1 else p
u = ShapeUpgrade_UnifySameDomain(s0.wrapped, True, True, True); u.Build()
w = ShapeFix_Wireframe(u.Shape()); w.SetPrecision(0.05); w.ModeDropSmallEdges = True; w.FixSmallEdges(); w.FixWireGaps()
f = ShapeFix_Shape(w.Shape()); f.Perform()
q = bd.Solid(f.Shape()) if f.Shape().ShapeType().name == "TopAbs_SOLID" else bd.Shape.cast(f.Shape())
for esik in (0.5, 2.0, 5.0):
    kucuk = [fc for fc in q.faces() if fc.area < esik]
    if not kucuk: continue
    d = BRepAlgoAPI_Defeaturing(); d.SetShape(q.wrapped)
    for fc in kucuk: d.AddFaceToRemove(fc.wrapped)
    d.SetRunParallel(False); d.Build()
    if d.IsDone():
        r = bd.Shape.cast(d.Shape()); r = r.solids()[0] if len(r.solids()) == 1 else r
        if abs(r.volume - q.volume) < 0.002 * q.volume: q = r; print("defeature", esik, len(kucuk), "→ yüz", len(q.faces()))
EK = "" if SC.ARKA_TAKVIYE == "0" else f"_t{SC.ARKA_TAKVIYE}"   # VACCINO_ARKA_TAKVIYE varyantı
q.label = "alt_salincak_arka"
print("hacim", round(s0.volume), round(q.volume), "yüz", len(s0.faces()), len(q.faces()))
bd.export_step(q, str(OUT / f"alt_salincak_arka{EK}.step"))
