"""Vaccino v11 kütle tablosu ve ağırlık merkezi (12 Ara 2026): gerçek kabuk kütlesiyle.

Girdi: out/kutle_tablosu.json (ic_donanim.py, kalem kalem), out/kabuk_kutle_v9.json [Ölçüm alan], isteğe bağlı v11 GLB
(kabuk parçalarının alan ağırlıklı merkezleri → kabuk AM). Çıktı: out/kutle_v11.json.
Değişiklik: 'govde_kabugu' 20 kg [VARSAYIM, geçersiz] kalemi kaldırılır; yerine kabuk + camlar (kapı dış panelleri hariç: kapılar
ayrı kalem 3,8 kg [VARSAYIM] olarak kalır, panel bu kütlenin içinde sayılır) iki senaryoda eklenir: sandviç ve 3 mm monolitik.
Ön köşe v11 farkı (çatal, yuva, GE 10 E, ara burç, cıvata) köşe başına +0,15 kg [VARSAYIM, CAD hacminden kabaca] yaysız/yarı.
Yay frekansı: tekerlek oranı k·MR² (MR statik, out/susp_kinematik_v5.json), lastik seri [VARSAYIM 95/80 R16 ≈100 N/mm].
Kural: Madde 45h — sürücü hariç azami 225 kg.
Kullanım: python3 araclar/kutle_v11.py [v11.glb]"""
import json, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "out/kutle_tablosu.json").read_text())
KB = json.loads((ROOT / "out/kabuk_kutle_v9.json").read_text())
SUSP = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text())
XF, XR, Y_ZEMIN, SURUCU = 475.0, 2475.0, -159.0, 70.0
YAYLAR_LB_IN = {"on": 550, "arka": 550}
try:                                                    # 19 Ara: coilover A (alt kulak pivota) → MR out/coilover_mr_v12.json
    MR_GUNCEL = {a: v["MR_yeni"] for a, v in json.load(open("out/coilover_mr_v12.json")).items()}
except Exception:
    MR_GUNCEL = {}                 # 19 Ara kaptan: DNM RCP2S ürünle gelen 550 lb/in, dört köşe (önceki öneri 350/475)
K_LASTIK = 100.0                                         # N/mm [VARSAYIM]
DELTA_ON_KOSE = 0.15                                     # kg/köşe [VARSAYIM]

def kabuk_parcalari():
    return [p for p in KB["parcalar"] if not p["parca"].startswith("kabuk_kapi_")]

def kabuk_am(glb):
    """Kabuk parçalarının alan ağırlıklı merkezleri (GLB Z-yukarı → CAD). Yoksa eski kabul [1450, 420, 0] (VARSAYIM)."""
    if not glb or not Path(glb).exists(): return None, "VARSAYIM (eski tablo AM'si; GLB verilmedi)"
    import trimesh
    sc = trimesh.load(glb); G = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])
    m = {}
    for node in sc.graph.nodes_geometry:
        a = node.split("#")[0]
        if not a.startswith(("kabuk_", "cam_", "bagaj_paneli")): continue
        Tn, g = sc.graph[node]; x = sc.geometry[g].copy(); x.apply_transform(Tn); x.apply_scale(1000.0); x.apply_transform(G)
        m[a] = trimesh.util.concatenate([m[a], x]) if a in m else x
    return m, "Ölçüm (v11 GLB, yüzey alanı ağırlıklı merkez)"

def senaryo(anahtar, mesh):
    ks = kabuk_parcalari(); toplam = sum(p[anahtar] for p in ks)
    if mesh:
        num = np.zeros(3); den = 0.0
        for p in ks:
            x = mesh.get(p["parca"])
            if x is None: continue
            c = (x.triangles_center * x.area_faces[:, None]).sum(0) / x.area
            num += p[anahtar] * c; den += p[anahtar]
        am = (num / den).tolist() if den else [1450.0, 420.0, 0.0]
    else:
        am = [1450.0, 420.0, 0.0]
    return toplam, am

def hesap(kabuk_kg, kabuk_am, etiket):
    rows = [dict(k) for k in T["kalemler"] if k["ad"] != "govde_kabugu"]
    rows.append(dict(ad=f"govde_kabugu_ve_camlar ({etiket}, kapı panelleri hariç)", kg=round(kabuk_kg, 2), AM_mm=[round(v, 1) for v in kabuk_am],
                     grup="yaylanan", kaynak="Ölçüm alan + VARSAYIM laminat (out/kabuk_kutle_v9.json)"))
    for z in (1, -1):
        rows.append(dict(ad=f"on_kose_v11_farki_{'sol' if z > 0 else 'sag'}", kg=DELTA_ON_KOSE, AM_mm=[475.0, 140.0, 500.0 * z], grup="yari", kaynak="VARSAYIM"))
    # 12 Ara kaptan kararları (DEVIR/14 §F) [Hesap: CAD hacmi × yoğunluk]
    for ad_, kg_, am_, g_ in (("A1_bagaj_kabi_46h (1 mm Al, 639 cm³) + ayaklar", 1.73 + 0.05, [2515.0, 420.0, 0.0], "yaylanan"),
                              ("A1_46h_flans_manson_civata (eski boruya göre net)", 0.20, [2680.0, 722.0, 0.0], "yaylanan"),
                              ("A2_kemer_kulaklari_farki (6 mm + takviye, 3 kulak)", 0.10, [1460.0, 20.0, 0.0], "yaylanan"),
                              ("B3_on_alt_salincak_Ø25x3,5_farki (2 salıncak)", 0.43, [475.0, 15.0, 0.0], "yari"),
                              ("B1_rot_cata_burc_civata_farki (4 köşe)", 0.16, [1475.0, 100.0, 0.0], "yari"),
                              ("23Ara_ic_pivot_RevD_ve_on_kulak_takviyesi (net, DEVIR/20 §7)", -0.36, [1475.0, 100.0, 0.0], "yari"),
                              ("25Ara_arka_alt_salincak_t4_farki (2 salıncak, 1,092→1,815 kg)", 1.45, [2475.0, 15.0, 0.0], "yari")):
        rows.append(dict(ad=ad_, kg=kg_, AM_mm=am_, grup=g_, kaynak="Hesap (12 Ara kararları)"))
    m = np.array([r["kg"] for r in rows]); c = np.array([r["AM_mm"] for r in rows])
    mT = m.sum(); cT = (m[:, None] * c).sum(0) / mT
    yay = np.array([r["kg"] * (1.0 if r["grup"] == "yaylanan" else 0.5 if r["grup"] == "yari" else 0.0) for r in rows])
    mS = yay.sum(); cS = (yay[:, None] * c).sum(0) / mS
    Wr = mT * (cT[0] - XF) / (XR - XF); Wf = mT - Wr
    Sr = mS * (cS[0] - XF) / (XR - XF); Sf = mS - Sr
    frek = {}
    for ad, ms_kose in (("on", Sf / 2), ("arka", Sr / 2)):
        k = YAYLAR_LB_IN[ad] * 0.175127; mr = MR_GUNCEL.get(ad, SUSP[ad]["MR"]["0"]); kw = k * mr * mr
        kr = kw * K_LASTIK / (kw + K_LASTIK)
        f = lambda kk: float(np.sqrt(kk * 1000.0 / ms_kose) / (2 * np.pi))
        frek[ad] = dict(yay_lb_in=YAYLAR_LB_IN[ad], yay_N_mm=round(k, 1), MR=mr, tekerlek_orani_N_mm=round(kw, 2),
                        surus_orani_N_mm=round(kr, 2), yaylanan_kose_kg=round(ms_kose, 1), f_tekerlek_Hz=round(f(kw), 2), f_surus_Hz=round(f(kr), 2),
                        statik_yay_cokmesi_tekerlekte_mm_onyukle_ayarlanir=round(ms_kose * 9.81 / kw, 1))
    return dict(senaryo=etiket, kabuk_kg=round(kabuk_kg, 2), kabuk_AM_mm=[round(v, 1) for v in kabuk_am],
                toplam_kg=round(mT, 1), surucusuz_kg=round(mT - SURUCU, 1), madde_45h=("✓" if mT - SURUCU <= 225 else "✗") + f" (≤225, pay {225 - (mT - SURUCU):.1f} kg)",
                AM_mm=[round(v, 1) for v in cT], AM_zeminden_mm=round(cT[1] - Y_ZEMIN, 1), on_aks_kg=round(Wf, 1), arka_aks_kg=round(Wr, 1),
                on_yuzde=round(100 * Wf / mT, 1), yaylanan_kg=round(mS, 1), yaysiz_kg=round(mT - mS, 1), yay_frekansi=frek)

if __name__ == "__main__":
    mesh, kaynak = kabuk_am(sys.argv[1] if len(sys.argv) > 1 else None)
    out = dict(aciklama=__doc__.split("\n\n")[0], kabuk_AM_kaynagi=kaynak,
               onceki=dict(toplam_kg=T["toplam"]["kg"], surucusuz_kg=T["toplam"]["surucusuz_kg"], AM_mm=T["toplam"]["AM_mm"], not_="govde_kabugu 20 kg ile (geçersiz)"),
               senaryolar=[hesap(*senaryo("sandvic_kg", mesh), "sandviç"), hesap(*senaryo("mono3mm_kg", mesh), "3 mm monolitik")])
    (ROOT / "out/kutle_v11.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    for s in out["senaryolar"]:
        print(s["senaryo"], "kabuk", s["kabuk_kg"], "toplam", s["toplam_kg"], "sürücüsüz", s["surucusuz_kg"], s["madde_45h"], "AM", s["AM_mm"], "zeminden", s["AM_zeminden_mm"], "ön %", s["on_yuzde"])
        for a, f in s["yay_frekansi"].items(): print("  ", a, f)
