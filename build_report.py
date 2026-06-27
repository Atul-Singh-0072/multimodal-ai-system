# -*- coding: utf-8 -*-
"""Build the full Multimodal AI System project report (.docx)."""
import os
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT

from report_engine import Report, _set_font, _cell_border, _shade, ASSETS
import chapters_a as A
import chapters_b as B
import chapters_c as C

TITLE = "Multimodal AI System"
STUDENT = "Atul Singh"
ROLL = "220060101038"
GUIDE = "Mr. Aaditya Rathi"


def cover(R):
    d = R.doc

    def cl(text, size=12, bold=False, sb=0, sa=4, italic=False):
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(sb)
        p.paragraph_format.space_after = Pt(sa)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        r = p.add_run(text)
        _set_font(r, size=size, bold=bold, italic=italic)
        return p

    cl("A", 14, False, 0, 8)
    cl("PROJECT REPORT", 14, True, 0, 8)
    cl("ON", 14, False, 0, 8)
    cl("“MULTIMODAL AI SYSTEM”", 16, True, 0, 4)
    cl("A Unified Multi-Agent Assistant for Text, Document, Vision and Voice Interaction",
       14, True, 0, 8, italic=True)
    cl("Submitted in Partial Fulfillment of the Requirement for the Degree of", 14, False, 0, 8)
    cl("BACHELOR OF TECHNOLOGY", 14, True, 0, 0)
    cl("IN", 14, True, 0, 0)
    cl("COMPUTER SCIENCE AND ENGINEERING", 14, True, 0, 4)

    logo = os.path.join(ASSETS, "p0_x9.png")
    lp = d.add_paragraph(); lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    lp.paragraph_format.space_after = Pt(8)
    if os.path.exists(logo):
        lp.add_run().add_picture(logo, height=Inches(1.9))

    cl("Submitted by:", 14, True, 0, 6)
    cl(STUDENT.upper(), 14, True, 0, 8)
    cl(ROLL, 14, True, 0, 28)

    cl("Under the Supervision of:", 14, True, 0, 6)
    cl(GUIDE, 14, True, 0, 6)
    cl("ASSISTANT PROFESSOR", 14, True, 0, 26)

    cl("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING", 14, True, 0, 14)
    cl("College of Engineering Roorkee", 14, True, 0, 8)
    cl("Veer Madho Singh Bhandari Uttarakhand Technical University", 14, True, 0, 8)
    cl("NH-72, Suddhowala, Dehradun, Uttarakhand, 248007", 14, True, 0, 18)
    cl("Session: 2025 - 2026", 14, True, 0, 4)


def progress_report(R):
    d = R.doc
    R.fm_heading("DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", bm="progress", newpage=False)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _set_font(p.add_run("Project Progress Report"), size=14, bold=True)
    p.paragraph_format.space_after = Pt(10)

    def kv(label, value):
        para = d.add_paragraph(); para.paragraph_format.space_after = Pt(4)
        _set_font(para.add_run(label), size=12, bold=True)
        _set_font(para.add_run(value), size=12)

    kv("Student ID: ", ROLL)
    kv("Student Name: ", STUDENT)
    prog = d.add_paragraph(); prog.paragraph_format.space_after = Pt(4)
    prog.paragraph_format.tab_stops.add_tab_stop(Inches(3.2))
    _set_font(prog.add_run("Program: "), size=12, bold=True)
    _set_font(prog.add_run("B.Tech (CSE)"), size=12)
    prog.add_run("\t")
    _set_font(prog.add_run("Semester/Section: "), size=12, bold=True)
    _set_font(prog.add_run("8th / ‘A’"), size=12)
    kv("Session: ", "Even Semester (2025-2026)")
    kv("Project Mentor Name: ", GUIDE)
    kv("Project Title: ", TITLE)

    h = d.add_paragraph(); h.paragraph_format.space_before = Pt(6); h.paragraph_format.space_after = Pt(4)
    _set_font(h.add_run("Details of Visit to Mentor:"), size=12, bold=True)

    rows = [
        ("1.", "16/02/26", "10:00 AM", "Project idea discussed and the scope of a unified multimodal AI assistant (text, PDF, image, voice) was defined."),
        ("2.", "27/02/26", "11:00 AM", "Project synopsis submitted; discussion on the technology stack (Flask, React, LangGraph, RAG) and the multi-agent architecture."),
        ("3.", "02/03/26", "10:30 AM", "Literature review presented and research gaps in multimodal assistants identified. Introduction and literature review finalised for the report."),
        ("4.", "07/04/26", "11:30 AM", "Demonstration of the chat, RAG and vision modules; feedback on the coordinator routing and RAG retrieval quality."),
        ("5.", "08/05/26", "10:00 AM", "Voice module and frontend presented; final code reviewed and discussion on the structure of the report."),
        ("6.", "30/05/26", "11:00 AM", "Project report and documentation submitted."),
    ]
    tbl = d.add_table(rows=1, cols=5); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, htxt in enumerate(["S.No", "Date", "Time", "Remarks", "Signature"]):
        c = tbl.rows[0].cells[i]; _cell_border(c); _shade(c, "DCE6F4")
        cp = c.paragraphs[0]; cp = cp if False else cp
        _set_font(c.paragraphs[0].add_run(htxt), size=11, bold=True)
    for r in rows:
        cells = tbl.add_row().cells
        for i, v in enumerate(list(r) + [""]):
            _cell_border(cells[i])
            _set_font(cells[i].paragraphs[0].add_run(v), size=11)
            cells[i].paragraphs[0].paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    widths = [0.5, 0.9, 0.9, 3.0, 0.9]
    for row in tbl.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    sp = d.add_paragraph(); sp.paragraph_format.space_before = Pt(24)
    sp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    _set_font(sp.add_run("Project In-Charge Signature"), size=12)


def declaration(R):
    R.fm_heading("CANDIDATE’S DECLARATION", bm="declaration")
    R.rich([
        ("I hereby declare that this project report titled ", False),
        (f"“{TITLE}” ", True),
        ("is an original work done by me under the supervision of ", False),
        (f"{GUIDE}. ", True),
        ("It has not been submitted previously for the award of any degree. The system, its source code, "
         "and the results presented in this report are the outcome of my own effort and study.", False),
    ])
    R.spacer(40)
    for t, b in [(STUDENT, False), (ROLL, False), ("30th May 2026", False)]:
        p = R.doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.paragraph_format.space_after = Pt(2)
        _set_font(p.add_run(t), size=12)


def certificate(R):
    R.fm_heading("CERTIFICATE", bm="certificate")
    R.rich([
        ("This is to certify that the project titled ", False),
        (f"“{TITLE}” ", True),
        ("submitted by ", False),
        (f"{STUDENT}", True),
        (", Roll No. ", False),
        (f"{ROLL}", True),
        (", has been carried out under my guidance and is approved for submission in partial "
         "fulfillment of the requirements for the degree of Bachelor of Technology in "
         "Computer Science and Engineering.", False),
    ])
    R.spacer(36)
    rows = [("Mr. Aaditya Rathi", "Signature"),
            ("Assistant Professor", "(External Examiner)"),
            ("Department of CSE", "Name:"),
            ("College of Engineering Roorkee", "Designation:"),
            ("30th May, 2026", "")]
    tbl = R.doc.add_table(rows=0, cols=2); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for left, right in rows:
        cells = tbl.add_row().cells
        _set_font(cells[0].paragraphs[0].add_run(left), size=12, bold=(left == "Mr. Aaditya Rathi"))
        rp = cells[1].paragraphs[0]; rp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        _set_font(rp.add_run(right), size=12, bold=(right == "Signature"))
    for row in tbl.rows:
        row.cells[0].width = Inches(3.4); row.cells[1].width = Inches(2.4)


def acknowledgement(R):
    R.fm_heading("ACKNOWLEDGEMENT", bm="acknowledgement")
    R.p("I sincerely express my gratitude to Mr. Aaditya Rathi, my project guide, for his valuable "
        "guidance, encouragement, and continuous support throughout the development of this project. "
        "His insights on system design, multi-agent orchestration, and technical writing greatly "
        "shaped the direction and quality of this work. I am also thankful to the Department of "
        "Computer Science and Engineering, College of Engineering Roorkee, for providing the "
        "infrastructure and academic environment necessary to complete this project. Finally, I "
        "extend my heartfelt thanks to my family and friends for their constant motivation and "
        "cooperation.")
    R.spacer(36)
    for t, b in [(STUDENT, True), ("30th May 2026", False)]:
        p = R.doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.paragraph_format.space_after = Pt(2)
        _set_font(p.add_run(t), size=12, bold=b)


def abbreviations(R):
    R.fm_heading("LIST OF ABBREVIATIONS", bm="abbrev")
    pairs = [
        ("AI", "Artificial Intelligence"),
        ("API", "Application Programming Interface"),
        ("ASR", "Automatic Speech Recognition"),
        ("CORS", "Cross-Origin Resource Sharing"),
        ("CSE", "Computer Science and Engineering"),
        ("DFD", "Data Flow Diagram"),
        ("ERD", "Entity-Relationship Diagram"),
        ("FAISS", "Facebook AI Similarity Search"),
        ("GPT", "Generative Pre-trained Transformer"),
        ("HTTP", "HyperText Transfer Protocol"),
        ("JSON", "JavaScript Object Notation"),
        ("LLM", "Large Language Model"),
        ("OCR", "Optical Character Recognition"),
        ("PDF", "Portable Document Format"),
        ("RAG", "Retrieval-Augmented Generation"),
        ("REST", "Representational State Transfer"),
        ("SQL", "Structured Query Language"),
        ("UI", "User Interface"),
        ("URL", "Uniform Resource Locator"),
        ("WSGI", "Web Server Gateway Interface"),
    ]
    R.table("Abbreviations and acronyms used in this report",
            ["Abbreviation", "Full form"],
            [[a, b] for a, b in pairs],
            widths=[1.6, 4.2])


def toc(R):
    R.fm_heading("TABLE OF CONTENTS", bm="toc")
    rows = [
        ("1.", "Progress Report", "progress"),
        ("2.", "Candidate’s Declaration", "declaration"),
        ("3.", "Certificate", "certificate"),
        ("4.", "Acknowledgement", "acknowledgement"),
        ("5.", "Table of Contents", "toc"),
        ("6.", "List of Abbreviations", "abbrev"),
        ("7.", "Abstract", "abstract"),
        ("8.", "Introduction", "introduction"),
        ("9.", "Literature Review", "litreview"),
        ("10.", "System Analysis", "sysanalysis"),
        ("11.", "System Design", "sysdesign"),
        ("12.", "Implementation", "implementation"),
        ("13.", "Testing and Validation", "testing"),
        ("14.", "Results and Discussion", "results"),
        ("15.", "Conclusion and Future Work", "conclusion"),
        ("16.", "References", "references"),
        ("17.", "Appendices", "appendix"),
    ]
    R.toc_table(rows)


def main():
    R = Report()
    cover(R)

    R.start_frontmatter()
    progress_report(R)
    declaration(R)
    certificate(R)
    acknowledgement(R)
    toc(R)
    abbreviations(R)

    R.start_mainmatter()
    A.abstract(R)
    A.introduction(R)
    A.literature_review(R)
    A.system_analysis(R)
    B.system_design(R)
    B.implementation(R)
    C.testing(R)
    C.results(R)
    C.conclusion(R)
    C.references(R)
    C.appendix(R)

    out = os.path.join(os.path.dirname(__file__), "Project Report - Multimodal AI System.docx")
    R.save(out)
    print("SAVED:", out)


if __name__ == "__main__":
    main()
