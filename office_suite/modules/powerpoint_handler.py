"""
PowerPoint Handler
Create, read, and edit .pptx files using python-pptx.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN


class PowerPointHandler:
    def __init__(self):
        self.presentation = None
        self.file_path = None

    def new_presentation(self):
        self.presentation = Presentation()
        self.file_path = None
        return True

    def open_presentation(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        self.presentation = Presentation(file_path)
        self.file_path = file_path
        return True

    def save_presentation(self, file_path=None):
        if self.presentation is None:
            raise ValueError("No presentation is open")
        save_path = file_path or self.file_path
        if save_path is None:
            raise ValueError("No file path specified")
        self.presentation.save(save_path)
        self.file_path = save_path
        return save_path

    def get_slide_count(self):
        if self.presentation is None:
            return 0
        return len(self.presentation.slides)

    def add_title_slide(self, title, subtitle=""):
        if self.presentation is None:
            self.new_presentation()
        slide_layout = self.presentation.slide_layouts[0]
        slide = self.presentation.slides.add_slide(slide_layout)
        slide.shapes.title.text = title
        if subtitle and slide.placeholders[1]:
            slide.placeholders[1].text = subtitle
        return slide

    def add_content_slide(self, title, content_lines):
        if self.presentation is None:
            self.new_presentation()
        slide_layout = self.presentation.slide_layouts[1]
        slide = self.presentation.slides.add_slide(slide_layout)
        slide.shapes.title.text = title
        body = slide.placeholders[1]
        tf = body.text_frame
        tf.clear()
        for i, line in enumerate(content_lines):
            if i == 0:
                tf.paragraphs[0].text = line
            else:
                p = tf.add_paragraph()
                p.text = line
        return slide

    def add_blank_slide(self):
        if self.presentation is None:
            self.new_presentation()
        slide_layout = self.presentation.slide_layouts[6]
        slide = self.presentation.slides.add_slide(slide_layout)
        return slide

    def add_text_box(self, slide_index, text, left, top, width, height, font_size=18):
        if self.presentation is None:
            return None
        slide = self.presentation.slides[slide_index]
        txBox = slide.shapes.add_textbox(
            Inches(left), Inches(top), Inches(width), Inches(height)
        )
        tf = txBox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.size = Pt(font_size)
        return txBox

    def add_image_to_slide(self, slide_index, image_path, left=1, top=2, width=None):
        if self.presentation is None:
            return None
        slide = self.presentation.slides[slide_index]
        if width:
            slide.shapes.add_picture(image_path, Inches(left), Inches(top), width=Inches(width))
        else:
            slide.shapes.add_picture(image_path, Inches(left), Inches(top))

    def get_slides_info(self):
        if self.presentation is None:
            return []
        result = []
        for i, slide in enumerate(self.presentation.slides):
            shapes_info = []
            for shape in slide.shapes:
                info = {"name": shape.name, "type": shape.shape_type}
                if shape.has_text_frame:
                    info["text"] = shape.text_frame.text
                shapes_info.append(info)
            result.append({"index": i, "layout": slide.slide_layout.name, "shapes": shapes_info})
        return result

    def get_slide_text(self, slide_index):
        if self.presentation is None:
            return ""
        slide = self.presentation.slides[slide_index]
        texts = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                texts.append(shape.text_frame.text)
        return "\n".join(texts)

    def delete_slide(self, slide_index):
        if self.presentation is None:
            return
        rId = self.presentation.slides._sldIdLst[slide_index].rId
        self.presentation.part.drop_rel(rId)
        del self.presentation.slides._sldIdLst[slide_index]
