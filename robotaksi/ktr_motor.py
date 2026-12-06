# KTR belge motoru: şablon kapağını korur, içerik bloklarını Times New Roman 12 ile yazar.
import copy, re, os
from lxml.etree import tostring as _ts
etree_tostring = lambda e: _ts(e).decode()
import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_COLOR_INDEX
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
FONT = 'Times New Roman'
MAVI = '2F5597'

def tr_upper(s): return s.replace('i', 'İ').replace('ı', 'I').upper()

KIRP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sekil', '_kirpik')
def kirp(yol, dondur=False):
    # render ve şemalardaki boş kenarı köşe rengine göre kırpar; istenirse 90° döndürür
    from PIL import Image, ImageChops
    os.makedirs(KIRP, exist_ok=True)
    hedef = os.path.join(KIRP, ('r_' if dondur else '') + os.path.basename(os.path.dirname(yol)) + '_' + os.path.basename(yol))
    im = Image.open(yol).convert('RGB')
    arka = Image.new('RGB', im.size, im.getpixel((2, 2)))
    fark = ImageChops.difference(im, arka).convert('L').point(lambda v: 255 if v > 14 else 0)
    kutu = fark.getbbox()
    if kutu:
        p = int(0.02 * max(im.size)); x0, y0, x1, y1 = kutu
        im = im.crop((max(0, x0 - p), max(0, y0 - p), min(im.width, x1 + p), min(im.height, y1 + p)))
    if dondur: im = im.rotate(90, expand=True)
    im.save(hedef); return hedef

class Belge:
    def __init__(self, sablon, kapak_alanlari):
        self.d = d = docx.Document(sablon)
        b = d.element.body
        # kapak alanları
        for t in b.iter(W + 't'):
            for k, v in kapak_alanlari.items():
                if t.text and t.text.strip() == k: t.text = v
        self.genel_tablo = copy.deepcopy(d.tables[0]._tbl)
        els = list(b)
        ic = next(i for i, el in enumerate(els) if el.tag == W + 'p' and docx.text.paragraph.Paragraph(el, d._body).text.strip().startswith('İÇİNDEKİLER'))
        self.sect = els[-1]
        for el in els[ic:-1]: b.remove(el)
        # başlık stillerinden otomatik numarayı kaldır (numaralar elle yazılır, içindekiler ile birebir)
        for s in ('Heading 1', 'Heading 2', 'Heading 3'):
            st = d.styles[s]
            for n in st.element.findall('.//' + qn('w:numPr')): n.getparent().remove(n)
            st.font.name = FONT; st.font.size = Pt(12); st.font.bold = True; st.font.color.rgb = RGBColor(0, 0, 0)
            st.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'), FONT)
            pf = st.paragraph_format; pf.left_indent = Cm(0); pf.first_line_indent = Cm(0)
            pf.space_before = Pt(12 if s == 'Heading 1' else 8); pf.space_after = Pt(6); pf.keep_with_next = True
        self._govde_bolumu(Cm(3.4))
        self.h = [0, 0, 0]; self.sekil = 0; self.tablo = 0; self.basliklar = []
    def _govde_bolumu(self, ust):
        # kapak bölümü şablondaki gibi kalır; gövde için ayrı bölüm, kendi üstbilgisi (filigran aynı sayfa konumunda)
        d = self.d; b = d.element.body
        kapak_sect = copy.deepcopy(self.sect)
        for br in list(b.iter(qn('w:br'))):
            if br.get(qn('w:type')) == 'page': br.getparent().remove(br)
        # kapağın son görselli paragrafından sonraki boş paragraflar taşma yapmasın: bölüm sonu o paragrafa
        els = list(b)[:-1]
        son = max(i for i, el in enumerate(els) if el.find('.//' + qn('w:drawing')) is not None)
        for el in els[son + 1:]:
            if not ''.join(el.itertext()).strip(): b.remove(el)
        els[son].get_or_add_pPr().append(kapak_sect)
        sec = d.sections[-1]
        eski = sec.header.part if not sec.header.is_linked_to_previous else None
        for ref in self.sect.findall(qn('w:headerReference')): self.sect.remove(ref)
        sec = d.sections[-1]
        eski_part = d.sections[0].header.part
        sec.header.is_linked_to_previous = False
        yeni_part = sec.header.part
        hdr = sec.header._element
        for x in list(hdr): hdr.remove(x)
        for x in eski_part.element: hdr.append(copy.deepcopy(x))
        xml_rid = set(re.findall(r'r:id="(rId\d+)"', etree_tostring(hdr)))
        for rid in xml_rid:
            rel = eski_part.rels[rid]
            yeni = yeni_part.relate_to(rel.target_part, rel.reltype)
            for el in hdr.iter():
                for k, v in list(el.attrib.items()):
                    if v == rid and k.endswith('}id'): el.set(k, yeni)
        kay = ust.pt
        for el in hdr.iter('{urn:schemas-microsoft-com:vml}shape'):
            st = el.get('style'); m = re.search(r'margin-top:(-?[\d.]+)pt', st)
            if m: el.set('style', st.replace(m.group(0), f'margin-top:{float(m.group(1)) - kay:.2f}pt'))
        sec.top_margin = ust; sec.header_distance = Cm(1.25); sec.bottom_margin = Cm(2.3)
        from docx.enum.section import WD_SECTION
        sec.start_type = WD_SECTION.NEW_PAGE
    # --- yardımcılar
    def _p(self, style=None):
        p = OxmlElement('w:p'); self.sect.addprevious(p)
        par = docx.text.paragraph.Paragraph(p, self.d._body)
        if style: par.style = self.d.styles[style]
        return par
    def _runs(self, par, text, size=12, bold=False, italic=False):
        # **kalın** ve [[vurgulu yer tutucu]] işaretlerini çözer
        for parca in re.split(r'(\*\*.+?\*\*|\[\[.+?\]\])', text):
            if not parca: continue
            b, hl = bold, False
            if parca.startswith('**'): parca, b = parca[2:-2], True
            elif parca.startswith('[['): parca, hl = '[' + parca[2:-2] + ']', True
            r = par.add_run(parca); r.font.name = FONT; r.font.size = Pt(size); r.bold = b; r.italic = italic
            r._r.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'), FONT)
            if hl: r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        return par
    def sayfa(self):
        p = self._p(); p.add_run().add_break(WD_BREAK.PAGE)
    def h1(self, t, yeni_sayfa=True):
        self.h = [self.h[0] + 1, 0, 0]; self.sekil = self.tablo = 0
        if yeni_sayfa: self.sayfa()
        no = f'{self.h[0]}.'; p = self._p('Heading 1'); self._runs(p, f'{no} {tr_upper(t)}', bold=True)
        self.basliklar.append((1, f'{no} {tr_upper(t)}'))
    def h2(self, t):
        self.h = [self.h[0], self.h[1] + 1, 0]
        no = f'{self.h[0]}.{self.h[1]}.'; p = self._p('Heading 2'); self._runs(p, f'{no} {t}', bold=True)
        self.basliklar.append((2, f'{no} {t}'))
    def h3(self, t):
        self.h[2] += 1
        no = f'{self.h[0]}.{self.h[1]}.{self.h[2]}.'; p = self._p('Heading 3'); self._runs(p, f'{no} {t}', bold=True)
    def p(self, t, size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, italic=False):
        par = self._p(); self._runs(par, t, size=size, italic=italic); par.alignment = align
        pf = par.paragraph_format; pf.space_after = Pt(6); pf.line_spacing = 1.15; pf.first_line_indent = Cm(0)
        return par
    def madde(self, liste, size=12):
        for m in liste:
            par = self._p(); self._runs(par, '• ' + m, size=size); par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            pf = par.paragraph_format; pf.left_indent = Cm(0.6); pf.first_line_indent = Cm(-0.4); pf.space_after = Pt(3); pf.line_spacing = 1.1
    def _caption(self, text):
        par = self._p(); self._runs(par, text, size=10, italic=False); par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.paragraph_format.space_after = Pt(8); par.runs[0].bold = True
        return par
    def sekil_ekle(self, yol, en_cm, aciklama, dondur=False):
        self.sekil += 1
        par = self._p(); par.alignment = WD_ALIGN_PARAGRAPH.CENTER; par.paragraph_format.keep_with_next = True
        par.paragraph_format.space_before = Pt(4)
        par.add_run().add_picture(kirp(yol, dondur), width=Cm(en_cm))
        c = self._caption(f'Şekil {self.h[0]}.{self.sekil}. '); self._runs(c, aciklama, size=10)
        return f'Şekil {self.h[0]}.{self.sekil}'
    def sekil_yan(self, yollar, en_cm, aciklama, yuk=None):
        self.sekil += 1
        en_cm = min(en_cm, 7.3)
        par = self._p(); par.alignment = WD_ALIGN_PARAGRAPH.CENTER; par.paragraph_format.keep_with_next = True
        for i, y in enumerate(yollar):
            par.add_run().add_picture(kirp(y), width=Cm(en_cm), height=Cm(yuk) if yuk else None)
            if i < len(yollar) - 1: par.add_run(' ')
        c = self._caption(f'Şekil {self.h[0]}.{self.sekil}. '); self._runs(c, aciklama, size=10)
    def tablo_ekle(self, aciklama, basliklar, satirlar, genislik=None, size=10, ilk_kalin=False):
        self.tablo += 1
        c = self._caption(f'Tablo {self.h[0]}.{self.tablo}. '); self._runs(c, aciklama, size=10)
        c.paragraph_format.keep_with_next = True; c.paragraph_format.space_after = Pt(3)
        t = self.d.add_table(rows=1 + len(satirlar), cols=len(basliklar))
        self.sect.addprevious(t._tbl)
        t.style = self.d.styles['Table Grid']; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for j, b in enumerate(basliklar):
            cell = t.rows[0].cells[j]; self._hucre(cell, b, size, True, renk='FFFFFF'); self._golge(cell, MAVI)
        for i, s in enumerate(satirlar):
            for j, v in enumerate(s):
                self._hucre(t.rows[i + 1].cells[j], str(v), size, ilk_kalin and j == 0)
                if i % 2 == 1: self._golge(t.rows[i + 1].cells[j], 'EEF2F8')
        # başlık satırı tekrar etsin, satırlar bölünmesin
        trPr = t.rows[0]._tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); trPr.append(h)
        for r in t.rows:
            cs = OxmlElement('w:cantSplit'); r._tr.get_or_add_trPr().append(cs)
        genislik = genislik or [1] * len(basliklar)
        top = sum(genislik); ws = [Cm(16.0 * g / top) for g in genislik]
        t.autofit = False
        grid = t._tbl.tblGrid
        for gc, w in zip(grid.findall(qn('w:gridCol')), ws): gc.set(qn('w:w'), str(int(w.twips)))
        tblPr = t._tbl.tblPr; tw = tblPr.find(qn('w:tblW'))
        if tw is None: tw = OxmlElement('w:tblW'); tblPr.append(tw)
        tw.set(qn('w:w'), str(int(Cm(16).twips))); tw.set(qn('w:type'), 'dxa')
        for r in t.rows:
            for j, c in enumerate(r.cells): c.width = ws[j]
        sp = self._p(); sp.paragraph_format.space_after = Pt(4)
        return t
    def _hucre(self, cell, text, size, bold=False, renk=None):
        p = cell.paragraphs[0]
        self._runs(p, text, size=size, bold=bold)
        if renk:
            for r in p.runs: r.font.color.rgb = RGBColor.from_string(renk)
        p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1); p.paragraph_format.line_spacing = 1.0
    def _golge(self, cell, renk):
        tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), renk); tcPr.append(shd)
    def genel_ozellikler(self, degerler):
        t = copy.deepcopy(self.genel_tablo); self.sect.addprevious(t)
        tab = docx.table.Table(t, self.d._body)
        for r in tab.rows[1:]:
            k = r.cells[0].text.strip()
            if k in degerler:
                c = r.cells[2]
                for x in c.paragraphs[1:]: x._p.getparent().remove(x._p)
                for x in list(c.paragraphs[0].runs): x._r.getparent().remove(x._r)
                self._runs(c.paragraphs[0], degerler[k], size=11)
        self._p()
    def icindekiler(self, sayfalar=None):
        p = self._p(); self._runs(p, 'İÇİNDEKİLER', bold=True); p.paragraph_format.space_after = Pt(10)
        self._toc_yer = p
        return p
    def toc_doldur(self, sayfalar):
        # içindekiler: başlıklardan sonra, sekmeli noktalı satırlar
        anchor = self._toc_yer
        for (lv, t), sf in zip(self.basliklar, sayfalar):
            p = OxmlElement('w:p'); anchor._p.addnext(p); par = docx.text.paragraph.Paragraph(p, self.d._body); anchor = par
            pPr = p.get_or_add_pPr(); tabs = OxmlElement('w:tabs'); tab = OxmlElement('w:tab')
            tab.set(qn('w:val'), 'right'); tab.set(qn('w:leader'), 'dot'); tab.set(qn('w:pos'), str(int(Cm(16).twips if hasattr(Cm(16),'twips') else 9070)))
            tabs.append(tab); pPr.append(tabs)
            self._runs(par, t + '\t' + str(sf), size=12 if lv == 1 else 11, bold=(lv == 1))
            par.paragraph_format.left_indent = Cm(0 if lv == 1 else 0.6); par.paragraph_format.space_after = Pt(2 if lv == 2 else 4)
    def kaydet(self, yol): self.d.save(yol)
