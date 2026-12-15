# /// script
# dependencies = ["cad[build123d]", "scipy"]
# ///
"""VCN-v8-100 Rev B (15 Ara 2026), sayfa 2–3: madde 46h sökülebilir boru (A1) — CAD'den (src/bagaj_46h.py) eng_drawing projeksiyonu.
Çalıştır: cad run araclar/sase_46h_cizim.py → rapor/plan/cizim/VCN-v8-100_46h_{boru,sabit}.pdf; sayfa 1: CIZIM_SET=sase araclar/cizim_gorunus.py + cizim_pafta_v11.py; üçü pypdf ile VCN-v8-100_sase.pdf (3 sayfa)
Yerel koordinat: orijin boru ekseni ortası (araç x 2680, y 722, z 0); boru ekseni çizimde X (araç Z, sola +)."""
import sys
from pathlib import Path
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import bagaj_46h as BG

OUT = ROOT / "rapor/plan/cizim"; OUT.mkdir(parents=True, exist_ok=True)
P = {p.label: p for p in BG.parcalar()}
def yerel(s):
    return s.moved(bd.Location((-BG.X0, -BG.Y0, 0))).rotate(bd.Axis.Y, 90)     # araç (x, y, z) → çizim (z, y, −x)
D45 = BG.DELIK_R / 2 ** 0.5
REV = [("A", "2026-12-07", "ŞASE v4 (v8 STEP)"), ("B", "2026-12-15", "46h: B066 SÖKÜLEBİLİR BORU, MANŞON + Ø64×6 FLANŞ, 4× M8")]
ORT = dict(author="OİB VACCİNO", revision="B", revisions=REV, general_tolerance="ISO 2768-m")
z_ic = BG.ZN - BG.MANSON - 2 * BG.FL_T                                  # 198
ORTAK = ["MALZEME: BORU EN AW-6061-T6 Ø30×2; FLANŞ EN AW-6061-T651 LEVHA 6 mm. TIG (ER4043), KÖŞE DİKİŞİ a3 ÇEVRE BOYUNCA SÜREKLİ.",
         "KAYNAK SIRASI: (1) FLANŞLARI BORU/MANŞON UCUNA FİKSTÜRDE KAYNAT. (2) SÖKÜLEBİLİR BORUYU SABİT FLANŞLARA M8 İLE BAĞLA.",
         "(3) TAKILI HALDE MANŞONLARI DÜĞÜM 33/35'E PUNTALA (EKSEN HİZASI), SONRA TAM KAYNAK. (4) SÖK, FLANŞ YÜZLERİNİ KONTROL ET.",
         "FLANŞ YÜZÜ DÜZLEMSELLİĞİ KAYNAK SONRASI 0,1; AŞARSA ALIN TORNASI (FLANŞ ET KALINLIĞI EN AZ 5,5).",
         "M8 DELİKLERİ Ø8,5 r24, 45° ÇAPRAZ (HER FLANŞTA 2): TAKILI HALDE SABİT VE SÖKÜLÜR FLANŞ BİRLİKTE DELİNİR (EŞLEŞME); SOL/SAĞ VE ÜST İŞARETİ VURULUR.",
         "BAĞLANTI: 4× ISO 4017 M8×30 10.9 + ISO 10511 NYLOC, 25 N·m [VARSAYIM, Al FLANŞ]; YARIŞ ÖNCESİ KONTROL LİSTESİNDE.",
         "PENETRANT MUAYENESİ (TÜM DİKİŞLER). KESİM LİSTESİ: export/kesim_46h_ek.csv (A1-1…A1-5)."]

@eng_drawing(out=str(OUT / "VCN-v8-100_46h_boru.pdf"))
def boru():
    g = yerel(P["sase_46h_sokulebilir_boru"])
    s = Sheet("A3", scale=1 / 2, title="46h SÖKÜLEBİLİR BORU (B066 YERİNE)", part_number="VCN-v8-100 / 2", material="EN AW-6061-T6", **ORT,
              notes=[f"BORU Ø30×2 BOYU {2 * z_ic:.0f} (FLANŞ İÇ YÜZLERİ ARASI); FLANŞLAR DAHİL {2 * (z_ic + BG.FL_T):.0f}. 1 ADET."] + ORTAK)
    top, front, right, iso = s.three_views(g, iso=True)
    top.overall(); right.overall()
    top.dim((-z_ic, 0, 0), (z_ic, 0, 0), offset=14, text="BORU <>", tol=0.5)
    right.hole((z_ic + BG.FL_T, -D45, D45), 8.5, thru=True, count=4, label="r24", angle=200)
    right.diameter((z_ic + BG.FL_T, 0, 0), BG.FL_R, angle=120)
    return s

@eng_drawing(out=str(OUT / "VCN-v8-100_46h_sabit.pdf"))
def sabit():
    g = yerel(P["sase_46h_manson_flans_sol"])
    s = Sheet("A3", scale=1.0, title="46h SABİT MANŞON + FLANŞ (SOL; SAĞ AYNA)", part_number="VCN-v8-100 / 3", material="EN AW-6061-T6 / T651", **ORT,
              notes=[f"MANŞON Ø30×2 BOYU {BG.MANSON:.0f}, DÜĞÜM 33 (SAĞ) / 35 (SOL) BORULARINA GÖRE BALIK AĞZI (CAD ŞABLONU). FLANŞ Ø64×6. 1 SOL + 1 SAĞ.",
                     "FLANŞ DIŞ YÜZÜ ARAÇ EKSENİNDEN z = ±204 (+/-0,5); BORU EKSENİ x 2680, y 722 (+/-1,5, ŞASE HARDPOINT TOLERANSI)."] + ORTAK[:2] + ORTAK[3:5])
    top, front, right, iso = s.three_views(g, iso=True)
    front.overall(); right.overall()
    right.hole((z_ic + BG.FL_T, -D45, D45), 8.5, thru=True, count=2, label="r24", angle=200)
    right.diameter((z_ic + BG.FL_T, 0, 0), BG.FL_R, angle=120)
    return s

if __name__ == "__main__":
    for f in (boru, sabit):
        try: print(f(), flush=True)
        except Exception as e: print("HATA", f.__name__, repr(e)[:600], flush=True)
