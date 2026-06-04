"""
Home / Dashboard Page
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QGridLayout, QFrame, QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from design_tokens import Colors, Typography, Spacing, Radius


class StatCard(QFrame):
    def __init__(self, number, label, color=Colors.PRIMARY):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.SURFACE};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.LG}px;
                padding: {Spacing.XL}px;
            }}
            QFrame:hover {{
                border-color: {color};
                box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            }}
        """)
        layout = QVBoxLayout(self)
        layout.setSpacing(Spacing.SM)

        num_label = QLabel(number)
        num_label.setFont(QFont(Typography.FONT_HEADING.split(",")[0], Typography.TEXT_3XL))
        num_label.setStyleSheet(f"color: {color}; font-weight: bold; border: none;")

        desc_label = QLabel(label.upper())
        desc_label.setFont(QFont(Typography.FONT_BODY.split(",")[0], Typography.TEXT_SM))
        desc_label.setStyleSheet(
            f"color: {Colors.TEXT_MUTED}; letter-spacing: 0.05em; font-weight: 600; border: none;"
        )

        layout.addWidget(num_label)
        layout.addWidget(desc_label)


class QuickActionCard(QFrame):
    clicked = pyqtSignal(str)

    def __init__(self, icon_text, title, description, action_id):
        super().__init__()
        self.action_id = action_id
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.SURFACE};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.LG}px;
                padding: {Spacing.XL}px;
            }}
            QFrame:hover {{
                border-color: {Colors.PRIMARY};
                background-color: {Colors.PRIMARY_50};
            }}
        """)

        layout = QVBoxLayout(self)
        layout.setSpacing(Spacing.MD)

        icon = QLabel(icon_text)
        icon.setFont(QFont(Typography.FONT_BODY.split(",")[0], Typography.TEXT_4XL))
        icon.setStyleSheet("border: none;")

        title_label = QLabel(title)
        title_label.setFont(QFont(Typography.FONT_HEADING.split(",")[0], Typography.TEXT_XL))
        title_label.setStyleSheet(f"color: {Colors.TEXT_PRIMARY}; font-weight: 600; border: none;")

        desc_label = QLabel(description)
        desc_label.setFont(QFont(Typography.FONT_BODY.split(",")[0], Typography.TEXT_SM))
        desc_label.setStyleSheet(f"color: {Colors.TEXT_SECONDARY}; border: none;")
        desc_label.setWordWrap(True)

        layout.addWidget(icon)
        layout.addWidget(title_label)
        layout.addWidget(desc_label)
        layout.addStretch()

    def mousePressEvent(self, event):
        self.clicked.emit(self.action_id)
        super().mousePressEvent(event)


class HomePage(QWidget):
    navigate_to = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.XXL, Spacing.XXL, Spacing.XXL, Spacing.XXL)
        layout.setSpacing(Spacing.XXL)

        # Header
        header = QVBoxLayout()
        header.setSpacing(Spacing.XS)

        title = QLabel("Office Suite")
        title.setObjectName("pageTitle")

        subtitle = QLabel("Word \u00b7 Excel \u00b7 PowerPoint \u00b7 AI Chat \u2014 all in one place")
        subtitle.setObjectName("pageSubtitle")

        header.addWidget(title)
        header.addWidget(subtitle)
        layout.addLayout(header)

        # Stats Row
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(Spacing.LG)

        stats = [
            ("4", "Tools", Colors.PRIMARY),
            ("3", "File Types", Colors.SECONDARY),
            ("AI", "Chatbot", Colors.INFO),
        ]

        for number, label, color in stats:
            card = StatCard(number, label, color)
            stats_layout.addWidget(card)

        layout.addLayout(stats_layout)

        # Quick Actions Title
        section_title = QLabel("Quick Actions")
        section_title.setObjectName("sectionTitle")
        layout.addWidget(section_title)

        # Quick Actions Grid
        actions_grid = QGridLayout()
        actions_grid.setSpacing(Spacing.LG)

        actions = [
            ("\ud83d\udcdd", "New Word Document", "Create a new .docx document with headings, paragraphs, and tables", "word"),
            ("\ud83d\udcca", "New Excel Workbook", "Create spreadsheets, enter data, and generate charts", "excel"),
            ("\ud83d\udcfd\ufe0f", "New Presentation", "Build slides with titles, content, and images", "powerpoint"),
            ("\ud83e\udd16", "AI Chat", "Ask questions, get help with documents and data analysis", "chat"),
        ]

        for i, (icon, title, desc, action_id) in enumerate(actions):
            card = QuickActionCard(icon, title, desc, action_id)
            card.clicked.connect(self.on_action_clicked)
            row, col = divmod(i, 2)
            actions_grid.addWidget(card, row, col)

        layout.addLayout(actions_grid)
        layout.addStretch()

    def on_action_clicked(self, action_id):
        self.navigate_to.emit(action_id)
