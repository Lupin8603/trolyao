"""
Word Document Editor Page
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTextEdit, QLineEdit, QComboBox, QFileDialog, QMessageBox,
    QFrame, QSplitter, QListWidget, QListWidgetItem, QSpinBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from design_tokens import Colors, Typography, Spacing, Radius
from modules.word_handler import WordHandler


class WordPage(QWidget):
    def __init__(self):
        super().__init__()
        self.handler = WordHandler()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.XXL, Spacing.XXL, Spacing.XXL, Spacing.XXL)
        layout.setSpacing(Spacing.LG)

        # Header
        header = QHBoxLayout()
        title = QLabel("Word Editor")
        title.setObjectName("pageTitle")
        header.addWidget(title)
        header.addStretch()

        btn_new = QPushButton("New Document")
        btn_new.setObjectName("primaryBtn")
        btn_new.clicked.connect(self.new_document)

        btn_open = QPushButton("Open .docx")
        btn_open.setObjectName("secondaryBtn")
        btn_open.clicked.connect(self.open_document)

        btn_save = QPushButton("Save")
        btn_save.setObjectName("accentBtn")
        btn_save.clicked.connect(self.save_document)

        header.addWidget(btn_new)
        header.addWidget(btn_open)
        header.addWidget(btn_save)
        layout.addLayout(header)

        # Status
        self.status_label = QLabel("No document loaded")
        self.status_label.setObjectName("sectionSubtitle")
        layout.addWidget(self.status_label)

        # Main Content — Splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left Panel — Toolbar + Editor
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(Spacing.MD)

        # Toolbar
        toolbar = QFrame()
        toolbar.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.SURFACE};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.MD}px;
                padding: {Spacing.MD}px;
            }}
        """)
        toolbar_layout = QHBoxLayout(toolbar)
        toolbar_layout.setSpacing(Spacing.SM)

        # Heading level
        toolbar_layout.addWidget(QLabel("Heading:"))
        self.heading_level = QComboBox()
        self.heading_level.addItems(["H1", "H2", "H3", "H4"])
        toolbar_layout.addWidget(self.heading_level)

        btn_add_heading = QPushButton("Add Heading")
        btn_add_heading.setObjectName("secondaryBtn")
        btn_add_heading.clicked.connect(self.add_heading)
        toolbar_layout.addWidget(btn_add_heading)

        toolbar_layout.addWidget(self._separator())

        btn_add_para = QPushButton("Add Paragraph")
        btn_add_para.setObjectName("secondaryBtn")
        btn_add_para.clicked.connect(self.add_paragraph)
        toolbar_layout.addWidget(btn_add_para)

        btn_add_table = QPushButton("Add Table")
        btn_add_table.setObjectName("secondaryBtn")
        btn_add_table.clicked.connect(self.add_table)
        toolbar_layout.addWidget(btn_add_table)

        btn_page_break = QPushButton("Page Break")
        btn_page_break.setObjectName("secondaryBtn")
        btn_page_break.clicked.connect(self.add_page_break)
        toolbar_layout.addWidget(btn_page_break)

        toolbar_layout.addStretch()
        left_layout.addWidget(toolbar)

        # Text editor
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("Type your content here...")
        self.text_edit.setFont(QFont(Typography.FONT_BODY.split(",")[0], Typography.TEXT_BASE))
        self.text_edit.setMinimumHeight(400)
        left_layout.addWidget(self.text_edit)

        splitter.addWidget(left_panel)

        # Right Panel — Document structure
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)

        struct_title = QLabel("Document Structure")
        struct_title.setObjectName("sectionTitle")
        right_layout.addWidget(struct_title)

        self.structure_list = QListWidget()
        self.structure_list.setStyleSheet(f"""
            QListWidget {{
                background-color: {Colors.SURFACE};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.MD}px;
                padding: {Spacing.SM}px;
            }}
            QListWidget::item {{
                padding: {Spacing.SM}px {Spacing.MD}px;
                border-radius: {Radius.SM}px;
            }}
            QListWidget::item:selected {{
                background-color: {Colors.PRIMARY_50};
                color: {Colors.PRIMARY};
            }}
        """)
        right_layout.addWidget(self.structure_list)

        btn_refresh = QPushButton("Refresh Structure")
        btn_refresh.setObjectName("secondaryBtn")
        btn_refresh.clicked.connect(self.refresh_structure)
        right_layout.addWidget(btn_refresh)

        splitter.addWidget(right_panel)
        splitter.setSizes([700, 300])

        layout.addWidget(splitter)

    def _separator(self):
        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.VLine)
        sep.setStyleSheet(f"color: {Colors.BORDER};")
        return sep

    def new_document(self):
        self.handler.new_document()
        self.text_edit.clear()
        self.structure_list.clear()
        self.status_label.setText("New document created")

    def open_document(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Word Document", "", "Word Files (*.docx);;All Files (*)"
        )
        if file_path:
            try:
                self.handler.open_document(file_path)
                text = self.handler.get_text()
                self.text_edit.setPlainText(text)
                self.status_label.setText(f"Opened: {file_path}")
                self.refresh_structure()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

    def save_document(self):
        if self.handler.document is None:
            QMessageBox.warning(self, "Warning", "No document to save")
            return
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Word Document", "document.docx", "Word Files (*.docx)"
        )
        if file_path:
            try:
                saved = self.handler.save_document(file_path)
                self.status_label.setText(f"Saved: {saved}")
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

    def add_heading(self):
        text = self.text_edit.textCursor().selectedText() or "New Heading"
        level = self.heading_level.currentIndex() + 1
        self.handler.add_heading(text, level)
        self.status_label.setText(f"Added H{level}: {text}")
        self.refresh_structure()

    def add_paragraph(self):
        text = self.text_edit.toPlainText()
        if text.strip():
            self.handler.add_paragraph(text)
            self.status_label.setText("Paragraph added")

    def add_table(self):
        self.handler.add_table(3, 3, [
            ["Header 1", "Header 2", "Header 3"],
            ["Data 1", "Data 2", "Data 3"],
            ["Data 4", "Data 5", "Data 6"],
        ])
        self.status_label.setText("3x3 table added")

    def add_page_break(self):
        self.handler.add_page_break()
        self.status_label.setText("Page break added")

    def refresh_structure(self):
        self.structure_list.clear()
        paragraphs = self.handler.get_paragraphs_info()
        for p in paragraphs:
            style = p["style"]
            text = p["text"][:60] + ("..." if len(p["text"]) > 60 else "")
            if "Heading" in style:
                indent = "  " * (int(style.replace("Heading ", "")) - 1) if style.replace("Heading ", "").isdigit() else ""
                item_text = f"{indent}{style}: {text}"
            else:
                item_text = f"  {text}" if text else ""
            if item_text.strip():
                self.structure_list.addItem(item_text)
