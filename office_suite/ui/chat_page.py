"""
AI Chat Page
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTextEdit, QLineEdit, QFrame, QScrollArea, QSizePolicy,
    QMessageBox
)
from PyQt6.QtCore import Qt, pyqtSignal, QTimer
from PyQt6.QtGui import QFont
from design_tokens import Colors, Typography, Spacing, Radius
from modules.ai_chat import AIChat


class ChatBubble(QFrame):
    def __init__(self, text, is_user=True, timestamp=""):
        super().__init__()
        if is_user:
            self.setObjectName("chatBubbleUser")
        else:
            self.setObjectName("chatBubbleAI")

        layout = QVBoxLayout(self)
        layout.setSpacing(Spacing.XS)
        layout.setContentsMargins(Spacing.LG, Spacing.MD, Spacing.LG, Spacing.MD)

        # Sender label
        sender = QLabel("You" if is_user else "AI Assistant")
        sender.setStyleSheet(f"""
            font-size: {Typography.TEXT_SM}px;
            font-weight: 600;
            color: {"rgba(255,255,255,0.7)" if is_user else Colors.TEXT_MUTED};
            border: none;
        """)
        layout.addWidget(sender)

        # Message text
        msg = QLabel(text)
        msg.setWordWrap(True)
        msg.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        msg.setStyleSheet(f"""
            font-size: {Typography.TEXT_BASE}px;
            color: {"#FFFFFF" if is_user else Colors.TEXT_PRIMARY};
            border: none;
            line-height: 1.5;
        """)
        layout.addWidget(msg)

        # Timestamp
        if timestamp:
            time_label = QLabel(timestamp)
            time_label.setStyleSheet(f"""
                font-size: {Typography.TEXT_XS}px;
                color: {"rgba(255,255,255,0.5)" if is_user else Colors.TEXT_MUTED};
                border: none;
            """)
            time_label.setAlignment(Qt.AlignmentFlag.AlignRight)
            layout.addWidget(time_label)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)


class ChatPage(QWidget):
    def __init__(self):
        super().__init__()
        self.chat = AIChat()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.XXL, Spacing.XXL, Spacing.XXL, Spacing.XXL)
        layout.setSpacing(Spacing.LG)

        # Header
        header = QHBoxLayout()
        title = QLabel("AI Chat")
        title.setObjectName("pageTitle")
        header.addWidget(title)
        header.addStretch()

        btn_settings = QPushButton("API Settings")
        btn_settings.setObjectName("secondaryBtn")
        btn_settings.clicked.connect(self.show_settings)
        header.addWidget(btn_settings)

        btn_clear = QPushButton("Clear Chat")
        btn_clear.setObjectName("secondaryBtn")
        btn_clear.clicked.connect(self.clear_chat)
        header.addWidget(btn_clear)

        layout.addLayout(header)

        # Status
        self.status_label = QLabel("Mode: Offline (no API key configured)")
        self.status_label.setObjectName("sectionSubtitle")
        layout.addWidget(self.status_label)

        # Chat Messages Area
        self.chat_scroll = QScrollArea()
        self.chat_scroll.setWidgetResizable(True)
        self.chat_scroll.setStyleSheet(f"""
            QScrollArea {{
                background-color: {Colors.SURFACE};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.LG}px;
            }}
        """)

        self.chat_container = QWidget()
        self.chat_layout = QVBoxLayout(self.chat_container)
        self.chat_layout.setSpacing(Spacing.MD)
        self.chat_layout.setContentsMargins(Spacing.LG, Spacing.LG, Spacing.LG, Spacing.LG)
        self.chat_layout.addStretch()

        self.chat_scroll.setWidget(self.chat_container)
        layout.addWidget(self.chat_scroll)

        # Welcome message
        self._add_bubble(
            "Xin chao! Toi la AI assistant trong Office Suite.\n\n"
            "Toi co the giup ban voi:\n"
            "- Soan van ban Word\n"
            "- Xu ly du lieu Excel\n"
            "- Tao bai thuyet trinh PowerPoint\n\n"
            "Hay nhap API key trong Settings de ket noi AI, "
            "hoac hoi toi bat cu dieu gi!",
            is_user=False
        )

        # Input Area
        input_frame = QFrame()
        input_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.SURFACE};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.LG}px;
                padding: {Spacing.MD}px;
            }}
        """)
        input_layout = QHBoxLayout(input_frame)
        input_layout.setSpacing(Spacing.MD)

        self.message_input = QLineEdit()
        self.message_input.setPlaceholderText("Type a message...")
        self.message_input.setFont(QFont(Typography.FONT_BODY.split(",")[0], Typography.TEXT_BASE))
        self.message_input.setMinimumHeight(44)
        self.message_input.setStyleSheet(f"""
            QLineEdit {{
                border: 1.5px solid {Colors.BORDER};
                border-radius: {Radius.MD}px;
                padding: {Spacing.MD}px;
                font-size: {Typography.TEXT_BASE}px;
            }}
            QLineEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        self.message_input.returnPressed.connect(self.send_message)
        input_layout.addWidget(self.message_input)

        btn_send = QPushButton("Send")
        btn_send.setObjectName("primaryBtn")
        btn_send.setMinimumWidth(100)
        btn_send.clicked.connect(self.send_message)
        input_layout.addWidget(btn_send)

        layout.addWidget(input_frame)

    def _add_bubble(self, text, is_user=True, timestamp=""):
        bubble = ChatBubble(text, is_user, timestamp)

        # Insert before the stretch at the end
        count = self.chat_layout.count()
        self.chat_layout.insertWidget(count - 1, bubble)

        # Align user messages right, AI messages left
        if is_user:
            wrapper = QHBoxLayout()
            wrapper.addStretch()
            wrapper.addWidget(bubble)
            self.chat_layout.insertLayout(count - 1, wrapper)
            # Remove the widget we just added separately
            self.chat_layout.removeWidget(bubble)
        else:
            wrapper = QHBoxLayout()
            wrapper.addWidget(bubble)
            wrapper.addStretch()
            self.chat_layout.insertLayout(count - 1, wrapper)
            self.chat_layout.removeWidget(bubble)

        # Scroll to bottom
        QTimer.singleShot(100, self._scroll_to_bottom)

    def _scroll_to_bottom(self):
        scrollbar = self.chat_scroll.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def send_message(self):
        text = self.message_input.text().strip()
        if not text:
            return

        self.message_input.clear()
        self._add_bubble(text, is_user=True)

        # Send to AI
        def on_response(msg):
            QTimer.singleShot(0, lambda: self._add_bubble(msg.content, is_user=False, timestamp=msg.timestamp))

        self.chat.send_message(text, callback=on_response)

    def clear_chat(self):
        # Remove all chat bubbles
        while self.chat_layout.count() > 1:
            item = self.chat_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                self._clear_layout(item.layout())

        self.chat.clear_history()
        self.status_label.setText("Chat cleared")

    def _clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                self._clear_layout(item.layout())

    def show_settings(self):
        from PyQt6.QtWidgets import QDialog, QFormLayout, QDialogButtonBox

        dialog = QDialog(self)
        dialog.setWindowTitle("AI API Settings")
        dialog.setMinimumWidth(450)
        dialog.setStyleSheet(f"""
            QDialog {{
                background-color: {Colors.BG};
            }}
        """)

        form = QFormLayout(dialog)
        form.setSpacing(Spacing.MD)
        form.setContentsMargins(Spacing.XL, Spacing.XL, Spacing.XL, Spacing.XL)

        api_key_input = QLineEdit(self.chat.api_key)
        api_key_input.setPlaceholderText("sk-...")
        api_key_input.setEchoMode(QLineEdit.EchoMode.Password)
        form.addRow("API Key:", api_key_input)

        api_base_input = QLineEdit(self.chat.api_base)
        api_base_input.setPlaceholderText("https://api.openai.com/v1")
        form.addRow("API Base URL:", api_base_input)

        model_input = QLineEdit(self.chat.model)
        model_input.setPlaceholderText("gpt-3.5-turbo")
        form.addRow("Model:", model_input)

        info_label = QLabel(
            "Supports: OpenAI, Groq, Together, Ollama (local), "
            "or any OpenAI-compatible API."
        )
        info_label.setWordWrap(True)
        info_label.setStyleSheet(f"color: {Colors.TEXT_MUTED}; font-size: {Typography.TEXT_SM}px;")
        form.addRow(info_label)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        form.addRow(buttons)

        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.chat.configure(
                api_key=api_key_input.text().strip(),
                api_base=api_base_input.text().strip() or None,
                model=model_input.text().strip() or None,
            )
            if self.chat.is_configured:
                self.status_label.setText(f"Connected: {self.chat.model} @ {self.chat.api_base}")
            else:
                self.status_label.setText("Mode: Offline (no API key)")
