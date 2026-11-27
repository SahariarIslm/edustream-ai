"""Build EduStream_DSA_Record.pdf from DSA_LOG.md.

Usage: python build_pdf.py   (needs: pip install reportlab)
Supports: # headings, paragraphs, - bullets, | tables |, `code`, **bold**.
"""
import re
import sys
from datetime import date
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

HERE = Path(__file__).resolve().parent
SRC = HERE / "DSA_LOG.md"
OUT = HERE / "EduStream_DSA_Record.pdf"

styles = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=styles["BodyText"], fontSize=10, leading=14)
CELL = ParagraphStyle("cell", parent=BODY, fontSize=8.5, leading=11)
HEAD_CELL = ParagraphStyle("hcell", parent=CELL, fontName="Helvetica-Bold",
                           textColor=colors.white)
H = {1: ParagraphStyle("h1", parent=styles["Title"], fontSize=20, spaceAfter=8),
     2: ParagraphStyle("h2", parent=styles["Heading2"], fontSize=14,
                       spaceBefore=12, spaceAfter=6,
                       textColor=colors.HexColor("#1f3a5f")),
     3: ParagraphStyle("h3", parent=styles["Heading3"], fontSize=11.5,
                       spaceBefore=8, spaceAfter=4)}


def inline(text):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`(.+?)`", r'<font face="Courier" color="#8a1c1c">\1</font>', text)
    return text


def make_table(rows, width):
    rows = [r for r in rows if not re.fullmatch(r"\|?[\s:\-|]+\|?", r)]
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    data = [[Paragraph(inline(c), HEAD_CELL if i == 0 else CELL) for c in row]
            for i, row in enumerate(cells)]
    ncol = len(cells[0])
    lens = [max(len(r[j]) if j < len(r) else 0 for r in cells) for j in range(ncol)]
    weights = [min(max(l, 8), 60) for l in lens]
    total = sum(weights)
    t = Table(data, colWidths=[width * w / total for w in weights], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3a5f")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b8c2cc")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f2f5f8")]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def build():
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=18 * mm,
                            rightMargin=18 * mm, topMargin=18 * mm,
                            bottomMargin=18 * mm, title="EduStream AI — DSA Usage Record")
    width = A4[0] - 36 * mm
    story, table_buf, para_buf = [], [], []

    def flush_para():
        if para_buf:
            story.append(Paragraph(inline(" ".join(para_buf)), BODY))
            story.append(Spacer(1, 4))
            para_buf.clear()

    def flush_table():
        if table_buf:
            story.append(make_table(table_buf, width))
            story.append(Spacer(1, 8))
            table_buf.clear()

    for line in SRC.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("|"):
            flush_para(); table_buf.append(s); continue
        flush_table()
        if not s:
            flush_para()
        elif m := re.match(r"(#{1,3})\s+(.*)", s):
            flush_para(); story.append(Paragraph(inline(m.group(2)), H[len(m.group(1))]))
        elif s.startswith("- "):
            flush_para(); story.append(Paragraph(inline(s[2:]), BODY, bulletText="•"))
        else:
            para_buf.append(s)
    flush_para(); flush_table()

    def footer(canvas, d):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.grey)
        canvas.drawString(18 * mm, 10 * mm, f"EduStream AI · DSA Record · built {date.today()}")
        canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {d.page}")
        canvas.restoreState()

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    sys.exit(build())
