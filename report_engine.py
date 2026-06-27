# -*- coding: utf-8 -*-
"""Formatting engine that mirrors the original COER project-report layout."""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

BLUE = RGBColor(0x44, 0x6F, 0xC4)
BLUE_HEX = "446FC4"
ASSETS = os.path.join(os.path.dirname(__file__), "report_assets")
FONT = "Times New Roman"
CODEFONT = "Consolas"


def _set_font(run, name=FONT, size=12, bold=False, italic=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts')
        rpr.append(rfonts)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rfonts.set(qn(a), name)


def _page_border(section, sz=12, space=24, val="double", color="000000"):
    """Add a full rectangular page border to one section (e.g. the cover)."""
    sectPr = section._sectPr
    existing = sectPr.find(qn('w:pgBorders'))
    if existing is not None:
        sectPr.remove(existing)
    pgBorders = OxmlElement('w:pgBorders')
    pgBorders.set(qn('w:offsetFrom'), 'page')
    for edge in ('top', 'left', 'bottom', 'right'):
        el = OxmlElement('w:' + edge)
        el.set(qn('w:val'), val)
        el.set(qn('w:sz'), str(sz))
        el.set(qn('w:space'), str(space))
        el.set(qn('w:color'), color)
        pgBorders.append(el)
    sectPr.append(pgBorders)


def _border(p, edges=('bottom',), sz=14, space=2, color=BLUE_HEX):
    pPr = p._p.get_or_add_pPr()
    pbdr = pPr.find(qn('w:pBdr'))
    if pbdr is None:
        pbdr = OxmlElement('w:pBdr')
        pPr.append(pbdr)
    for edge in edges:
        el = OxmlElement('w:' + edge)
        el.set(qn('w:val'), 'single')
        el.set(qn('w:sz'), str(sz))
        el.set(qn('w:space'), str(space))
        el.set(qn('w:color'), color)
        pbdr.append(el)


def _field(paragraph, instr, default="1", size=12, bold=False):
    run = paragraph.add_run()
    b = OxmlElement('w:fldChar'); b.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr
    sep = OxmlElement('w:fldChar'); sep.set(qn('w:fldCharType'), 'separate')
    t = OxmlElement('w:t'); t.text = default
    end = OxmlElement('w:fldChar'); end.set(qn('w:fldCharType'), 'end')
    r = run._element
    for e in (b, it, sep, t, end):
        r.append(e)
    _set_font(run, size=size, bold=bold)
    return run


def _page_numbering(section, fmt='decimal', start=1):
    sectPr = section._sectPr
    pg = sectPr.find(qn('w:pgNumType'))
    if pg is None:
        pg = OxmlElement('w:pgNumType')
        sectPr.append(pg)
    pg.set(qn('w:fmt'), fmt)
    pg.set(qn('w:start'), str(start))


def _bookmark(paragraph, name):
    start = OxmlElement('w:bookmarkStart')
    start.set(qn('w:id'), str(abs(hash(name)) % 90000))
    start.set(qn('w:name'), name)
    end = OxmlElement('w:bookmarkEnd')
    end.set(qn('w:id'), str(abs(hash(name)) % 90000))
    paragraph._p.insert(0, start)
    paragraph._p.append(end)


def _shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hex_fill)
    tcPr.append(sh)


def _cell_border(cell, color="999999", sz=4):
    tcPr = cell._tc.get_or_add_tcPr()
    tb = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        e = OxmlElement('w:' + edge)
        e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(sz)); e.set(qn('w:color'), color)
        tb.append(e)
    tcPr.append(tb)


class Report:
    def __init__(self):
        self.doc = Document()
        self.figno = 0
        self.tableno = 0
        self._first_in_section = True
        self._setup_base()

    # ----------------------------------------------------------------- base
    def _setup_base(self):
        d = self.doc
        st = d.styles['Normal']
        st.font.name = FONT
        st.font.size = Pt(12)
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn('w:rFonts'))
        if rf is None:
            rf = OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
            rf.set(qn(a), FONT)
        pf = st.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        pf.space_after = Pt(6)
        sec = d.sections[0]
        sec.page_height = Inches(11.69)
        sec.page_width = Inches(8.27)
        sec.left_margin = Inches(1.2)
        sec.right_margin = Inches(1.2)
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.header_distance = Inches(0.5)
        sec.footer_distance = Inches(0.5)
        # cover section: empty header/footer, full rectangular border
        sec.different_first_page_header_footer = False
        _page_border(sec)

    # ------------------------------------------------------------ sections
    def _decorate_section(self, sec):
        sec.page_height = Inches(11.69); sec.page_width = Inches(8.27)
        sec.left_margin = Inches(1.76); sec.right_margin = Inches(0.95)
        sec.top_margin = Inches(1.0); sec.bottom_margin = Inches(1.0)
        sec.header_distance = Inches(0.5); sec.footer_distance = Inches(0.5)
        # strip any page border inherited from the cover section
        _inherited = sec._sectPr.find(qn('w:pgBorders'))
        if _inherited is not None:
            sec._sectPr.remove(_inherited)
        # header: logo + blue rule
        sec.header.is_linked_to_previous = False
        h = sec.header.paragraphs[0]
        h.text = ''
        h.alignment = WD_ALIGN_PARAGRAPH.LEFT
        logo = os.path.join(ASSETS, "p0_x9.png")
        if os.path.exists(logo):
            r = h.add_run()
            r.add_picture(logo, height=Inches(0.42))
        _border(h, edges=('bottom',))
        # footer: blue rule + name, then page number
        sec.footer.is_linked_to_previous = False
        f0 = sec.footer.paragraphs[0]
        f0.text = ''
        f0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = f0.add_run(" Atul Singh (220060101038)")
        _set_font(run, size=12)
        _border(f0, edges=('top',))
        f1 = sec.footer.add_paragraph()
        f1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _field(f1, "PAGE", default="1", size=12)

    def start_frontmatter(self):
        sec = self.doc.add_section(WD_SECTION.NEW_PAGE)
        self._decorate_section(sec)
        _page_numbering(sec, 'lowerRoman', 1)
        self._first_in_section = True

    def start_mainmatter(self):
        sec = self.doc.add_section(WD_SECTION.NEW_PAGE)
        self._decorate_section(sec)
        _page_numbering(sec, 'decimal', 1)
        self._first_in_section = True

    def pagebreak(self):
        self.doc.add_page_break()

    # ------------------------------------------------------------ headings
    def chapter(self, title, bm=None):
        if not self._first_in_section:
            self.doc.add_page_break()
        self._first_in_section = False
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(14)
        r = p.add_run(title)
        _set_font(r, size=16, bold=True)
        if bm:
            _bookmark(p, bm)
        return p

    def fm_heading(self, title, bm=None, newpage=True):
        if newpage and not self._first_in_section:
            self.doc.add_page_break()
        self._first_in_section = False
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(14)
        r = p.add_run(title)
        _set_font(r, size=16, bold=True)
        if bm:
            _bookmark(p, bm)
        return p

    def section(self, title):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(8)
        r = p.add_run(title)
        _set_font(r, size=14, bold=True)
        return p

    def subsection(self, title):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(title)
        _set_font(r, size=12, bold=True)
        return p

    # ------------------------------------------------------------ body
    def p(self, text, justify=True):
        para = self.doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if justify else WD_ALIGN_PARAGRAPH.LEFT
        para.paragraph_format.space_after = Pt(8)
        r = para.add_run(text)
        _set_font(r, size=12)
        return para

    def rich(self, parts, justify=True):
        """parts: list of (text, bold)."""
        para = self.doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if justify else WD_ALIGN_PARAGRAPH.LEFT
        para.paragraph_format.space_after = Pt(8)
        for text, bold in parts:
            r = para.add_run(text)
            _set_font(r, size=12, bold=bold)
        return para

    def bullets(self, items, lettered=False, start=0):
        letters = "abcdefghijklmnopqrstuvwxyz"
        for i, it in enumerate(items):
            para = self.doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            para.paragraph_format.left_indent = Inches(0.5)
            para.paragraph_format.first_line_indent = Inches(-0.3)
            para.paragraph_format.space_after = Pt(4)
            lead = f"{letters[start+i]}) " if lettered else "•  "
            if isinstance(it, tuple):
                r = para.add_run(lead); _set_font(r, size=12, bold=False)
                r = para.add_run(it[0]); _set_font(r, size=12, bold=True)
                r = para.add_run(it[1]); _set_font(r, size=12)
            else:
                r = para.add_run(lead + it); _set_font(r, size=12)

    # ------------------------------------------------------------ code
    def code(self, table_caption, module_title, code_text):
        self.tableno += 1
        cap = self.doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_before = Pt(8)
        cap.paragraph_format.space_after = Pt(2)
        r = cap.add_run(f"Table {self.tableno}: "); _set_font(r, size=11, bold=True)
        r = cap.add_run(table_caption); _set_font(r, size=11)
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        _cell_border(cell, color="555555", sz=4)
        # title line
        tp = cell.paragraphs[0]
        tp.paragraph_format.space_after = Pt(4)
        tp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        tr = tp.add_run(module_title); _set_font(tr, size=11, bold=True)
        for line in code_text.rstrip("\n").split("\n"):
            cp = cell.add_paragraph()
            cp.paragraph_format.space_after = Pt(0)
            cp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            run = cp.add_run(line if line else " ")
            _set_font(run, name=CODEFONT, size=8.5)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)

    # ------------------------------------------------------------ figures
    def figure(self, img_name, caption, width_in=5.4):
        self.figno += 1
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        path = os.path.join(ASSETS, img_name)
        if os.path.exists(path):
            p.add_run().add_picture(path, width=Inches(width_in))
        cap = self.doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_after = Pt(10)
        r = cap.add_run(f"Figure {self.figno}: "); _set_font(r, size=11, bold=True)
        r = cap.add_run(caption); _set_font(r, size=11)

    def screenshot(self, caption, height_in=2.8):
        self.figno += 1
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(5.4)
        _cell_border(cell, color="AAAAAA", sz=4)
        _shade(cell, "F4F6F9")
        ip = cell.paragraphs[0]
        ip.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = ip.add_run(f"\n\n[ Insert screenshot here ]\n{caption}\n\n")
        _set_font(r, size=11, italic=True, color=RGBColor(0x80, 0x80, 0x80))
        # pad height
        for _ in range(int(height_in * 2)):
            pad = cell.add_paragraph(); pad.paragraph_format.space_after = Pt(0)
            _set_font(pad.add_run(" "), size=11)
        cap = self.doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_after = Pt(10)
        r = cap.add_run(f"Figure {self.figno}: "); _set_font(r, size=11, bold=True)
        r = cap.add_run(caption); _set_font(r, size=11)

    # ------------------------------------------------------------ tables
    def table(self, caption, headers, rows, widths=None):
        self.tableno += 1
        cap = self.doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_before = Pt(8)
        cap.paragraph_format.space_after = Pt(2)
        r = cap.add_run(f"Table {self.tableno}: "); _set_font(r, size=11, bold=True)
        r = cap.add_run(caption); _set_font(r, size=11)
        tbl = self.doc.add_table(rows=1, cols=len(headers))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        hdr = tbl.rows[0].cells
        for i, h in enumerate(headers):
            _cell_border(hdr[i]); _shade(hdr[i], "DCE6F4")
            pp = hdr[i].paragraphs[0]
            pp.paragraph_format.space_after = Pt(2)
            pp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            _set_font(pp.add_run(h), size=11, bold=True)
        for row in rows:
            cells = tbl.add_row().cells
            for i, val in enumerate(row):
                _cell_border(cells[i])
                pp = cells[i].paragraphs[0]
                pp.paragraph_format.space_after = Pt(2)
                pp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
                _set_font(pp.add_run(str(val)), size=11)
        if widths:
            for i, w in enumerate(widths):
                for row in tbl.rows:
                    row.cells[i].width = Inches(w)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)

    # ------------------------------------------------------------ TOC
    def toc_table(self, rows):
        """rows: list of (sno, title, bookmark)."""
        tbl = self.doc.add_table(rows=1, cols=3)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        hdr = tbl.rows[0].cells
        for i, h in enumerate(["S. No", "Title", "Page No."]):
            _cell_border(hdr[i]); _shade(hdr[i], "DCE6F4")
            pp = hdr[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
            _set_font(pp.add_run(h), size=12, bold=True)
        for sno, title, bm in rows:
            cells = tbl.add_row().cells
            _cell_border(cells[0]); _cell_border(cells[1]); _cell_border(cells[2])
            p0 = cells[0].paragraphs[0]; p0.paragraph_format.space_after = Pt(2)
            _set_font(p0.add_run(str(sno)), size=12, bold=True)
            p1 = cells[1].paragraphs[0]; p1.paragraph_format.space_after = Pt(2)
            _set_font(p1.add_run(title), size=12, bold=True)
            p2 = cells[2].paragraphs[0]; p2.paragraph_format.space_after = Pt(2)
            p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if bm:
                _field(p2, f"PAGEREF {bm} \\h", default="x", size=12, bold=True)
            else:
                _set_font(p2.add_run("-"), size=12, bold=True)
        for row in tbl.rows:
            row.cells[0].width = Inches(0.8)
            row.cells[1].width = Inches(4.2)
            row.cells[2].width = Inches(1.0)

    def spacer(self, pts=10):
        para = self.doc.add_paragraph()
        para.paragraph_format.space_after = Pt(pts)

    def save(self, path):
        self.doc.save(path)
