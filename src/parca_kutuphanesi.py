"""Parça kütüphanesi: her mekanik parça ayrı STEP, alt sistem klasörlerinde. Koordinat: araç (şase) koordinatı, mm
— dosyalar birlikte açılınca montaj oluşur. CNC parçalarının yerel koordinatlı STEP'leri 03_GOBEK/CNC ve cizim/ altında.
Çalıştır: cad run src/parca_kutuphanesi.py → teslim/Vaccino_parcalar/"""
import sys, re, json, shutil
from pathlib import Path
sys.path.insert(0, "src")
import build123d as bd
import arac_tam as AT, malzeme as MZ, tahrik as TH, surucu_karti as SK

KOK = Path("teslim/Vaccino_parcalar")
KLASOR = [
    (r"^B\d{3}", "01_SASE/borular"),
    (r"^(cekme_kancasi|on_darbe)", "01_SASE/on_yapi"),
    (r"^(alt|ust)_salincak|^coilover|^amortisor_ust_braketi|^toe_kolu|^salincak_kulagi|^civata_M10|^toe_kulagi", "02_SUSPANSIYON"),
    (r"^(porya|rulman_|civata_M6_jant|gobek_flansi|kollu_merkez|disk_tasiyici|fren_diski|kaliper|KM6_)", "03_GOBEK_FREN"),
    (r"^(jant|lastik)", "04_TEKER"),
    (r"^P(4|5|6|7|8|9|10|13)_", "05_AKS_MILLERI"),
    (r"^(motor_diferansiyel|P1_|P2_|P3_|P11_)", "06_MOTOR_DIFERANSIYEL"),
    (r"^(rot_on|kremayer|direksiyon)", "07_DIREKSIYON"),
    (r"^(koltuk|kemer_|kapi_|mentese|kilit|bolme_saci|taban_saci|fren_pedal|fren_|gaz_pedal|park_freni|pedal_kutusu)", "08_KABIN"),
    (r"^(aku|semg4)", "09_ENERJI_ELEKTRONIK_YERLESIM"),
]
def klasor(lab):
    for d, k in KLASOR:
        if re.match(d, lab): return k
    return None

if KOK.exists(): shutil.rmtree(KOK)
liste = []
parts = list(AT._yapraklar(AT.mekanik_parcalar())) + SK.parcalar()
for c in parts:
    lab = c.label or ""
    k = klasor(lab)
    if not k: continue
    d = KOK / k; d.mkdir(parents=True, exist_ok=True)
    ad_ = lab if (lab.endswith(("_sol", "_sag")) or "_sol_" in lab or "_sag_" in lab or not any((x.label or "") == lab + "_sag" for x in parts)) else lab + "_sol"
    f = d / f"{ad_}.step"
    try:
        bd.export_step(c, str(f))
    except RuntimeError:
        sade = bd.Compound(c.wrapped) if not isinstance(c, bd.Solid) else bd.Solid(c.wrapped)
        sade.label = lab
        try:
            col = c.color; sade.color = bd.Color(*tuple(col)[:3]) if col is not None else None
        except Exception:
            pass
        bd.export_step(sade, str(f)); print("malzemesiz yazıldı:", lab)
    m = MZ.ata(lab)
    liste.append(dict(klasor=k, dosya=f.name, malzeme=(m["ad"] if m else "—"), imalat=(m["imalat"] if m else "—"),
                      hacim_cm3=round(c.volume / 1000, 1)))
# alt montajlar
(KOK / "00_MONTAJ").mkdir(parents=True, exist_ok=True)
for src, dst in (("export/STEP_SETI/01_sase.step", "00_MONTAJ/01_sase.step"), ("export/STEP_SETI/02_ciplak_arac.step", "00_MONTAJ/02_ciplak_arac.step"), ("export/STEP_SETI/02b_ciplak_arac_surucu_referans.step", "00_MONTAJ/02b_ciplak_arac_surucu_referans.step"), ("export/STEP_SETI/OKUBENI.txt", "00_MONTAJ/STEP_SETI_OKUBENI.txt"), ("export/donus_animasyonu.glb", "00_MONTAJ/donus_animasyonu.glb"),
                 ("export/arac_mekanik_surucu.glb", "00_MONTAJ/arac_mekanik_surucu.glb"), ("export/alt_takim_animasyonu.glb", "00_MONTAJ/alt_takim_animasyonu.glb"),
                 ("export/kesim_listesi_v32.csv", "01_SASE/kesim_listesi_v32.csv"), ("export/sase_v32_B_PAKETI.step", "01_SASE/sase_v32_B_PAKETI_kaynakli_govde.step"),
                 ("export/sase_v32_TEMEL.step", "01_SASE/sase_v32_TEMEL.step"), ("cizim/tahrik_parcalari.pdf", "10_CIZIMLER/tahrik_parcalari.pdf"),
                 ("cizim/asma_plaka_sol.dxf", "10_CIZIMLER/DXF/asma_plaka_sol.dxf"), ("cizim/asma_plaka_sag.dxf", "10_CIZIMLER/DXF/asma_plaka_sag.dxf"),
                 ("out/malzeme_listesi.csv", "MALZEME_LISTESI.csv"), ("cizim/gobek_cnc_parcalari.pdf", "10_CIZIMLER/gobek_cnc_parcalari.pdf"),
                 ("cizim/Gobek_CNC_Siparis.pdf", "03_GOBEK_FREN/CNC/Gobek_CNC_Siparis.pdf"), ("cizim/Malzeme_Sartnamesi.pdf", "Malzeme_Sartnamesi.pdf"),
                 ("rapor/Vaccino_Mekanik_Rapor.pdf", "Vaccino_Mekanik_Rapor.pdf"), ("out/fea_v3_ozet.json", "03_GOBEK_FREN/CNC/fea_revB_ozet.json"),
                 ("rapor/sunum/arac_iso.png", "00_MONTAJ/sunum/arac_iso.png"), ("rapor/sunum/arac_surucu_yan.png", "00_MONTAJ/sunum/arac_surucu_yan.png"),
                 ("rapor/sunum/on_kose.png", "00_MONTAJ/sunum/on_kose.png"), ("rapor/sunum/arka_aks.png", "00_MONTAJ/sunum/arka_aks.png"), ("rapor/sunum/burun_on.png", "00_MONTAJ/sunum/burun_on.png"), ("rapor/sunum/direksiyon_hatti.png", "00_MONTAJ/sunum/direksiyon_hatti.png"), ("rapor/sunum/koltuk_kemer.png", "00_MONTAJ/sunum/koltuk_kemer.png"), ("rapor/sunum/kabin_ust.png", "00_MONTAJ/sunum/kabin_ust.png"), ("out/direksiyon_kontrol.json", "07_DIREKSIYON/direksiyon_kontrol.json"), ("out/baglanti_denetim.json", "00_MONTAJ/baglanti_denetim.json"), ("rapor/sunum/arka_toe.png", "00_MONTAJ/sunum/arka_toe.png"), ("sim/vaccino_sim.zip", "vaccino_sim.zip")):
    if Path(src).exists():
        (KOK / dst).parent.mkdir(parents=True, exist_ok=True); shutil.copy(src, KOK / dst)
json.dump(liste, open(KOK / "parca_listesi.json", "w"), ensure_ascii=False, indent=1)
(KOK / "OKUBENI.md").write_text("""# Vaccino 26/27 — parça kütüphanesi (Rev B, 2 Aralık 2026)

- Her parça ayrı STEP, ARAÇ koordinatında (X geri, Y yukarı, Z sola; mm). Bir klasördeki dosyalar birlikte açılınca o alt montaj oluşur.
- 00_MONTAJ: yalnız mekanik bileşenler (kablo, fren hattı ve elektronik yer tutucular hariç); RENKSİZ, alt sistem ağacında (01_SASE … 09_ENERJI); sürücülü/sürücüsüz, GLB önizleme, alt takım animasyonu, sunum görselleri.
- Rev C: kapılar çizimde yok; direksiyon hattı bağlı (kardan, pinyon, kolon yatağı, simit göbeği, kremayer ayakları); 5 noktalı kemer; teker rulmanı ve jant vidaları; boşta parça yok (baglanti_denetim.json); STEP seti 01_sase / 02_ciplak_arac.
- Rev B: salıncak şase kulakları + M10 cıvata takımları, gerçek coilover (helis yay), motor/diferansiyel detayı, göbek FEA sonrası flanş 9 mm/R6, arka kamalı delik 25 mm, porya kol 16×28.
- 01_SASE: 105 boru ayrı (balık ağzı kesimli), kaynaklı gövde STEP'i, kesim listesi; on_yapi: çekme kancası (Madde 46j) + ön darbe plakası ve bal peteği emici (tavsiye).
- 03_GOBEK_FREN/CNC: CNC parçaları YEREL koordinatta (orijin rulman merkezi, +Z dingil dışa) + sipariş şartnamesi. Sağ poryalar ayna.
- 'kaliper_zarfi', 'coilover', 'motor_diferansiyel', 'P5_kardan', 'kremayer', 'jant', 'lastik' satın alınan ürünlerin YER TUTUCU modelleridir.
- Malzeme: MALZEME_LISTESI.csv ve Malzeme_Sartnamesi.pdf (standart, temper, yarı mamul, ısıl işlem, yüzey).
- Çizimler: 10_CIZIMLER (tahrik parçaları, göbek CNC parçaları, lazer DXF).
""", encoding="utf-8")
from collections import Counter
print(Counter(r["klasor"] for r in liste)); print(len(liste), "parça")
