"""
Word Document Handler
Create, read, and edit .docx files using python-docx.
"""

import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH


class WordHandler:
    def __init__(self):
        self.document = None
        self.file_path = None

    def new_document(self):
        self.document = Document()
        self.file_path = None
        return True

    def open_document(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        self.document = Document(file_path)
        self.file_path = file_path
        return True

    def save_document(self, file_path=None):
        if self.document is None:
            raise ValueError("No document is open")
        save_path = file_path or self.file_path
        if save_path is None:
            raise ValueError("No file path specified")
        self.document.save(save_path)
        self.file_path = save_path
        return save_path

    def add_heading(self, text, level=1):
        if self.document is None:
            self.new_document()
        self.document.add_heading(text, level=level)

    def add_paragraph(self, text, bold=False, italic=False, font_size=None):
        if self.document is None:
            self.new_document()
        para = self.document.add_paragraph()
        run = para.add_run(text)
        run.bold = bold
        run.italic = italic
        if font_size:
            run.font.size = Pt(font_size)
        return para

    def add_table(self, rows, cols, data=None):
        if self.document is None:
            self.new_document()
        table = self.document.add_table(rows=rows, cols=cols)
        table.style = 'Table Grid'
        if data:
            for i, row_data in enumerate(data):
                if i >= rows:
                    break
                for j, cell_text in enumerate(row_data):
                    if j >= cols:
                        break
                    table.cell(i, j).text = str(cell_text)
        return table

    def get_text(self):
        if self.document is None:
            return ""
        return "\n".join([para.text for para in self.document.paragraphs])

    def get_paragraphs_info(self):
        if self.document is None:
            return []
        result = []
        for i, para in enumerate(self.document.paragraphs):
            result.append({
                "index": i,
                "text": para.text,
                "style": para.style.name,
                "alignment": str(para.alignment) if para.alignment else "Left",
            })
        return result

    def get_tables_info(self):
        if self.document is None:
            return []
        result = []
        for i, table in enumerate(self.document.tables):
            rows = []
            for row in table.rows:
                rows.append([cell.text for cell in row.cells])
            result.append({"index": i, "rows": len(table.rows), "cols": len(table.columns), "data": rows})
        return result

    def add_image(self, image_path, width_inches=None):
        if self.document is None:
            self.new_document()
        if width_inches:
            self.document.add_picture(image_path, width=Inches(width_inches))
        else:
            self.document.add_picture(image_path)

    def add_page_break(self):
        if self.document is None:
            self.new_document()
        self.document.add_page_break()
