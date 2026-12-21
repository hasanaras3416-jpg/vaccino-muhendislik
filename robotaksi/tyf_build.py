import copy, sys, os, re
import docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from ortak import *
from docx.oxml import OxmlElement
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(H)
SABLON = sys.argv[1]; CIKTI = sys.argv[2]
d = docx.Document(SABLON)
body = d.element.body
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

# Kapak: takım adı (sdt içinde iki kopya: DrawingML + VML)
for t in body[0].iter(W + 't'):
    if t.text == 'TAKIM ADI:': t.text = 'TAKIM ADI: OİB VACCİNO'
    if t.text == 'BAŞVURU ID:': t.text = 'BAŞVURU ID: ……………'

paras = [docx.text.paragraph.Paragraph(el, d) for el in body if el.tag == W + 'p']
def find(txt): return next(p for p in paras if p.text.strip().startswith(txt))
# "Dikkat edilmesi gereken hususlar" talimatları kaldırılır
for p in paras:
    t = p.text.strip()
    if t.startswith('TEKNİK YETERLİLİK FORMU DOLDURULURKEN'):
        for r in list(p.runs): r._r.getparent().remove(r._r)   # kapak sayfasını tutan paragraf boş kalır
        for x in list(p._p): p._p.remove(x)
        p.style = d.styles['Normal']
    elif p.style.name == 'List Paragraph' and t: p._p.getparent().remove(p._p)

TAKIM = ('OİB VACCİNO, Otomotiv Endüstrisi İhracatçıları Birliği Mesleki ve Teknik Anadolu Lisesi öğrencilerinden oluşan '
 'disiplinler arası bir otonom araç takımıdır. 2026 sezonunda Özgün Araç kategorisinde Teknik Yeterlilik Formu ve Kritik '
 'Tasarım Raporu aşamalarını geçtik; test videosu aşamasında elendik ve bu deneyimi 2027 planının merkezine koyduk. '
 'Takım mekanik, elektrik-elektronik, yazılım ve PR birimlerinden oluşur. Şaseyi, süspansiyonu, motor sürücüsünü ve '
 'kontrol kartlarını kendimiz tasarlıyoruz. Takım kaptanı Hasan Aras Aslan ve danışman öğretmenimizin rehberliğinde '
 'çalışmalara erken başlayarak araç üzerinde uzun bir test dönemi hedefliyoruz.')
GOREVLER = [
 ('Takım kaptanı', 'Proje yönetimi, sistem mühendisliği, kural uyumu, takvim ve bütçe.'),
 ('Mekanik birimi', 'CAD ve analiz (şase, FEM, kinematik); kesim, TIG kaynak ve montaj; süspansiyon, direksiyon, fren ve aktarma.'),
 ('Elektrik-elektronik birimi', 'Batarya, BMS ve güç dağıtımı; SEM-G4 motor sürücü; kontrol kartları, CAN, kablo demeti ve sürücü ekranı.'),
 ('Yazılım birimi', 'Algılama (kamera, LiDAR, derin öğrenme); haritalama, lokalizasyon ve planlama; kontrol, simülasyon ve test otomasyonu.'),
 ('PR birimi', 'Sponsorluk ve sosyal medya; rapor düzeni, bütçe takibi ve test videosu kurgusu.'),
]
ARAC_TXT = ('Vaccino V12, takımımızın sıfırdan tasarladığı tek kişilik, dört tekerli, arkadan itişli, karbon fiber GT kabuklu elektrikli bir şehir aracıdır. '
 'Alüminyum boru uzay kafes şase, dört köşede çift salıncak ve 48 V 1 kW diferansiyelli motor kullanır; motoru kendi tasarımımız SEM-G4 '
 'sürücüsü yönetir. Direksiyon kavramalı step motorla, fren takım tasarımı motorlu bilyalı vida ünitesiyle elektronik kontrol edilir; '
 'sürücünün mekanik hattı her zaman önceliklidir. Çatıdaki 360° LiDAR ve stereo kamera, Jetson AGX Orin üzerindeki ROS 2 yazılımını '
 'besler. Görevler pist haritası, derin öğrenmeli algılama ve durum makinesiyle yürütülecektir.')
for ad, txt in (('takım', TAKIM), ('araç', ARAC_TXT)):
    n = len(txt.split()); print(ad, 'kelime', n); assert n <= 100

def para_after(anchor, text=None, bold_lead=None, size=11, image=None, width=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    new = OxmlElement('w:p')
    anchor._p.addnext(new)
    p = docx.text.paragraph.Paragraph(new, anchor._parent)
    p.style = d.styles['Normal']
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True; r.font.size = Pt(size); r.font.name = 'Trebuchet MS'
    if text:
        r = p.add_run(text); r.font.size = Pt(size); r.font.name = 'Trebuchet MS'
    if image:
        p.add_run().add_picture(image, width=width)
    p.alignment = align
    p.paragraph_format.space_after = Pt(6); p.paragraph_format.space_before = Pt(0); p.paragraph_format.line_spacing = 1.1
    return p

h = find('TAKIM ORGANİZASYONU')
a = para_after(h, TAKIM, 'Takım tanıtımı: ')
a = para_after(a, bold_lead='Görev dağılımı ve ekip organizasyon şeması:')
for k, v in GOREVLER: a = para_after(a, v, f'• {k}: ', size=10, align=WD_ALIGN_PARAGRAPH.LEFT)
a = para_after(a, image=os.path.join(H, 'sekil/org.png'), width=Cm(13.5), align=WD_ALIGN_PARAGRAPH.CENTER)
h2 = find('ARAÇ TANITIMI')
# araç tanıtımını yeni sayfaya al
from docx.enum.text import WD_BREAK
h2.paragraph_format.page_break_before = True
a = para_after(h2, ARAC_TXT, 'Araç tanıtımı: ')

# Tablolar
T = d.tables
FS = 9
def doldur_genel(t):
    deger = {r[0]: r[2] for r in ARAC}
    deger.update({'Şasi': 'Alüminyum EN AW-6061-T6 boru uzay kafes (Ø30×2, TIG)',
      'Fren Sistemi': 'Hidrolik disk (4 × Ø160), çift ana merkez: pedal + motorlu (brake-by-wire)',
      'Direksiyon Sistemi': 'Kremayer + kavramalı step motor (steer-by-wire), mekanik yedekli',
      'Motor': '48 V fırçasız DC (BLDC), entegre diferansiyelli', 'Motor Gücü': '1,0',
      'Batarya': 'LiFePO4 (LFP), 15s3p, 864 Wh', 'Batarya Kapasitesi': '18',
      'Batarya Maksimum Volt': '54,75', 'Batarya Hücre Sayısı': '45 (15 seri × 3 paralel)'})
    for r in t.rows[2:]:
        c = uniq_cells(r)
        if c[0].text.strip() in deger: set_cell(c[2], deger[c[0].text.strip()], size=10, font='Trebuchet MS')
        else: print('eşleşmedi', c[0].text)
doldur_genel(T[0])

def doldur_bilesen(t, veri, resimler=None, FS=FS):
    satirlar = t.rows
    ornek = satirlar[2]._tr
    veri_sat = list(satirlar[2:10])
    while len(veri_sat) < len(veri):
        yeni = copy.deepcopy(ornek); veri_sat[-1]._tr.addnext(yeni)
        veri_sat.append(docx.table._Row(yeni, t))
    for r in veri_sat[len(veri):]: r._tr.getparent().remove(r._tr)
    toplam = 0
    for r, (b, u, m, o, f) in zip(veri_sat, veri):
        c = uniq_cells(r)
        set_cell(c[0], b, FS, bold=True, font='Trebuchet MS'); set_cell(c[1], u, FS, font='Trebuchet MS'); set_cell(c[2], m, FS, font='Trebuchet MS'); set_cell(c[3], o, FS, font='Trebuchet MS')
        set_cell(c[4], fmt_tl(f) if isinstance(f, (int, float)) else f, FS, font='Trebuchet MS', align=WD_ALIGN_PARAGRAPH.CENTER)
        if isinstance(f, (int, float)): toplam += f
    for r in t.rows[2:]:
        for h in r._tr.findall('.//' + W + 'trHeight'): h.getparent().remove(h)
    rows = t.rows
    tc = uniq_cells(rows[-2]); set_cell(tc[-1], fmt_tl(toplam), 10, bold=True, font='Trebuchet MS', align=WD_ALIGN_PARAGRAPH.CENTER)
    son = rows[-1]
    if resimler:
        c = uniq_cells(son)[0]
        p = set_cell(c, 'Vaccino V12 CAD montajı (kabuk gizli): izometrik görünüş, sürücülü yan görünüş, ön köşe ve arka köşe.', 8, font='Trebuchet MS', align=WD_ALIGN_PARAGRAPH.CENTER)
        p1 = c.add_paragraph(); p1.alignment = WD_ALIGN_PARAGRAPH.CENTER   # 21 Ara: dört görsel tek satırda (tablo tek sayfaya sığsın)
        for im in resimler: p1.add_run().add_picture(im, width=Cm(3.2)); p1.add_run(' ')
    else:
        son._tr.getparent().remove(son._tr)
    return toplam

S = os.path.join(V, 'rapor/v12_mekanik')   # 21 Ara: V12 kabuksuz görüntüleri (araclar/v12_mekanik_render.py)
tm = doldur_bilesen(T[1], MEKANIK, FS=8, resimler=[f'{S}/kabuksuz_on34.png', f'{S}/kabuksuz_yan.png', f'{S}/on_kose.png', f'{S}/arka_kose.png'])
te = doldur_bilesen(T[2], ELEKTRONIK); ts = doldur_bilesen(T[3], SENSOR)
print('toplamlar', tm, te, ts, tm + te + ts)

def doldur_iki(t, veri, ilk=2, ekle=True):
    rows = list(t.rows)
    sat = rows[ilk:-1]
    ornek = sat[0]._tr
    while len(sat) < len(veri):
        yeni = copy.deepcopy(ornek); sat[-1]._tr.addnext(yeni); sat.append(docx.table._Row(yeni, t))
    for r in sat[len(veri):]: r._tr.getparent().remove(r._tr)
    for r, (a, b) in zip(sat, veri):
        c = uniq_cells(r); set_cell(c[0], a, FS, bold=True, font='Trebuchet MS'); set_cell(c[1], b, FS, font='Trebuchet MS')
    rows[-1]._tr.getparent().remove(rows[-1]._tr)
doldur_iki(T[4], ALGORITMA); doldur_iki(T[5], OZGUN); doldur_iki(T[6], GOREV)
# tablodan sonraki boş paragraflar da gereksiz sayfa üretmesin
for t in d.tables:
    nxt = t._tbl.getnext()
    while nxt is not None and nxt.tag == W + 'p' and not ''.join(nxt.itertext()).strip() and 'sectPr' not in docx.oxml.xmlchemy.serialize_for_reading(nxt):
        nn = nxt.getnext(); nxt.getparent().remove(nxt); nxt = nn
for t in d.tables:
    prev = t._tbl.getprevious()
    while prev is not None and prev.tag == W + 'p' and not ''.join(prev.itertext()).strip() and 'w:drawing' not in docx.oxml.xmlchemy.serialize_for_reading(prev):
        pp = prev.getprevious(); prev.getparent().remove(prev); prev = pp
    br = OxmlElement('w:p'); t._tbl.addprevious(br)
    bp = docx.text.paragraph.Paragraph(br, d._body)
    bp.paragraph_format.space_after = Pt(0); bp.paragraph_format.space_before = Pt(0); bp.paragraph_format.line_spacing = Pt(1)
    t.rows[0].cells[0].paragraphs[0].paragraph_format.page_break_before = True
for i, el in enumerate(list(body)[:4]): print('govde', i, el.tag[-3:], ''.join(el.itertext())[:60])
d.save(CIKTI); print('kaydedildi', CIKTI)
