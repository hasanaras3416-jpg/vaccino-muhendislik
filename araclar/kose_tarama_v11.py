"""Ön köşe v11 birleşik yaylanma × direksiyon çakışma taraması (12 Ara 2026, 08 madde 5 kalan işi).

Girdi: on_kose_v11_duz modelinin GLB'si (cad run src/on_kose_v11.py → cad model export <id> kose_duz.glb).
Kinematik: araclar/mafsal_aci.py Kose (src/suspansiyon.py yöntemi; rot gözü TRo − 13 mm y). Gruplar:
  sabit (şase kulakları, amortisör üst braketi, iç pivot cıvataları, kremayer gövdesi), alt salıncak (LF→LR ekseni etrafında α),
  üst salıncak (UF→UR, β), porya grubu (porya, iç bilezikler, ara burçlar, rotil cıvataları, göbek, disk, kaliper, jant, lastik),
  rot (TRi–göz doğrultusunda rijit), kremayer mili (z boyunca kayar), coilover (SH_U etrafında yeni SH_L'ye döner, boy değişimi yok).
Ölçüt: her parça çiftinin kesişim hacmi statik konumdakinden > ESIK mm³ artarsa çakışma (statik bilinçli temaslar — pres geçme,
burç–bilezik — taban alınır). Coilover–alt salıncak/alt cıvata çifti hariç (boy değişimi modellenmedi, göz koaksiyel).
Çalıştır: python3 -I araclar/kose_tarama_v11.py kose_duz.glb out/kose_tarama_v11.json"""
import sys, json, itertools, time
from pathlib import Path
import numpy as np, trimesh, manifold3d as m3

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "araclar")); sys.path.insert(0, str(ROOT / "src"))
import mafsal_aci as MA
from suspansiyon import align

GLB, CIKTI = sys.argv[1], sys.argv[2]
ESIK = 1.0
YAY = np.arange(-25, 25.01, 5.0)
t0 = time.time()
GLB_CAD = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])   # GLB Z-yukarı (X, Z, −Y) → CAD (X, Y, Z)
sc = trimesh.load(GLB); P = {}
for node in sc.graph.nodes_geometry:
    T, g = sc.graph[node]; m = sc.geometry[g].copy(); m.apply_transform(T); m.apply_scale(1000.0); m.apply_transform(GLB_CAD); m.merge_vertices()
    a = node.split("#")[0]; P[a] = trimesh.util.concatenate([P[a], m]) if a in P else m

def grup(a):
    if a.startswith(("salincak_kulagi", "amortisor_ust", "civata_M10x70", "civata_M12x80", "salincak_burcu", "kremayer_govdesi", "civata_M10x50_amortisor_ust")): return "sabit"
    if a.startswith(("alt_salincak", "GE10E_dis_bilezik_alt", "civata_M10x50_amortisor_alt")): return "alt"
    if a.startswith(("ust_salincak", "GE10E_dis_bilezik_ust")): return "ust"
    if a.startswith(("rot_ara_burc", "rot_basi_ic")): return "porya"          # B1: burç ve iç bilezik cıvatada, poryayla döner
    if a.startswith(("rot_on_kaz_catali", "rot_on_catal_civatasi", "rot_on_ic_rot_basi_kure")): return "mil"   # 15 Ara: Kaz çatalı kremayerle kayar
    if a.startswith("rot_"): return "rot"
    if a.startswith("kremayer_mili"): return "mil"
    if a.startswith("coilover"): return "coilover"
    return "porya"
G = {a: grup(a) for a in P}
k = MA.Kose("on"); h = k.h
f = lambda r, hedef: k.poz(0.0, r)["toe"] - hedef
from scipy.optimize import brentq
r0 = k.poz(0.0, 0.0)["toe"]
RACK = np.r_[0.0, np.linspace(-MA.KREMAYER_YARIM, MA.KREMAYER_YARIM, 9)]   # 13 Ara: kremayerin gerçek stroku (Kaz ±40,27)
RACK.sort()

def donusumler(p):
    """Grup → 4×4 dönüşüm (statik konumdan)."""
    def M(R, o, o2):
        T = np.eye(4); T[:3, :3] = R; T[:3, 3] = o2 - R @ o; return T
    out = {"sabit": np.eye(4)}
    out["alt"] = M(p["Ra"], h["LF"], h["LF"]); out["ust"] = M(p["Rb"], h["UF"], h["UF"])
    LBJ0 = h["LBJ"]; out["porya"] = M(p["R"], LBJ0, p["T"](LBJ0))
    d0 = k.re - h["TRi"]; d = p["re"] - p["TRi"]; out["rot"] = M(align(d0, d), h["TRi"], p["TRi"])
    T = np.eye(4); T[2, 3] = p["TRi"][2] - h["TRi"][2]; out["mil"] = T
    c0 = h["SH_L"] - h["SH_U"]; c = p["SH_L"] - h["SH_U"]; out["coilover"] = M(align(c0, c), h["SH_U"], h["SH_U"])
    return out

def man(m): return m3.Manifold(m3.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
MAN = {}
for a, m in P.items():
    try:
        x = man(m); MAN[a] = x if x.status() == m3.Error.NoError and x.volume() > 0 else None
    except Exception: MAN[a] = None
HARIC = {frozenset(("coilover", "alt"))}
CIFT = [(a, b) for a, b in itertools.combinations(sorted(P), 2) if G[a] != G[b] and frozenset((G[a], G[b])) not in HARIC
        and MAN[a] is not None and MAN[b] is not None]

def hacimler(T):
    out = {}
    tm = {a: MAN[a].transform(T[G[a]][:3, :]) for a in P if MAN[a] is not None}
    bb = {a: np.array(tm[a].bounding_box()) for a in tm}
    for a, b in CIFT:
        A, B = bb[a], bb[b]
        if np.any(A[:3] > B[3:] + 0.5) or np.any(B[:3] > A[3:] + 0.5): continue
        v = (tm[a] ^ tm[b]).volume()
        if v > 0.01: out[(a, b)] = v
    return out

s0 = k.poz_yay(0.0, 0.0); taban = hacimler(donusumler(s0))
bulgu = {}; en_kucuk_bosluk = None; n = 0
for dy in YAY:
    for r in RACK:
        p = k.poz_yay(dy, r); n += 1
        for (a, b), v in hacimler(donusumler(p)).items():
            art = v - taban.get((a, b), 0.0)
            if art > ESIK:
                key = f"{a} | {b}"
                if key not in bulgu or art > bulgu[key]["artis_mm3"]:
                    bulgu[key] = dict(artis_mm3=round(art, 1), yaylanma_mm=float(dy), kremayer_mm=round(float(r), 1), donus_derece=round(p["toe"] - s0["toe"], 1))
sonuc = dict(aciklama=__doc__.split("\n\n")[0], poz_sayisi=n, yaylanma_mm=[-25, 25], kremayer_mm=[round(RACK[0], 1), round(RACK[-1], 1)],
             cift_sayisi=len(CIFT), statik_temaslar={f"{a} | {b}": round(v, 1) for (a, b), v in taban.items()},
             cakisma_sayisi=len(bulgu), cakismalar=bulgu, sure_s=round(time.time() - t0))
Path(CIKTI).write_text(json.dumps(sonuc, ensure_ascii=False, indent=1))
print("poz", n, "çift", len(CIFT), "statik temas", len(taban), "çakışma", len(bulgu), f"{time.time() - t0:.0f}s")
for kk, v in sorted(bulgu.items(), key=lambda x: -x[1]["artis_mm3"]): print(" ", kk, v)
