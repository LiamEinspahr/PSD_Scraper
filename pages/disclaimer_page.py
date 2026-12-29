from PySide6 import QtCore
from pages._base_page import BasePage
from static_text.static_text_handler import process_static_text


class DisclaimerPage(BasePage):
    signal_disclaimer_tos_accepted = QtCore.Signal()

    def __init__(self):
        super().__init__()

        self.set_window_title("Disclaimer")

        lbl_disclaimer = self.create_label(process_static_text("disclaimer.txt", True), True, "center", None)
        btn_continue = self.create_button("Continue", self.signal_disclaimer_tos_accepted, True)

        self.place(lbl_disclaimer, row=1, column=1, alignment=None, row_span=4, column_span=5)
        self.place(btn_continue, row=5, column=5, alignment="bottom-right")
