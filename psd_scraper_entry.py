import sys
from PySide6 import QtWidgets

from pages.disclaimer_page import DisclaimerPage
from pages.home_page import HomePage

class MainWindow(QtWidgets.QStackedWidget):
    def __init__(self):
        super().__init__()

        self.disclaimer_page = DisclaimerPage()
        self.home_page = HomePage()

        self.addWidget(self.disclaimer_page)
        self.addWidget(self.home_page)

        self.selected_method: str | None = None

        self.disclaimer_page.signal_continued.connect(self.show_home_page)
        self.home_page.signal_method_selected.connect(self.on_method_selected)

    def on_method_selected(self, method: str) -> None:
        self.selected_method = method
        print(f"Data retrieval method selected: {method}")

        # TODO: switch to the page for the chosen method once those pages exist
        if method == "HTML Replay":
            pass
        elif method == "Live Game":
            pass

    def show_home_page(self):
        self.setCurrentWidget(self.home_page)
 


if __name__ == "__main__":
    app = QtWidgets.QApplication([])

    window = MainWindow()
    window.resize(800, 600)
    window.show()

    sys.exit(app.exec()) 