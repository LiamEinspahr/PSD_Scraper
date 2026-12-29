from PySide6 import QtCore, QtWidgets

from pages._base_page import BasePage
from static_text.static_text_handler import process_static_text

class HomePage(BasePage):
    signal_data_retrieval_method_selected = QtCore.Signal(str)

    def __init__(self):
        super().__init__()

        self.set_window_title("Home")

        lbl_page_name = self.create_label("Data Retrieval Method")
        self.combobox_data_retrieval_method = self.create_combo_box(
            [process_static_text("html_replay.txt", True), process_static_text("live_game.txt", True)],
            None
        )
        btn_continue = self.create_button("Continue", self.on_continue_clicked, True)

        self.place_group([lbl_page_name, self.combobox_data_retrieval_method], row=2, column=0, alignment="center", column_span=5)
        self.place(btn_continue, row=4, column=4, alignment="bottom-right")

    def on_continue_clicked(self) -> None:
        self.signal_data_retrieval_method_selected.emit(self.combobox_data_retrieval_method.currentText())
