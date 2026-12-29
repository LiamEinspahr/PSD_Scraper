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
    def __init__(self):
        super().__init__()

        self.layout_main = QtWidgets.QVBoxLayout(self)


    def add_stretch(self, layout: QtWidgets.QBoxLayout | None = None) -> None:
        if layout is None:
            self.layout_main.addStretch()
        else:
            layout.addStretch()

    def create_button(self, text: str, on_click=None, enabled: bool = True, layout: QtWidgets.QBoxLayout | None = None) -> QtWidgets.QPushButton:
        button = QtWidgets.QPushButton(text)

        if on_click is not None:
            button.clicked.connect(on_click)

        self.helper_stylize_button(button, enabled)

        self.helper_add_to_layout(button, layout)

        return button

    def create_checkbox(self, text: str, checked: bool = False, on_toggle=None, layout: QtWidgets.QBoxLayout | None = None) -> QtWidgets.QCheckBox:
        checkbox = QtWidgets.QCheckBox(text)

        self.helper_stylize_checkbox(checkbox, checked)

        if on_toggle is not None:
            checkbox.toggled.connect(on_toggle)

        self.helper_add_to_layout(checkbox, layout)

        return checkbox

    def create_combo_box(self, options: list[str], on_change=None, layout: QtWidgets.QBoxLayout | None = None) -> QtWidgets.QComboBox:
        combo = QtWidgets.QComboBox()

        for option in options:
            combo.addItem(option)

        if on_change is not None:
            combo.currentTextChanged.connect(on_change)

        self.helper_add_to_layout(combo, layout)

        return combo

    def create_label(self, content: str, wrap: bool = False, alignment: str = "center", color: str | None = None, layout: QtWidgets.QBoxLayout | None = None):
        label = QtWidgets.QLabel(content)

        self.helper_stylize_label(label, wrap, alignment, color)

        self.helper_add_to_layout(label, layout)

        return(label)

    def create_line_edit(self, placeholder: str = "", on_submit=None, layout: QtWidgets.QBoxLayout | None = None) -> QtWidgets.QLineEdit:
        line_edit = QtWidgets.QLineEdit()

        self.helper_stylize_line_edit(line_edit, placeholder)

        if on_submit is not None:
            line_edit.returnPressed.connect(on_submit)

        self.helper_add_to_layout(line_edit, layout)

        return line_edit

    def create_row(self) -> QtWidgets.QHBoxLayout:
        row = QtWidgets.QHBoxLayout()

        self.layout_main.addLayout(row)

        return row

    def create_text_browser(self, content: str, is_html: bool = False, open_external_links: bool = True, layout: QtWidgets.QBoxLayout | None = None) -> QtWidgets.QTextBrowser:
        browser = QtWidgets.QTextBrowser()

        if is_html:
            browser.setHtml(content)
        else:
            browser.setPlainText(content)

        self.helper_stylize_text_browser(browser, open_external_links)

        self.helper_add_to_layout(browser, layout)

        return browser

    def helper_add_to_layout(self, obj: QtWidgets.QWidget, layout: QtWidgets.QBoxLayout | None = None) -> None:
        if layout is None:
            self.layout_main.addWidget(obj)
        else:
            layout.addWidget(obj)

    def helper_stylize_button(self, button: QtWidgets.QPushButton, enabled: bool) -> None:
        button.setEnabled(enabled)

    def helper_stylize_checkbox(self, checkbox: QtWidgets.QCheckBox, checked: bool) -> None:
        checkbox.setChecked(checked)

    def helper_stylize_label(self, label: QLabel, wrap: bool, alignment: str, color: str | None) -> None:
        if color is not None:
            label.setStyleSheet(f"color: {color}")
        label.setAlignment(ALIGNMENTS[alignment])
        label.setWordWrap(wrap)

    def helper_stylize_line_edit(self, line_edit: QtWidgets.QLineEdit, placeholder: str) -> None:
        line_edit.setPlaceholderText(placeholder)

    def helper_stylize_text_browser(self, browser: QtWidgets.QTextBrowser, open_external_links: bool) -> None:
        browser.setOpenExternalLinks(open_external_links)
