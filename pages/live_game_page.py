from PySide6 import QtCore, QtWidgets

from pages._base_page import BasePage
from static_text.static_text_handler import process_static_text


class LiveGamePage(BasePage):
    def __init__(self):
        super().__init__()

        self.add_back_button()

        return