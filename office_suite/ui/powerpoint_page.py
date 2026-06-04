"""
PowerPoint Presentation Editor Page
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTextEdit, QLineEdit, QFileDialog, QMessageBox,
    QFrame, QListWidget, QListWidgetItem, QSplitter
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from design_tokens import Colors, Typography, Spacing, Radius
from modules.powerpoint_handler import PowerPointHandler


class SlidePreview(QFrame):
    def __init__(self, index, title, content_preview):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.SURFACE};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.MD}px;
                padding: {Spacing.LG}px;
                min-height: 80px;
            }}
            QFrame:hover {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        layout = QVBoxLayout(self)
        layout.setSpacing(Spacing.XS)

        idx_label = QLabel(f"Slide {index + 1}")
        idx_label.setStyleSheet(
            f"color: {Colors.TEXT_MUTED}; font-size: {Typography.TEXT_SM}px; font-weight: 600; border: none;"
        )

        title_label = QLabel(title or "(No title)")
        title_label.setStyleSheet(
            f"color: {Colors.TEXT_PRIMARY}; font-size: {Typography.TEXT_BASE}px; font-weight: 600; border: none;"
        )
        title_label.setWordWrap(True)

        content_label = QLabel(content_preview[:80] + "..." if len(content_preview) > 80 else content_preview)
        content_label.setStyleSheet(
            f"color: {Colors.TEXT_SECONDARY}; font-size: {Typography.TEXT_SM}px; border: none;"
        )
        content_label.setWordWrap(True)

        layout.addWidget(idx_label)
        layout.addWidget(title_label)
        layout.addWidget(content_label)


class PowerPointPage(QWidget):
    def __init__(self):
        super().__init__()
        self.handler = PowerPointHandler()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.XXL, Spacing.XXL, Spacing.XXL, Spacing.XXL)
        layout.setSpacing(Spacing.LG)

        # Header
        header = QHBoxLayout()
        title = QLabel("PowerPoint Editor")
        title.setObjectName("pageTitle")
        header.addWidget(title)
        header.addStretch()

        btn_new = QPushButton("New Presentation")
        btn_new.setObjectName("primaryBtn")
        btn_new.clicked.connect(self.new_presentation)

        btn_open = QPushButton("Open .pptx")
        btn_open.setObjectName("secondaryBtn")
        btn_open.clicked.connect(self.open_presentation)

        btn_save = QPushButton("Save")
        btn_save.setObjectName("accentBtn")
        btn_save.clicked.connect(self.save_presentation)

        header.addWidget(btn_new)
        header.addWidget(btn_open)
        header.addWidget(btn_save)
        layout.addLayout(header)

        # Status
        self.status_label = QLabel("No presentation loaded")
        self.status_label.setObjectName("sectionSubtitle")
        layout.addWidget(self.status_label)

        # Main Content
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left — Slide controls
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(Spacing.MD)

        # Add slide controls
        add_frame = QFrame()
        add_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.SURFACE};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.LG}px;
                padding: {Spacing.XL}px;
            }}
        """)
        add_layout = QVBoxLayout(add_frame)
        add_layout.setSpacing(Spacing.MD)

        add_title = QLabel("Add New Slide")
        add_title.setObjectName("sectionTitle")
        add_layout.addWidget(add_title)

        add_layout.addWidget(QLabel("Slide Title:"))
        self.slide_title_input = QLineEdit()
        self.slide_title_input.setPlaceholderText("Enter slide title...")
        add_layout.addWidget(self.slide_title_input)

        add_layout.addWidget(QLabel("Content (one bullet point per line):"))
        self.slide_content_input = QTextEdit()
        self.slide_content_input.setPlaceholderText("Enter slide content...\nOne point per line")
        self.slide_content_input.setMaximumHeight(150)
        add_layout.addWidget(self.slide_content_input)

        buttons_row = QHBoxLayout()

        btn_title_slide = QPushButton("Add Title Slide")
        btn_title_slide.setObjectName("primaryBtn")
        btn_title_slide.clicked.connect(self.add_title_slide)
        buttons_row.addWidget(btn_title_slide)

        btn_content_slide = QPushButton("Add Content Slide")
        btn_content_slide.setObjectName("secondaryBtn")
        btn_content_slide.clicked.connect(self.add_content_slide)
        buttons_row.addWidget(btn_content_slide)

        btn_blank = QPushButton("Add Blank")
        btn_blank.setObjectName("secondaryBtn")
        btn_blank.clicked.connect(self.add_blank_slide)
        buttons_row.addWidget(btn_blank)

        add_layout.addLayout(buttons_row)
        left_layout.addWidget(add_frame)

        # Slide text viewer
        viewer_label = QLabel("Slide Content Preview")
        viewer_label.setObjectName("sectionTitle")
        left_layout.addWidget(viewer_label)

        self.slide_viewer = QTextEdit()
        self.slide_viewer.setReadOnly(True)
        self.slide_viewer.setPlaceholderText("Select a slide to preview its content")
        left_layout.addWidget(self.slide_viewer)

        splitter.addWidget(left_panel)

        # Right — Slide list
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)

        slides_title = QLabel("Slides")
        slides_title.setObjectName("sectionTitle")
        right_layout.addWidget(slides_title)

        self.slides_list = QListWidget()
        self.slides_list.setStyleSheet(f"""
            QListWidget {{
                background-color: {Colors.BG};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.MD}px;
                padding: {Spacing.SM}px;
            }}
            QListWidget::item {{
                padding: {Spacing.SM}px;
                border-radius: {Radius.SM}px;
                margin-bottom: {Spacing.XS}px;
            }}
            QListWidget::item:selected {{
                background-color: {Colors.PRIMARY_50};
                color: {Colors.PRIMARY};
            }}
        """)
        self.slides_list.currentRowChanged.connect(self.on_slide_selected)
        right_layout.addWidget(self.slides_list)

        btn_refresh = QPushButton("Refresh Slides")
        btn_refresh.setObjectName("secondaryBtn")
        btn_refresh.clicked.connect(self.refresh_slides)
        right_layout.addWidget(btn_refresh)

        splitter.addWidget(right_panel)
        splitter.setSizes([700, 300])

        layout.addWidget(splitter)

    def new_presentation(self):
        self.handler.new_presentation()
        self.slides_list.clear()
        self.slide_viewer.clear()
        self.status_label.setText("New presentation created")

    def open_presentation(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Presentation", "", "PowerPoint Files (*.pptx);;All Files (*)"
        )
        if file_path:
            try:
                self.handler.open_presentation(file_path)
                self.refresh_slides()
                self.status_label.setText(f"Opened: {file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

    def save_presentation(self):
        if self.handler.presentation is None:
            QMessageBox.warning(self, "Warning", "No presentation to save")
            return
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Presentation", "presentation.pptx", "PowerPoint Files (*.pptx)"
        )
        if file_path:
            try:
                saved = self.handler.save_presentation(file_path)
                self.status_label.setText(f"Saved: {saved}")
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

    def add_title_slide(self):
        title = self.slide_title_input.text() or "New Presentation"
        subtitle = self.slide_content_input.toPlainText()
        self.handler.add_title_slide(title, subtitle)
        self.refresh_slides()
        self.slide_title_input.clear()
        self.slide_content_input.clear()
        self.status_label.setText(f"Title slide added: {title}")

    def add_content_slide(self):
        title = self.slide_title_input.text() or "New Slide"
        content = self.slide_content_input.toPlainText().split("\n")
        content = [line for line in content if line.strip()]
        if not content:
            content = ["Content goes here"]
        self.handler.add_content_slide(title, content)
        self.refresh_slides()
        self.slide_title_input.clear()
        self.slide_content_input.clear()
        self.status_label.setText(f"Content slide added: {title}")

    def add_blank_slide(self):
        self.handler.add_blank_slide()
        self.refresh_slides()
        self.status_label.setText("Blank slide added")

    def refresh_slides(self):
        self.slides_list.clear()
        slides_info = self.handler.get_slides_info()
        for info in slides_info:
            title = ""
            for shape in info["shapes"]:
                if "text" in shape and shape["text"]:
                    title = shape["text"]
                    break
            text = f"Slide {info['index'] + 1}: {title[:40]}" if title else f"Slide {info['index'] + 1}: (Blank)"
            self.slides_list.addItem(text)

    def on_slide_selected(self, index):
        if index < 0 or self.handler.presentation is None:
            return
        try:
            text = self.handler.get_slide_text(index)
            self.slide_viewer.setPlainText(text or "(No text content)")
        except (IndexError, Exception):
            self.slide_viewer.setPlainText("(Unable to read slide)")
