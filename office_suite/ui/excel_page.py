"""
Excel Workbook Editor Page
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QFileDialog, QMessageBox,
    QFrame, QComboBox, QSpinBox, QHeaderView, QLineEdit
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor
from design_tokens import Colors, Typography, Spacing, Radius
from modules.excel_handler import ExcelHandler


class ExcelPage(QWidget):
    def __init__(self):
        super().__init__()
        self.handler = ExcelHandler()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.XXL, Spacing.XXL, Spacing.XXL, Spacing.XXL)
        layout.setSpacing(Spacing.LG)

        # Header
        header = QHBoxLayout()
        title = QLabel("Excel Editor")
        title.setObjectName("pageTitle")
        header.addWidget(title)
        header.addStretch()

        btn_new = QPushButton("New Workbook")
        btn_new.setObjectName("primaryBtn")
        btn_new.clicked.connect(self.new_workbook)

        btn_open = QPushButton("Open .xlsx")
        btn_open.setObjectName("secondaryBtn")
        btn_open.clicked.connect(self.open_workbook)

        btn_save = QPushButton("Save")
        btn_save.setObjectName("accentBtn")
        btn_save.clicked.connect(self.save_workbook)

        header.addWidget(btn_new)
        header.addWidget(btn_open)
        header.addWidget(btn_save)
        layout.addLayout(header)

        # Status
        self.status_label = QLabel("No workbook loaded")
        self.status_label.setObjectName("sectionSubtitle")
        layout.addWidget(self.status_label)

        # Sheet Selector + Controls
        controls = QFrame()
        controls.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.SURFACE};
                border: 1px solid {Colors.BORDER};
                border-radius: {Radius.MD}px;
                padding: {Spacing.MD}px;
            }}
        """)
        controls_layout = QHBoxLayout(controls)
        controls_layout.setSpacing(Spacing.MD)

        controls_layout.addWidget(QLabel("Sheet:"))
        self.sheet_combo = QComboBox()
        self.sheet_combo.setMinimumWidth(150)
        self.sheet_combo.currentTextChanged.connect(self.on_sheet_changed)
        controls_layout.addWidget(self.sheet_combo)

        btn_add_sheet = QPushButton("Add Sheet")
        btn_add_sheet.setObjectName("secondaryBtn")
        btn_add_sheet.clicked.connect(self.add_sheet)
        controls_layout.addWidget(btn_add_sheet)

        controls_layout.addWidget(self._separator())

        controls_layout.addWidget(QLabel("Rows:"))
        self.rows_spin = QSpinBox()
        self.rows_spin.setRange(1, 1000)
        self.rows_spin.setValue(20)
        controls_layout.addWidget(self.rows_spin)

        controls_layout.addWidget(QLabel("Cols:"))
        self.cols_spin = QSpinBox()
        self.cols_spin.setRange(1, 100)
        self.cols_spin.setValue(10)
        controls_layout.addWidget(self.cols_spin)

        btn_resize = QPushButton("Resize")
        btn_resize.setObjectName("secondaryBtn")
        btn_resize.clicked.connect(self.resize_table)
        controls_layout.addWidget(btn_resize)

        controls_layout.addStretch()

        btn_style_header = QPushButton("Style Header")
        btn_style_header.setObjectName("accentBtn")
        btn_style_header.clicked.connect(self.style_header)
        controls_layout.addWidget(btn_style_header)

        layout.addWidget(controls)

        # Table Widget
        self.table = QTableWidget(20, 10)
        self.table.setFont(QFont(Typography.FONT_BODY.split(",")[0], Typography.TEXT_BASE))
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setDefaultSectionSize(32)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet(f"""
            QTableWidget {{
                alternate-background-color: {Colors.SURFACE_ALT};
            }}
        """)
        layout.addWidget(self.table)

    def _separator(self):
        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.VLine)
        sep.setStyleSheet(f"color: {Colors.BORDER};")
        return sep

    def new_workbook(self):
        self.handler.new_workbook()
        self.table.clearContents()
        self.sheet_combo.clear()
        self.sheet_combo.addItems(self.handler.get_sheet_names())
        self.status_label.setText("New workbook created")

    def open_workbook(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Excel File", "", "Excel Files (*.xlsx);;All Files (*)"
        )
        if file_path:
            try:
                self.handler.open_workbook(file_path)
                self.sheet_combo.clear()
                self.sheet_combo.addItems(self.handler.get_sheet_names())
                self.load_sheet_data()
                self.status_label.setText(f"Opened: {file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

    def save_workbook(self):
        if self.handler.workbook is None:
            QMessageBox.warning(self, "Warning", "No workbook to save")
            return
        self.sync_table_to_handler()
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Excel File", "workbook.xlsx", "Excel Files (*.xlsx)"
        )
        if file_path:
            try:
                saved = self.handler.save_workbook(file_path)
                self.status_label.setText(f"Saved: {saved}")
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

    def add_sheet(self):
        if self.handler.workbook is None:
            self.handler.new_workbook()
        name = f"Sheet{len(self.handler.get_sheet_names()) + 1}"
        self.handler.add_sheet(name)
        self.sheet_combo.clear()
        self.sheet_combo.addItems(self.handler.get_sheet_names())
        self.sheet_combo.setCurrentText(name)

    def on_sheet_changed(self, sheet_name):
        if sheet_name:
            self.load_sheet_data(sheet_name)

    def load_sheet_data(self, sheet_name=None):
        if self.handler.workbook is None:
            return
        data = self.handler.read_all_data(sheet_name)
        rows_count, cols_count = self.handler.get_sheet_dimensions(sheet_name)
        display_rows = max(rows_count, 20)
        display_cols = max(cols_count, 10)

        self.table.setRowCount(display_rows)
        self.table.setColumnCount(display_cols)

        for i, row_data in enumerate(data):
            for j, value in enumerate(row_data):
                if value is not None:
                    self.table.setItem(i, j, QTableWidgetItem(str(value)))

    def resize_table(self):
        self.table.setRowCount(self.rows_spin.value())
        self.table.setColumnCount(self.cols_spin.value())

    def sync_table_to_handler(self):
        if self.handler.workbook is None:
            self.handler.new_workbook()
        sheet_name = self.sheet_combo.currentText() or "Sheet"
        if sheet_name not in self.handler.get_sheet_names():
            sheet_name = self.handler.get_sheet_names()[0] if self.handler.get_sheet_names() else "Sheet"
        for row in range(self.table.rowCount()):
            for col in range(self.table.columnCount()):
                item = self.table.item(row, col)
                if item and item.text():
                    self.handler.write_cell(sheet_name, row + 1, col + 1, item.text())

    def style_header(self):
        if self.handler.workbook is None:
            return
        self.sync_table_to_handler()
        sheet_name = self.sheet_combo.currentText()
        self.handler.style_header_row(sheet_name)
        self.handler.auto_fit_columns(sheet_name)
        self.status_label.setText("Header styled with brand colors")

        # Visual feedback on table
        for col in range(self.table.columnCount()):
            item = self.table.item(0, col)
            if item:
                item.setBackground(QColor(Colors.PRIMARY))
                item.setForeground(QColor("#FFFFFF"))
                font = item.font()
                font.setBold(True)
                item.setFont(font)
