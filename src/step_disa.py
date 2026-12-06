"""Profesyonel montaj STEP'i: renksiz (CAD varsayılan gri), malzeme etiketi yok, alt sistem ağaç yapısında.
Çıktı: export/arac_mekanik.step (sürücüsüz), export/arac_mekanik_surucu.step (+ seyreltilmiş ADC sürücüsü, referans).
Çalıştır: cad run src/step_disa.py"""
import sys, re
sys.path.insert(0, "src")
import build123d as bd
import arac_tam as AT, surucu_model as SM

GRUP = [
    (r"^(B\d{3}|cekme_kancasi|on_darbe)", "01_SASE"),
    (r"^(alt|ust)_salincak|^coilover|^amortisor_ust_braketi|^toe_kolu|^salincak_kulagi|^civata_M10|^toe_kulagi", "02_SUSPANSIYON"),
    (r"^(porya|rulman_|civata_M6_jant|gobek_flansi|kollu_merkez|disk_tasiyici|fren_diski|kaliper|KM6_)", "03_GOBEK_FREN"),
    (r"^(jant|lastik)", "04_TEKER"),
    (r"^P(4|5|6|7|8|9|10|13)_", "05_AKS_MILLERI"),
    (r"^(motor_diferansiyel|P1_|P2_|P3_|P11_)", "06_MOTOR_DIFERANSIYEL"),
    (r"^(rot_on|kremayer|direksiyon)", "07_DIREKSIYON"),
    (r"^(koltuk|kemer_|kapi_|mentese|kilit|bolme_saci|taban_saci|fren_pedal|fren_|gaz_pedal|park_freni|pedal_kutusu)", "08_KABIN"),
    (r"^(aku)", "09_ENERJI"),
    (r"^surucu_", "10_SURUCU_REFERANS"),
]

def sade(c):
    """Renk ve malzeme taşımayan kopya (aynı geometri, aynı etiket)."""
    w = c.wrapped
    s = bd.Solid(w) if isinstance(c, bd.Solid) else (bd.Shell(w) if isinstance(c, bd.Shell) else bd.Compound(w))
    s.label = c.label or "parca"
    return s

def agac(parts, ad):
    gruplar = {}
    for c in AT._yapraklar(parts):
        lab = c.label or ""
        g = next((k for d, k in GRUP if re.match(d, lab)), "11_DIGER")
        gruplar.setdefault(g, []).append(sade(c))
    return bd.Compound(children=[bd.Compound(children=v, label=k) for k, v in sorted(gruplar.items())], label=ad)

SASE_KAYNAKLI = r"^(B\d{3}|cekme_kancasi|salincak_kulagi|toe_kulagi|amortisor_ust_braketi|kremayer_braketi|direksiyon_kolon_yatagi|kemer_kulagi|P2_kulak|P3_motor_kelepcesi|bolme_saci|taban_saci)"

def set01_sase():
    return [c for c in AT._yapraklar(AT.mekanik_parcalar()) if re.match(SASE_KAYNAKLI, c.label or "")]

if __name__ == "__main__":
    from pathlib import Path
    out = Path("export/STEP_SETI"); out.mkdir(parents=True, exist_ok=True)
    mek = AT.mekanik_parcalar()
    a = agac(set01_sase(), "VACCINO_01_SASE_KAYNAKLI"); bd.export_step(a, str(out / "01_sase.step")); print("01_sase.step")
    b = agac(mek, "VACCINO_02_CIPLAK_ARAC"); bd.export_step(b, str(out / "02_ciplak_arac.step")); print("02_ciplak_arac.step", len(b.children), "grup")
    c = agac(mek + SM.kabuklar("adc_hafif"), "VACCINO_02_CIPLAK_ARAC_SURUCU"); bd.export_step(c, str(out / "02b_ciplak_arac_surucu_referans.step")); print("02b")
    (out / "OKUBENI.txt").write_text("Vaccino STEP seti (Rev C)\n01_sase.step — kaynaklı şase: borular + kaynaklı kulak/braketler + çekme kancası + bölme/taban sacı\n"
        "02_ciplak_arac.step — dış kabuksuz tam araç: şase, alt takım, göbek/fren, teker, tahrik, direksiyon, koltuk + 5 noktalı kemer, akü\n"
        "02b — 02 + ADC sürücü modeli (referans, seyreltilmiş)\n03_dis_kabuk.step — kabuk tasarımı gelince\n04_tam_arac.step — kabuk, kokpit, camlar dahil tam model (kabuk gelince)\n"
        "Renksiz; araç koordinatı X geri, Y yukarı, Z sola, mm.\n", encoding="utf-8")
