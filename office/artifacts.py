"""Local bounded document generation, no arbitrary paths or external actions."""
from pathlib import Path
from uuid import uuid4
from .core import ROOT

def create(kind, title, lines):
    if kind not in ("xlsx","docx","pptx","pdf"):
        raise ValueError("UNSUPPORTED_FORMAT")
    if not isinstance(title,str) or not title.strip() or len(title)>150:
        raise ValueError("INVALID_TITLE")
    if not isinstance(lines,list) or not 1<=len(lines)<=100 or any(not isinstance(x,str) or len(x)>500 for x in lines):
        raise ValueError("INVALID_CONTENT")
    folder=ROOT/"var"/"artifacts"
    folder.mkdir(parents=True,exist_ok=True)
    path=folder/(uuid4().hex+"."+kind)
    if kind=="xlsx":
        from openpyxl import Workbook
        book=Workbook()
        sheet=book.active
        for i,value in enumerate([title]+lines,1):
            cell=sheet.cell(i,1,value)
            cell.data_type="s"
        sheet.column_dimensions["A"].width=80
        book.save(path)
    elif kind=="docx":
        from docx import Document
        doc=Document()
        doc.add_heading(title,0)
        for line in lines:
            doc.add_paragraph(line)
        doc.save(path)
    elif kind=="pptx":
        from pptx import Presentation
        deck=Presentation()
        for i in range(0,len(lines),4):
            slide=deck.slides.add_slide(deck.slide_layouts[1])
            slide.shapes.title.text=title
            slide.placeholders[1].text="\n".join(lines[i:i+4])
        deck.save(path)
    else:
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from xml.sax.saxutils import escape
        import os
        font=Path(os.environ.get("WINDIR","C:/Windows"))/"Fonts"/"arial.ttf"
        if not font.is_file():
            raise RuntimeError("UNICODE_FONT_REQUIRED")
        pdfmetrics.registerFont(TTFont("OfficeArial",str(font)))
        styles=getSampleStyleSheet()
        for name in ("Title","BodyText"):
            styles[name].fontName="OfficeArial"
        story=[Paragraph(escape(title),styles["Title"])]
        for line in lines:
            story.extend([Paragraph(escape(line),styles["BodyText"]),Spacer(1,6)])
        SimpleDocTemplate(str(path)).build(story)
    return {"id":path.stem,"filename":path.name,"format":kind}
