"""
Excel Handler
Create, read, and edit .xlsx files using openpyxl.
"""

import os
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.utils import get_column_letter


class ExcelHandler:
    def __init__(self):
        self.workbook = None
        self.file_path = None

    def new_workbook(self):
        self.workbook = Workbook()
        self.file_path = None
        return True

    def open_workbook(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        self.workbook = load_workbook(file_path)
        self.file_path = file_path
        return True

    def save_workbook(self, file_path=None):
        if self.workbook is None:
            raise ValueError("No workbook is open")
        save_path = file_path or self.file_path
        if save_path is None:
            raise ValueError("No file path specified")
        self.workbook.save(save_path)
        self.file_path = save_path
        return save_path

    def get_sheet_names(self):
        if self.workbook is None:
            return []
        return self.workbook.sheetnames

    def get_active_sheet(self):
        if self.workbook is None:
            return None
        return self.workbook.active

    def add_sheet(self, name):
        if self.workbook is None:
            self.new_workbook()
        return self.workbook.create_sheet(title=name)

    def write_cell(self, sheet_name, row, col, value):
        if self.workbook is None:
            self.new_workbook()
        sheet = self.workbook[sheet_name] if sheet_name in self.workbook.sheetnames else self.workbook.active
        sheet.cell(row=row, column=col, value=value)

    def read_cell(self, sheet_name, row, col):
        if self.workbook is None:
            return None
        sheet = self.workbook[sheet_name] if sheet_name in self.workbook.sheetnames else self.workbook.active
        return sheet.cell(row=row, column=col).value

    def write_row(self, sheet_name, row_num, values):
        if self.workbook is None:
            self.new_workbook()
        sheet = self.workbook[sheet_name] if sheet_name in self.workbook.sheetnames else self.workbook.active
        for col, val in enumerate(values, 1):
            sheet.cell(row=row_num, column=col, value=val)

    def read_all_data(self, sheet_name=None):
        if self.workbook is None:
            return []
        sheet = self.workbook[sheet_name] if sheet_name and sheet_name in self.workbook.sheetnames else self.workbook.active
        data = []
        for row in sheet.iter_rows(values_only=True):
            data.append(list(row))
        return data

    def get_sheet_dimensions(self, sheet_name=None):
        if self.workbook is None:
            return (0, 0)
        sheet = self.workbook[sheet_name] if sheet_name and sheet_name in self.workbook.sheetnames else self.workbook.active
        return (sheet.max_row or 0, sheet.max_column or 0)

    def style_header_row(self, sheet_name=None, row=1):
        if self.workbook is None:
            return
        sheet = self.workbook[sheet_name] if sheet_name and sheet_name in self.workbook.sheetnames else self.workbook.active
        header_font = Font(bold=True, color="FFFFFF", size=11)
        header_fill = PatternFill(start_color="0E7C6B", end_color="0E7C6B", fill_type="solid")
        header_align = Alignment(horizontal="center", vertical="center")
        for col in range(1, (sheet.max_column or 1) + 1):
            cell = sheet.cell(row=row, column=col)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_align

    def auto_fit_columns(self, sheet_name=None):
        if self.workbook is None:
            return
        sheet = self.workbook[sheet_name] if sheet_name and sheet_name in self.workbook.sheetnames else self.workbook.active
        for col in range(1, (sheet.max_column or 1) + 1):
            max_len = 0
            col_letter = get_column_letter(col)
            for row in range(1, (sheet.max_row or 1) + 1):
                val = sheet.cell(row=row, column=col).value
                if val:
                    max_len = max(max_len, len(str(val)))
            sheet.column_dimensions[col_letter].width = min(max_len + 4, 50)

    def add_bar_chart(self, sheet_name=None, title="Chart", data_range=None, position="E1"):
        if self.workbook is None:
            return
        sheet = self.workbook[sheet_name] if sheet_name and sheet_name in self.workbook.sheetnames else self.workbook.active
        chart = BarChart()
        chart.title = title
        chart.style = 10
        if data_range:
            min_col, min_row, max_col, max_row = data_range
            data = Reference(sheet, min_col=min_col, min_row=min_row, max_col=max_col, max_row=max_row)
            chart.add_data(data, titles_from_data=True)
        sheet.add_chart(chart, position)
