from PySide6 import QtCore, QtWidgets

from pages._base_page import BasePage
from static_text.static_text_handler import process_static_text

class HomePage(BasePage):
    signal_html_replay_continued = QtCore.Signal()
    signal_live_game_continued = QtCore.Signal()

    def __init__(self):
        super().__init__()

        lbl_page_name = self.create_label("Data Retrieval Method", False, "top", None, None)
        btn_html_replay = self.create_button(process_static_text("html_replay.txt", True), self.signal_html_replay_continued.emit, True, None)
        btn_live_game = self.create_button(process_static_text("live_game.txt", True), self.signal_live_game_continued.emit, True, None)
