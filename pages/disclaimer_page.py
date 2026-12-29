from PySide6 import QtCore
from pages._base_page import BasePage
from static_text.static_text_handler import process_static_text


class DisclaimerPage(BasePage):
    signal_continued = QtCore.Signal()

    def __init__(self):
        super().__init__()


        lbl_disclaimer =  self.create_label(process_static_text("disclaimer.txt", True), True, "center", None, None)
        btn_continue = self.create_button("Continue", self.signal_continued.emit, True, None)
