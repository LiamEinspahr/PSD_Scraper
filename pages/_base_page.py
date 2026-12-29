# Currently Supported
# Button
# Checkbox
# Combo Box
# Label
# Line Edit
# Text Browser
#
# Layout
# The page is a grid of ROW_COUNT rows by COLUMN_COUNT columns, all equal size.
# Each page can set its own ROW_COUNT and COLUMN_COUNT as class attributes (default 5 by 5).
# create_* builds a widget, then place() puts it in a cell,
# or place_group() puts several widgets side by side in one cell.
# Rows and columns are counted from 0, the same as Qt's grid.

from PySide6 import QtWidgets, QtCore
from PySide6.QtWidgets import QLabel


ALIGNMENTS = {
    "top-left": QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignTop,
    "top": QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignTop,
    "top-right": QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignTop,
    "left": QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignVCenter,
    "center": QtCore.Qt.AlignmentFlag.AlignCenter,
    "right": QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter,
    "bottom-left": QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignBottom,
    "bottom": QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignBottom,
    "bottom-right": QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignBottom,
}

class BasePage(QtWidgets.QWidget):
    ROW_COUNT = 5
    COLUMN_COUNT = 5
    signal_back = QtCore.Signal()

    def __init__(self):
        super().__init__()

        self.layout_main = QtWidgets.QGridLayout(self)

        for row_index in range(self.ROW_COUNT):
            self.layout_main.setRowStretch(row_index, 1)

        for column_index in range(self.COLUMN_COUNT):
            self.layout_main.setColumnStretch(column_index, 1)

    # row=None puts the button in the last row, whatever size this page's grid is
    def add_back_button(self, row: int | None = None, column: int = 0, alignment: str = "bottom-left") -> QtWidgets.QPushButton:
        if row is None:
            row = self.ROW_COUNT - 1

        button = self.create_button("Back", self.signal_back.emit)
        self.place(button, row, column, alignment)
        return button


    def create_button(self, text: str, on_click=None, enabled: bool = True) -> QtWidgets.QPushButton:
        button = QtWidgets.QPushButton(text)

        if on_click is not None:
            button.clicked.connect(on_click)

        self.helper_stylize_button(button, enabled)

        return button

    def create_checkbox(self, text: str, checked: bool = False, on_toggle=None) -> QtWidgets.QCheckBox:
        checkbox = QtWidgets.QCheckBox(text)

        self.helper_stylize_checkbox(checkbox, checked)

        if on_toggle is not None:
            checkbox.toggled.connect(on_toggle)

        return checkbox

    def create_combo_box(self, options: list[str], on_change=None) -> QtWidgets.QComboBox:
        combo = QtWidgets.QComboBox()

        for option in options:
            combo.addItem(option)

        if on_change is not None:
            combo.currentTextChanged.connect(on_change)

        return combo

    def create_label(self, content: str, wrap: bool = False, alignment: str = "center", color: str | None = None) -> QLabel:
        label = QtWidgets.QLabel(content)

        self.helper_stylize_label(label, wrap, alignment, color)

        return(label)

    def create_line_edit(self, placeholder: str = "", on_submit=None) -> QtWidgets.QLineEdit:
        line_edit = QtWidgets.QLineEdit()

        self.helper_stylize_line_edit(line_edit, placeholder)

        if on_submit is not None:
            line_edit.returnPressed.connect(on_submit)

        return line_edit

    def create_text_browser(self, content: str, is_html: bool = False, open_external_links: bool = True) -> QtWidgets.QTextBrowser:
        browser = QtWidgets.QTextBrowser()

        if is_html:
            browser.setHtml(content)
        else:
            browser.setPlainText(content)

        self.helper_stylize_text_browser(browser, open_external_links)

        return browser

    def helper_check_cell(self, row: int, column: int, row_span: int, column_span: int) -> None:
        if row_span < 1 or column_span < 1:
            raise ValueError(f"Spans must be at least 1, got row_span={row_span} and column_span={column_span}")

        last_row = row + row_span - 1
        last_column = column + column_span - 1

        if row < 0 or last_row > self.ROW_COUNT - 1:
            raise ValueError(f"Rows {row} to {last_row} do not fit in a grid of rows 0 to {self.ROW_COUNT - 1}")

        if column < 0 or last_column > self.COLUMN_COUNT - 1:
            raise ValueError(f"Columns {column} to {last_column} do not fit in a grid of columns 0 to {self.COLUMN_COUNT - 1}")

    def helper_get_alignment(self, alignment: str) -> QtCore.Qt.AlignmentFlag:
        if alignment not in ALIGNMENTS:
            raise ValueError(f"Unknown alignment '{alignment}'. Valid alignments: {', '.join(ALIGNMENTS.keys())}")

        return ALIGNMENTS[alignment]

    def helper_stylize_button(self, button: QtWidgets.QPushButton, enabled: bool) -> None:
        button.setEnabled(enabled)

    def helper_stylize_checkbox(self, checkbox: QtWidgets.QCheckBox, checked: bool) -> None:
        checkbox.setChecked(checked)

    def helper_stylize_label(self, label: QLabel, wrap: bool, alignment: str, color: str | None) -> None:
        if color is not None:
            label.setStyleSheet(f"color: {color}")
        label.setAlignment(self.helper_get_alignment(alignment))
        label.setWordWrap(wrap)

    def helper_stylize_line_edit(self, line_edit: QtWidgets.QLineEdit, placeholder: str) -> None:
        line_edit.setPlaceholderText(placeholder)

    def helper_stylize_text_browser(self, browser: QtWidgets.QTextBrowser, open_external_links: bool) -> None:
        browser.setOpenExternalLinks(open_external_links)

    # alignment=None makes the widget fill its whole cell (useful for text browsers and long labels)
    def place(self, widget: QtWidgets.QWidget, row: int, column: int, alignment: str | None = "center", row_span: int = 1, column_span: int = 1) -> None:
        self.helper_check_cell(row, column, row_span, column_span)

        if alignment is None:
            self.layout_main.addWidget(widget, row, column, row_span, column_span)
        else:
            self.layout_main.addWidget(widget, row, column, row_span, column_span, self.helper_get_alignment(alignment))

    def place_group(self, widgets: list[QtWidgets.QWidget], row: int, column: int, alignment: str | None = "center", row_span: int = 1, column_span: int = 1) -> QtWidgets.QHBoxLayout:
        self.helper_check_cell(row, column, row_span, column_span)

        group = QtWidgets.QHBoxLayout()

        for widget in widgets:
            group.addWidget(widget)

        if alignment is None:
            self.layout_main.addLayout(group, row, column, row_span, column_span)
        else:
            self.layout_main.addLayout(group, row, column, row_span, column_span, self.helper_get_alignment(alignment))

        return group

    def set_window_title(self, title: str) -> None:
        self.setWindowTitle(title)