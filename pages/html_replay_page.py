from PySide6 import QtCore, QtWidgets

from pages._base_page import BasePage
from static_text.static_text_handler import process_static_text


class HTMLReplayPage(BasePage):
    ROW_COUNT = 12
    COLUMN_COUNT = 12

    def __init__(self):
        super().__init__()

        self.set_window_title("HTML Replay Data Retrieval")

        self.add_back_button()

        return
