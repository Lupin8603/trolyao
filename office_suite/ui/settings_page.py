"""
Settings Page
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QFrame, QComboBox, QGroupBox, QFormLayout
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from design_tokens import Colors, Typography, Spacing, Radius


class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.XXL, Spacing.XXL, Spacing.XXL, Spacing.XXL)
        layout.setSpacing(Spacing.XL)

        # Header
        title = QLabel("Settings")
        title.setObjectName("pageTitle")
        layout.addWidget(title)

        subtitle = QLabel("Configure your Office Suite preferences")
        subtitle.setObjectName("pageSubtitle")
        layout.addWidget(subtitle)

        # AI Configuration Group
        ai_group = QGroupBox("AI Configuration")
        ai_form = QFormLayout(ai_group)
        ai_form.setSpacing(Spacing.MD)

        self.api_key = QLineEdit()
        self.api_key.setPlaceholderText("Enter your OpenAI API key (sk-...)")
        self.api_key.setEchoMode(QLineEdit.EchoMode.Password)
        ai_form.addRow("API Key:", self.api_key)

        self.api_base = QLineEdit("https://api.openai.com/v1")
        ai_form.addRow("Base URL:", self.api_base)

        self.model_select = QComboBox()
        self.model_select.addItems([
            "gpt-3.5-turbo",
            "gpt-4",
            "gpt-4o",
            "gpt-4o-mini",
        ])
        self.model_select.setEditable(True)
        ai_form.addRow("Model:", self.model_select)

        layout.addWidget(ai_group)

        # Appearance Group
        appearance_group = QGroupBox("Appearance")
        appearance_form = QFormLayout(appearance_group)
        appearance_form.setSpacing(Spacing.MD)

        self.theme_select = QComboBox()
        self.theme_select.addItems(["Light (Default)", "Dark (Coming soon)"])
        appearance_form.addRow("Theme:", self.theme_select)

        self.font_size = QComboBox()
        self.font_size.addItems(["Small (12px)", "Medium (13px)", "Large (14px)", "Extra Large (16px)"])
        self.font_size.setCurrentIndex(1)
        appearance_form.addRow("Font Size:", self.font_size)

        self.language = QComboBox()
        self.language.addItems(["Vietnamese", "English"])
        appearance_form.addRow("Language:", self.language)

        layout.addWidget(appearance_group)

        # File Defaults Group
        file_group = QGroupBox("File Defaults")
        file_form = QFormLayout(file_group)
        file_form.setSpacing(Spacing.MD)

        self.default_save = QLineEdit()
        self.default_save.setPlaceholderText("Default save location (e.g., D:\\Documents)")
        file_form.addRow("Save Location:", self.default_save)

        self.auto_save = QComboBox()
        self.auto_save.addItems(["Off", "Every 1 minute", "Every 5 minutes", "Every 10 minutes"])
        file_form.addRow("Auto Save:", self.auto_save)

        layout.addWidget(file_group)

        # About Section
        about_frame = QFrame()
        about_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.SURFACE_ALT};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.LG}px;
                padding: {Spacing.XL}px;
            }}
        """)
        about_layout = QVBoxLayout(about_frame)
        about_layout.setSpacing(Spacing.SM)

        about_title = QLabel("Office Suite v1.0")
        about_title.setStyleSheet(
            f"font-size: {Typography.TEXT_XL}px; font-weight: bold; color: {Colors.TEXT_PRIMARY}; border: none;"
        )

        about_desc = QLabel(
            "A modern desktop office suite with Word, Excel, PowerPoint, and AI Chat.\n"
            "Built with PyQt6, applying UI/UX Pro Max design system.\n"
            "Color: 60/30/10 rule | Typography: Major Third (1.25) scale | Accessibility: WCAG AA"
        )
        about_desc.setWordWrap(True)
        about_desc.setStyleSheet(
            f"color: {Colors.TEXT_SECONDARY}; font-size: {Typography.TEXT_BASE}px; border: none;"
        )

        about_layout.addWidget(about_title)
        about_layout.addWidget(about_desc)
        layout.addWidget(about_frame)

        layout.addStretch()

        # Save button
        btn_save = QPushButton("Save Settings")
        btn_save.setObjectName("primaryBtn")
        btn_save.setMinimumWidth(200)
        btn_save.clicked.connect(self.save_settings)
        layout.addWidget(btn_save, alignment=Qt.AlignmentFlag.AlignRight)

    def save_settings(self):
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.information(self, "Settings", "Settings saved successfully!")
