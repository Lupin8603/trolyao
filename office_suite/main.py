"""
Office Suite — Main Application
Desktop app integrating Word, Excel, PowerPoint, and AI Chat.
Built with PyQt6 + UI/UX Pro Max design system.
"""

import sys
import os

# Add the office_suite directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QStackedWidget, QFrame, QSizePolicy,
    QStatusBar
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont, QIcon

from design_tokens import STYLESHEET, Colors, Typography, Spacing

from ui.home_page import HomePage
from ui.word_page import WordPage
from ui.excel_page import ExcelPage
from ui.powerpoint_page import PowerPointPage
from ui.chat_page import ChatPage
from ui.settings_page import SettingsPage


class SidebarButton(QPushButton):
    def __init__(self, icon_text, label, parent=None):
        super().__init__(parent)
        self.setText(f"  {icon_text}  {label}")
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(44)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Office Suite — Word \u00b7 Excel \u00b7 PowerPoint \u00b7 AI")
        self.setMinimumSize(1100, 700)
        self.resize(1280, 800)
        self.setup_ui()

    def setup_ui(self):
        # Central widget
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # === Sidebar ===
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_layout.setSpacing(0)

        # Sidebar Header
        title_label = QLabel("Office Suite")
        title_label.setObjectName("sidebarTitle")
        sidebar_layout.addWidget(title_label)

        subtitle_label = QLabel("Pro Max Edition")
        subtitle_label.setObjectName("sidebarSubtitle")
        sidebar_layout.addWidget(subtitle_label)

        # Sidebar separator
        separator = QFrame()
        separator.setFixedHeight(1)
        separator.setStyleSheet(f"background-color: rgba(255,255,255,0.1);")
        sidebar_layout.addWidget(separator)
        sidebar_layout.addSpacing(Spacing.MD)

        # Navigation buttons
        self.nav_buttons = []
        nav_items = [
            ("\u2302", "Home"),
            ("\u270d", "Word"),
            ("\u2630", "Excel"),
            ("\u25b6", "PowerPoint"),
            ("\u2709", "AI Chat"),
        ]

        for icon, label in nav_items:
            btn = SidebarButton(icon, label)
            btn.clicked.connect(lambda checked, l=label: self.navigate(l))
            sidebar_layout.addWidget(btn)
            self.nav_buttons.append(btn)

        sidebar_layout.addStretch()

        # Sidebar separator before settings
        sep2 = QFrame()
        sep2.setFixedHeight(1)
        sep2.setStyleSheet("background-color: rgba(255,255,255,0.1);")
        sidebar_layout.addWidget(sep2)

        # Settings button at bottom
        btn_settings = SidebarButton("\u2699", "Settings")
        btn_settings.clicked.connect(lambda: self.navigate("Settings"))
        sidebar_layout.addWidget(btn_settings)
        self.nav_buttons.append(btn_settings)

        sidebar_layout.addSpacing(Spacing.MD)

        main_layout.addWidget(sidebar)

        # === Content Area ===
        content_area = QFrame()
        content_area.setObjectName("contentArea")
        content_layout = QVBoxLayout(content_area)
        content_layout.setContentsMargins(0, 0, 0, 0)

        # Stacked Widget for pages
        self.stack = QStackedWidget()

        # Create pages
        self.home_page = HomePage()
        self.home_page.navigate_to.connect(self._on_home_navigate)
        self.word_page = WordPage()
        self.excel_page = ExcelPage()
        self.ppt_page = PowerPointPage()
        self.chat_page = ChatPage()
        self.settings_page = SettingsPage()

        self.stack.addWidget(self.home_page)      # 0
        self.stack.addWidget(self.word_page)       # 1
        self.stack.addWidget(self.excel_page)      # 2
        self.stack.addWidget(self.ppt_page)        # 3
        self.stack.addWidget(self.chat_page)       # 4
        self.stack.addWidget(self.settings_page)   # 5

        content_layout.addWidget(self.stack)
        main_layout.addWidget(content_area)

        # Status Bar
        self.statusBar().showMessage("Ready")

        # Set initial page
        self.navigate("Home")

    def navigate(self, page_name):
        page_map = {
            "Home": 0,
            "Word": 1,
            "Excel": 2,
            "PowerPoint": 3,
            "AI Chat": 4,
            "Settings": 5,
        }
        index = page_map.get(page_name, 0)
        self.stack.setCurrentIndex(index)

        # Update active button state
        for i, btn in enumerate(self.nav_buttons):
            btn.setChecked(i == index)
            btn.setProperty("active", i == index)
            btn.setStyle(btn.style())  # Force style refresh

        self.statusBar().showMessage(f"Page: {page_name}")

    def _on_home_navigate(self, action_id):
        action_map = {
            "word": "Word",
            "excel": "Excel",
            "powerpoint": "PowerPoint",
            "chat": "AI Chat",
        }
        page = action_map.get(action_id, "Home")
        self.navigate(page)


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    # Apply the UI/UX Pro Max stylesheet
    app.setStyleSheet(STYLESHEET)

    # Set default font
    font = QFont(Typography.FONT_BODY.split(",")[0].strip("'"), Typography.TEXT_BASE)
    app.setFont(font)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
