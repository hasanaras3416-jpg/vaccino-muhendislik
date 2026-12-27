"""Porya Rev H dayanımı: gövde ve çatallar AYRI katı FEA + M8 cıvata grubu elle. python3 araclar/porya_fea.py {civata | PARÇA AD DURUM MESH}
PARÇA: govde (rulman yuvası sabit; mafsal kuvveti cıvata deliklerine rijit grup dağılımıyla) · ust/alt (M8 delikleri sabit, oturma yüzü serbest → muhafazakâr)."""
import json, subprocess, sys, os, numpy as np, re
O = "out/v13/porya"; Fz = json.load(open(f"{O}/yukler.json")); PI = np.pi; src = open("src/porya_revh.py").read()
ns = {}; exec("\n".join(l for l in src.split("\n") if l.startswith(("CIV_U", "CIV_L", "ZU, ZL"))), ns); D = json.load(open("out/susp_kinematik_v5.json"))
def nok(ad):
    H = {k: np.array(v, float) for k, v in D[ad]["hardpoint"].items()}; o = np.array([H["WC"][0], H["WC"][1], 527.0]); return {k: H[k] - o for k in ("LBJ", "UBJ", "TRo")}
def grup(ad, J, F):
    """Oturma yüzünde cıvata konumları ve her cıvatada gövdeye geçen kuvvet (rijit grup: kesme eşit + burulma; eksenel eşit + iki eksenli moment)."""
    N = nok(ad); k = N["UBJ"] - N["LBJ"]; k /= np.linalg.norm(k); c = np.arctan2(-k[0], k[1]); p = N[J]; z = ns["ZU"] if J == "UBJ" else ns["ZL"]; C = ns["CIV_U"] if J == "UBJ" else ns["CIV_L"]
    X = np.array([[p[0] + u * np.cos(c) - t * np.sin(c), p[1] + u * np.sin(c) + t * np.cos(c), z] for u, t in C]); G = X.mean(0); M = np.cross(p - G, F); r = X - G; n = len(C)
    f = np.tile(np.array(F, float) / n, (n, 1)); Jp = (r[:, :2] ** 2).sum(); f[:, 0] -= M[2] * r[:, 1] / Jp; f[:, 1] += M[2] * r[:, 0] / Jp
    A = np.array([[(r[:, 1] ** 2).sum(), -(r[:, 0] * r[:, 1]).sum()], [-(r[:, 0] * r[:, 1]).sum(), (r[:, 0] ** 2).sum()]]); a, b = np.linalg.solve(A, M[:2])   # Mx = Σ y·fz, My = −Σ x·fz
    f[:, 2] += a * r[:, 1] - b * r[:, 0]; assert np.allclose(f.sum(0), F, atol=1e-6) and np.allclose(np.cross(r, f).sum(0), M, atol=1e-3); return X, f
if sys.argv[1] == "civata":
    FV, MU = 15000.0, 0.15                       # M8 8.8, Al gövde, 20 N·m → önyük ~15 kN [VARSAYIM K=0,167]; sürtünme 0,15
    s = {}
    for q, F in Fz.items():
        ad, du = q.split("|")
        for J in ("UBJ", "LBJ"):
            X, f = grup(ad, J, F[J]); sg = 1 if J == "UBJ" else 1; ax = f[:, 2]; Q = np.hypot(f[:, 0], f[:, 1])
            cek = np.abs(ax).max(); kay = (MU * (FV * len(X) - abs(F[J][2]))) / np.hypot(F[J][0], F[J][1]) if np.hypot(F[J][0], F[J][1]) > 1 else 99; kay2 = MU * (FV - cek) / Q.max()
            s[f"{q}|{J}"] = dict(civata_eksenel_max_N=round(cek), civata_kesme_max_N=round(Q.max()), ayrilma_SF=round(FV / cek, 1), kayma_SF=round(min(kay, kay2), 2)); print(q, J, s[f"{q}|{J}"])
    json.dump(s, open(f"{O}/civata.json", "w"), indent=1, ensure_ascii=False); sys.exit()
pr, ad, du, mesh = sys.argv[1:5]; F = Fz[f"{ad}|{du}"]; f = f"{O}/" + (f"govde_{ad}.step" if pr == "govde" else f"{pr}_catal.step")
yz = json.loads(subprocess.run(["cad", "step", "solve", f, "--json"], capture_output=True, text=True).stdout)["faces"]; sl = [q for q in yz if q["surface"] == "cylinder"]
def bul(noktalar, alan, pay=2.5):
    L = [q["ref"] for q in sl if any(np.linalg.norm(np.array(q["center_mm"]) - n) < pay for n in noktalar) and .3 * alan < q["area_mm2"] < 1.1 * alan]; assert L, (noktalar, alan, [(q["center_mm"], q["area_mm2"]) for q in sl]); return L
yuk = []; ekle = lambda L, v: yuk.append(dict(faces=L, type="force", vector_N=[round(float(x), 2) for x in v])) if np.linalg.norm(v) > .5 else None
if pr == "govde":
    N = nok(ad); sab = [q["ref"] for q in sl if np.hypot(*q["center_mm"][:2]) < 1 and q["area_mm2"] > 6000]; assert sab
    for J, zz, h in (("UBJ", (-21, -2), 19), ("LBJ", (8, 22), 14)):
        X, fk = grup(ad, J, F[J])
        for x, v in zip(X, fk): ekle(bul([np.array([x[0], x[1], sum(zz) / 2])], 2 * PI * 4.2 * h), v)
    ekle(bul([N["TRo"] + np.array([0, s * 18.0, 0]) for s in (1, -1)], 2 * PI * 5.1 * 8), F["TRo"]); k = np.array(F["kaliper"], float)
    if abs(k[1]) > 1:
        X = 58.0 if ad == "on" else -58.0; cz = k[1] * 27.5 / 63.5                 # disk düzlemi z −35,5; kulak ortası −8 → cıvatalarda ±z çifti
        for y, s in ((-31.75, 1), (31.75, -1)): ekle(bul([np.array([X, y, -8.0])], 2 * PI * 4.2 * 12), [0, k[1] / 2, s * cz])
else:
    J = "UBJ" if pr == "ust" else "LBJ"; N = nok(ad); k = N["UBJ"] - N["LBJ"]; k /= np.linalg.norm(k); c = np.arctan2(-k[0], k[1]); u = np.array([np.cos(c), np.sin(c), 0]); w = np.cross(u, k); v = np.array(F[J]) * -1 * -1
    sab = [q["ref"] for q in sl if 200 < q["area_mm2"] < 330 and q["center_mm"][2] > 5]; assert len(sab) == len(ns["CIV_U" if pr == "ust" else "CIV_L"]), [(q["center_mm"], q["area_mm2"]) for q in sl]
    ekle(bul([np.array([0, s * 17.0, 0]) for s in (1, -1)], 2 * PI * 5.1 * 6), [v @ u, v @ k, v @ w])   # çatal yerel (u, v=kingpin, w)
st = dict(fixtures=[dict(faces=sab, type="fixed")], loads=yuk, material=dict(name="7075-T6", E_MPa=71700, nu=0.33, yield_MPa=503), mesh=dict(size_mm=float(mesh)), margin=2)
o = f"{O}/fea/{pr}_{ad}_{re.sub('[^0-9a-z.]', '_', du)}_{mesh}"; os.makedirs(o, exist_ok=True); json.dump(st, open(o + "/calisma.json", "w"), indent=1)
r = subprocess.run(["cad", "step", "solve", f, "--study", o + "/calisma.json", "--out", o, "--json"], capture_output=True, text=True); d = json.loads(r.stdout); m = d.get("measurements", {})
print(pr, ad, du, mesh, d.get("error", "")[:90], {k: m.get(k) for k in ("max_von_mises_MPa", "max_von_mises_at_mm", "safety_factor", "max_displacement_mm", "refined")}, [x["code"] for x in d.get("findings", [])])
