"""
UI/UX Pro Max Design Tokens
Color system, typography, spacing based on brand guidelines.
"""


class Colors:
    # Primary — Deep Teal (Professional/Tech)
    PRIMARY = "#0E7C6B"
    PRIMARY_LIGHT = "#12A88E"
    PRIMARY_DARK = "#095E52"
    PRIMARY_50 = "#ECFDF5"
    PRIMARY_100 = "#D1FAE5"

    # Secondary — Warm Gold Accent
    SECONDARY = "#D4A843"
    SECONDARY_LIGHT = "#E5C06A"
    SECONDARY_DARK = "#B08C2E"

    # Neutral Palette
    BG = "#FAFAF8"
    SURFACE = "#FFFFFF"
    SURFACE_ALT = "#F5F3EF"
    TEXT_PRIMARY = "#1A1A1A"
    TEXT_SECONDARY = "#5A5A5A"
    TEXT_MUTED = "#8A8A8A"
    BORDER = "#E8E5DF"
    BORDER_LIGHT = "#F0EDE8"

    # Semantic Colors
    SUCCESS = "#22C55E"
    WARNING = "#F59E0B"
    ERROR = "#EF4444"
    INFO = "#3B82F6"

    # Sidebar / Dark surfaces
    SIDEBAR_BG = "#0a3d2f"
    SIDEBAR_HOVER = "#0E7C6B"
    SIDEBAR_TEXT = "#D1FAE5"

    # Glassmorphism
    GLASS_BG = "rgba(255, 255, 255, 0.85)"
    GLASS_BORDER = "rgba(255, 255, 255, 0.3)"


class Typography:
    FONT_HEADING = "Segoe UI, Inter, system-ui, sans-serif"
    FONT_BODY = "Segoe UI, Inter, system-ui, sans-serif"
    FONT_MONO = "Cascadia Code, JetBrains Mono, Consolas, monospace"

    # Major Third scale (1.25)
    TEXT_XS = 10
    TEXT_SM = 11
    TEXT_BASE = 13
    TEXT_LG = 14
    TEXT_XL = 16
    TEXT_2XL = 18
    TEXT_3XL = 22
    TEXT_4XL = 26
    TEXT_5XL = 32

    WEIGHT_NORMAL = 400
    WEIGHT_MEDIUM = 500
    WEIGHT_SEMIBOLD = 600
    WEIGHT_BOLD = 700


class Spacing:
    XS = 4
    SM = 8
    MD = 12
    LG = 16
    XL = 24
    XXL = 32
    XXXL = 48


class Radius:
    SM = 4
    MD = 8
    LG = 12
    XL = 16
    FULL = 9999


STYLESHEET = f"""
/* ============================================
   UI/UX Pro Max — Desktop App Stylesheet
   Color: 60/30/10 rule
   Typography: Major Third (1.25) scale
   Accessibility: 4.5:1 contrast ratio
   ============================================ */

/* === Global === */
QMainWindow, QWidget {{
    background-color: {Colors.BG};
    color: {Colors.TEXT_PRIMARY};
    font-family: {Typography.FONT_BODY};
    font-size: {Typography.TEXT_BASE}px;
}}

/* === Sidebar === */
#sidebar {{
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #0a3d2f, stop:1 {Colors.PRIMARY_DARK});
    min-width: 220px;
    max-width: 220px;
    border-right: none;
}}

#sidebar QPushButton {{
    background: transparent;
    color: {Colors.SIDEBAR_TEXT};
    border: none;
    text-align: left;
    padding: {Spacing.MD}px {Spacing.LG}px;
    font-size: {Typography.TEXT_BASE}px;
    font-weight: 500;
    border-radius: {Radius.MD}px;
    margin: 2px {Spacing.SM}px;
}}

#sidebar QPushButton:hover {{
    background-color: rgba(255, 255, 255, 0.1);
}}

#sidebar QPushButton:checked,
#sidebar QPushButton[active="true"] {{
    background-color: rgba(255, 255, 255, 0.15);
    color: #FFFFFF;
    font-weight: 600;
}}

#sidebarTitle {{
    color: #FFFFFF;
    font-size: {Typography.TEXT_2XL}px;
    font-weight: {Typography.WEIGHT_BOLD};
    padding: {Spacing.XL}px {Spacing.LG}px;
    letter-spacing: -0.02em;
}}

#sidebarSubtitle {{
    color: rgba(209, 250, 229, 0.6);
    font-size: {Typography.TEXT_SM}px;
    padding: 0 {Spacing.LG}px {Spacing.LG}px;
}}

/* === Content Area === */
#contentArea {{
    background-color: {Colors.BG};
    padding: {Spacing.XL}px;
}}

/* === Cards === */
.card, #card {{
    background-color: {Colors.SURFACE};
    border: 1px solid {Colors.BORDER};
    border-radius: {Radius.LG}px;
    padding: {Spacing.XL}px;
}}

/* === Page Title === */
#pageTitle {{
    font-size: {Typography.TEXT_4XL}px;
    font-weight: {Typography.WEIGHT_BOLD};
    color: {Colors.TEXT_PRIMARY};
    letter-spacing: -0.02em;
    margin-bottom: {Spacing.SM}px;
}}

#pageSubtitle {{
    font-size: {Typography.TEXT_LG}px;
    color: {Colors.TEXT_SECONDARY};
    margin-bottom: {Spacing.XL}px;
}}

/* === Buttons === */
QPushButton#primaryBtn {{
    background-color: {Colors.PRIMARY};
    color: #FFFFFF;
    border: none;
    padding: {Spacing.MD}px {Spacing.XL}px;
    border-radius: {Radius.MD}px;
    font-size: {Typography.TEXT_BASE}px;
    font-weight: {Typography.WEIGHT_SEMIBOLD};
    min-height: 40px;
}}

QPushButton#primaryBtn:hover {{
    background-color: {Colors.PRIMARY_LIGHT};
}}

QPushButton#primaryBtn:pressed {{
    background-color: {Colors.PRIMARY_DARK};
}}

QPushButton#secondaryBtn {{
    background-color: transparent;
    color: {Colors.PRIMARY};
    border: 1.5px solid {Colors.PRIMARY};
    padding: {Spacing.MD}px {Spacing.XL}px;
    border-radius: {Radius.MD}px;
    font-size: {Typography.TEXT_BASE}px;
    font-weight: {Typography.WEIGHT_SEMIBOLD};
    min-height: 40px;
}}

QPushButton#secondaryBtn:hover {{
    background-color: {Colors.PRIMARY_50};
}}

QPushButton#accentBtn {{
    background-color: {Colors.SECONDARY};
    color: #FFFFFF;
    border: none;
    padding: {Spacing.MD}px {Spacing.XL}px;
    border-radius: {Radius.MD}px;
    font-size: {Typography.TEXT_BASE}px;
    font-weight: {Typography.WEIGHT_SEMIBOLD};
    min-height: 40px;
}}

QPushButton#accentBtn:hover {{
    background-color: {Colors.SECONDARY_LIGHT};
}}

/* === Text Input === */
QLineEdit, QTextEdit, QPlainTextEdit {{
    background-color: {Colors.SURFACE};
    border: 1.5px solid {Colors.BORDER};
    border-radius: {Radius.MD}px;
    padding: {Spacing.MD}px;
    font-size: {Typography.TEXT_BASE}px;
    color: {Colors.TEXT_PRIMARY};
    selection-background-color: {Colors.PRIMARY_50};
}}

QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus {{
    border-color: {Colors.PRIMARY};
    outline: none;
}}

/* === ComboBox === */
QComboBox {{
    background-color: {Colors.SURFACE};
    border: 1.5px solid {Colors.BORDER};
    border-radius: {Radius.MD}px;
    padding: {Spacing.SM}px {Spacing.MD}px;
    font-size: {Typography.TEXT_BASE}px;
    min-height: 36px;
}}

QComboBox:hover {{
    border-color: {Colors.PRIMARY};
}}

QComboBox::drop-down {{
    border: none;
    width: 30px;
}}

QComboBox QAbstractItemView {{
    background-color: {Colors.SURFACE};
    border: 1px solid {Colors.BORDER};
    border-radius: {Radius.MD}px;
    selection-background-color: {Colors.PRIMARY_50};
    selection-color: {Colors.PRIMARY};
}}

/* === Tab Widget === */
QTabWidget::pane {{
    border: 1px solid {Colors.BORDER};
    border-radius: {Radius.MD}px;
    background-color: {Colors.SURFACE};
    top: -1px;
}}

QTabBar::tab {{
    background-color: transparent;
    color: {Colors.TEXT_SECONDARY};
    padding: {Spacing.MD}px {Spacing.XL}px;
    border-bottom: 2px solid transparent;
    font-size: {Typography.TEXT_BASE}px;
    font-weight: 500;
}}

QTabBar::tab:selected {{
    color: {Colors.PRIMARY};
    border-bottom-color: {Colors.PRIMARY};
    font-weight: 600;
}}

QTabBar::tab:hover {{
    color: {Colors.PRIMARY_LIGHT};
}}

/* === Table === */
QTableWidget {{
    background-color: {Colors.SURFACE};
    border: 1px solid {Colors.BORDER};
    border-radius: {Radius.MD}px;
    gridline-color: {Colors.BORDER_LIGHT};
    font-size: {Typography.TEXT_BASE}px;
}}

QTableWidget::item {{
    padding: {Spacing.SM}px {Spacing.MD}px;
    border-bottom: 1px solid {Colors.BORDER_LIGHT};
}}

QTableWidget::item:selected {{
    background-color: {Colors.PRIMARY_50};
    color: {Colors.PRIMARY};
}}

QHeaderView::section {{
    background-color: {Colors.SURFACE_ALT};
    color: {Colors.TEXT_SECONDARY};
    padding: {Spacing.MD}px;
    border: none;
    border-bottom: 2px solid {Colors.BORDER};
    font-weight: 600;
    font-size: {Typography.TEXT_SM}px;
    text-transform: uppercase;
}}

/* === ScrollBar === */
QScrollBar:vertical {{
    background: transparent;
    width: 8px;
    margin: 0;
}}

QScrollBar::handle:vertical {{
    background: {Colors.BORDER};
    border-radius: 4px;
    min-height: 30px;
}}

QScrollBar::handle:vertical:hover {{
    background: {Colors.TEXT_MUTED};
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0;
}}

QScrollBar:horizontal {{
    background: transparent;
    height: 8px;
}}

QScrollBar::handle:horizontal {{
    background: {Colors.BORDER};
    border-radius: 4px;
    min-width: 30px;
}}

/* === Status Bar === */
QStatusBar {{
    background-color: {Colors.SURFACE};
    border-top: 1px solid {Colors.BORDER};
    color: {Colors.TEXT_MUTED};
    font-size: {Typography.TEXT_SM}px;
    padding: {Spacing.XS}px {Spacing.MD}px;
}}

/* === Menu Bar === */
QMenuBar {{
    background-color: {Colors.SURFACE};
    border-bottom: 1px solid {Colors.BORDER};
    font-size: {Typography.TEXT_BASE}px;
}}

QMenuBar::item {{
    padding: {Spacing.SM}px {Spacing.MD}px;
    border-radius: {Radius.SM}px;
}}

QMenuBar::item:selected {{
    background-color: {Colors.PRIMARY_50};
    color: {Colors.PRIMARY};
}}

QMenu {{
    background-color: {Colors.SURFACE};
    border: 1px solid {Colors.BORDER};
    border-radius: {Radius.MD}px;
    padding: {Spacing.XS}px;
}}

QMenu::item {{
    padding: {Spacing.SM}px {Spacing.XL}px;
    border-radius: {Radius.SM}px;
}}

QMenu::item:selected {{
    background-color: {Colors.PRIMARY_50};
    color: {Colors.PRIMARY};
}}

/* === Labels === */
QLabel#sectionTitle {{
    font-size: {Typography.TEXT_2XL}px;
    font-weight: {Typography.WEIGHT_BOLD};
    color: {Colors.TEXT_PRIMARY};
    letter-spacing: -0.01em;
}}

QLabel#sectionSubtitle {{
    font-size: {Typography.TEXT_BASE}px;
    color: {Colors.TEXT_SECONDARY};
}}

QLabel#statNumber {{
    font-size: {Typography.TEXT_3XL}px;
    font-weight: {Typography.WEIGHT_BOLD};
    color: {Colors.PRIMARY};
}}

QLabel#statLabel {{
    font-size: {Typography.TEXT_SM}px;
    color: {Colors.TEXT_MUTED};
    text-transform: uppercase;
    letter-spacing: 0.05em;
}}

/* === Progress Bar === */
QProgressBar {{
    background-color: {Colors.BORDER_LIGHT};
    border: none;
    border-radius: {Radius.SM}px;
    height: 6px;
    text-align: center;
}}

QProgressBar::chunk {{
    background-color: {Colors.PRIMARY};
    border-radius: {Radius.SM}px;
}}

/* === ToolTip === */
QToolTip {{
    background-color: {Colors.TEXT_PRIMARY};
    color: #FFFFFF;
    border: none;
    border-radius: {Radius.SM}px;
    padding: {Spacing.SM}px {Spacing.MD}px;
    font-size: {Typography.TEXT_SM}px;
}}

/* === Splitter === */
QSplitter::handle {{
    background-color: {Colors.BORDER};
    width: 1px;
}}

/* === GroupBox === */
QGroupBox {{
    font-size: {Typography.TEXT_BASE}px;
    font-weight: {Typography.WEIGHT_SEMIBOLD};
    color: {Colors.TEXT_PRIMARY};
    border: 1px solid {Colors.BORDER};
    border-radius: {Radius.LG}px;
    margin-top: 16px;
    padding-top: 24px;
}}

QGroupBox::title {{
    subcontrol-origin: margin;
    left: {Spacing.LG}px;
    padding: 0 {Spacing.SM}px;
}}

/* === Chat Bubble === */
#chatBubbleUser {{
    background-color: {Colors.PRIMARY};
    color: #FFFFFF;
    border-radius: {Radius.LG}px;
    padding: {Spacing.MD}px {Spacing.LG}px;
    font-size: {Typography.TEXT_BASE}px;
}}

#chatBubbleAI {{
    background-color: {Colors.SURFACE_ALT};
    color: {Colors.TEXT_PRIMARY};
    border: 1px solid {Colors.BORDER};
    border-radius: {Radius.LG}px;
    padding: {Spacing.MD}px {Spacing.LG}px;
    font-size: {Typography.TEXT_BASE}px;
}}

/* === File Drop Zone === */
#dropZone {{
    background-color: {Colors.PRIMARY_50};
    border: 2px dashed {Colors.PRIMARY};
    border-radius: {Radius.LG}px;
    padding: {Spacing.XXXL}px;
    color: {Colors.PRIMARY};
    font-size: {Typography.TEXT_LG}px;
}}

#dropZone:hover {{
    background-color: {Colors.PRIMARY_100};
    border-color: {Colors.PRIMARY_LIGHT};
}}
"""
