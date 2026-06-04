"""
AI Chat Module
Handles conversation with AI APIs (OpenAI-compatible).
Supports multiple providers: OpenAI, local Ollama, or any OpenAI-compatible API.
"""

import json
import threading
from datetime import datetime


class Message:
    def __init__(self, role, content, timestamp=None):
        self.role = role
        self.content = content
        self.timestamp = timestamp or datetime.now().strftime("%H:%M")

    def to_dict(self):
        return {"role": self.role, "content": self.content}


class AIChat:
    def __init__(self):
        self.messages = []
        self.api_key = ""
        self.api_base = "https://api.openai.com/v1"
        self.model = "gpt-3.5-turbo"
        self.system_prompt = (
            "You are a helpful AI assistant integrated into an Office Suite application. "
            "You can help users with document editing, data analysis, presentation creation, "
            "and general questions. Be concise and helpful. "
            "Respond in the same language the user writes in."
        )
        self.temperature = 0.7
        self.max_tokens = 2048
        self._is_configured = False

    def configure(self, api_key, api_base=None, model=None):
        self.api_key = api_key
        if api_base:
            self.api_base = api_base
        if model:
            self.model = model
        self._is_configured = bool(api_key)

    @property
    def is_configured(self):
        return self._is_configured

    def set_system_prompt(self, prompt):
        self.system_prompt = prompt

    def add_message(self, role, content):
        msg = Message(role, content)
        self.messages.append(msg)
        return msg

    def clear_history(self):
        self.messages.clear()

    def get_history(self):
        return self.messages

    def build_request_messages(self):
        msgs = [{"role": "system", "content": self.system_prompt}]
        for msg in self.messages:
            msgs.append(msg.to_dict())
        return msgs

    def send_message(self, user_message, callback=None):
        self.add_message("user", user_message)

        if not self._is_configured:
            response = self._offline_response(user_message)
            msg = self.add_message("assistant", response)
            if callback:
                callback(msg)
            return msg

        def _request():
            try:
                import requests
                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                }
                payload = {
                    "model": self.model,
                    "messages": self.build_request_messages(),
                    "temperature": self.temperature,
                    "max_tokens": self.max_tokens,
                }
                resp = requests.post(
                    f"{self.api_base}/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=60,
                )
                resp.raise_for_status()
                data = resp.json()
                content = data["choices"][0]["message"]["content"]
                msg = self.add_message("assistant", content)
                if callback:
                    callback(msg)
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                msg = self.add_message("assistant", error_msg)
                if callback:
                    callback(msg)

        thread = threading.Thread(target=_request, daemon=True)
        thread.start()
        return None

    def _offline_response(self, user_message):
        lower = user_message.lower()

        if any(w in lower for w in ["hello", "hi", "xin chao", "chao", "hey"]):
            return (
                "Xin chao! Toi la AI assistant trong Office Suite. "
                "Toi co the giup ban voi:\n"
                "- Soan thao van ban (Word)\n"
                "- Xu ly du lieu (Excel)\n"
                "- Tao bai thuyet trinh (PowerPoint)\n\n"
                "Ban can giup gi?"
            )

        if any(w in lower for w in ["word", "van ban", "docx", "document"]):
            return (
                "De lam viec voi Word, ban co the:\n"
                "1. Nhan tab 'Word' o sidebar\n"
                "2. Tao file moi hoac mo file .docx\n"
                "3. Them heading, paragraph, table, hinh anh\n"
                "4. Luu file khi hoan tat\n\n"
                "Ban muon toi huong dan cu the hon khong?"
            )

        if any(w in lower for w in ["excel", "bang tinh", "xlsx", "spreadsheet"]):
            return (
                "De lam viec voi Excel, ban co the:\n"
                "1. Nhan tab 'Excel' o sidebar\n"
                "2. Tao workbook moi hoac mo file .xlsx\n"
                "3. Nhap du lieu, tao bieu do\n"
                "4. Xuat file khi hoan tat\n\n"
                "Ban can toi giup gi voi du lieu?"
            )

        if any(w in lower for w in ["powerpoint", "pptx", "thuyet trinh", "slide", "trinh chieu"]):
            return (
                "De tao bai thuyet trinh:\n"
                "1. Nhan tab 'PowerPoint' o sidebar\n"
                "2. Tao presentation moi\n"
                "3. Them slide voi tieu de va noi dung\n"
                "4. Chen hinh anh neu can\n"
                "5. Luu file .pptx\n\n"
                "Ban muon tao bai thuyet trinh ve chu de gi?"
            )

        return (
            "Toi hien dang o che do offline (chua ket noi API). "
            "De ket noi AI, vao Settings > nhap API key.\n\n"
            "Trong luc do, toi van co the tra loi cac cau hoi co ban ve Word, Excel, PowerPoint. "
            "Ban hay hoi toi bat cu dieu gi!"
        )
