# Office Suite — Pro Max Edition

A modern desktop office suite integrating **Word**, **Excel**, **PowerPoint**, and **AI Chat** into a single application. Built with PyQt6, applying the **UI/UX Pro Max** design system.

## Features

| Module | Description | File Types |
|--------|-------------|------------|
| **Word** | Create, open, edit, and save documents | `.docx` |
| **Excel** | Spreadsheet editor with charts and styling | `.xlsx` |
| **PowerPoint** | Presentation builder with slides | `.pptx` |
| **AI Chat** | Chat with AI (OpenAI/compatible APIs) | — |

## Design System

- **Color**: Deep Teal primary (#0E7C6B) + Warm Gold accent (#D4A843)
- **Typography**: Major Third scale (1.25), Segoe UI / Inter
- **Contrast**: WCAG AA compliant (4.5:1 minimum)
- **Layout**: Sidebar navigation + content area
- **Color Ratio**: 60/30/10 rule

## Quick Start (Windows)

1. Install [Python 3.10+](https://www.python.org/downloads/)
2. Double-click `run.bat`

Or manually:
```cmd
cd D:\test\office_suite
pip install -r requirements.txt
python main.py
```

## Quick Start (macOS / Linux)

```bash
cd office_suite
pip3 install -r requirements.txt
python3 main.py
```

## AI Chat Setup

1. Open the app → click **AI Chat** in sidebar
2. Click **API Settings**
3. Enter your API key and base URL:
   - **OpenAI**: `sk-...` + `https://api.openai.com/v1`
   - **Groq**: `gsk_...` + `https://api.groq.com/openai/v1`
   - **Ollama (local)**: any key + `http://localhost:11434/v1`
4. Click OK and start chatting!

## Project Structure

```
office_suite/
├── main.py                 # Application entry point
├── design_tokens.py        # UI/UX Pro Max design system
├── requirements.txt        # Python dependencies
├── run.bat                 # Windows launcher
├── run.sh                  # Linux/macOS launcher
├── modules/
│   ├── word_handler.py     # Word (.docx) operations
│   ├── excel_handler.py    # Excel (.xlsx) operations
│   ├── powerpoint_handler.py # PowerPoint (.pptx) operations
│   └── ai_chat.py          # AI chat with OpenAI-compatible APIs
└── ui/
    ├── home_page.py        # Dashboard / Home
    ├── word_page.py        # Word editor UI
    ├── excel_page.py       # Excel editor UI
    ├── powerpoint_page.py  # PowerPoint editor UI
    ├── chat_page.py        # AI Chat UI
    └── settings_page.py    # Settings UI
```

## Requirements

- Python 3.10+
- PyQt6
- python-docx (Word)
- openpyxl (Excel)
- python-pptx (PowerPoint)
- openai / requests (AI Chat)
