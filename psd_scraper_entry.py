import os
import sys
# Chromium internals: 3 = only FATAL messages get printed
os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = "--log-level=3"
# Qt categories: drop JS console messages and WebEngine context chatter
os.environ["QT_LOGGING_RULES"] = "js.*=false"

from PySide6 import QtWidgets

from pages.disclaimer_page import DisclaimerPage
from pages.home_page import HomePage
from pages.live_game_page import LiveGamePage
from pages.html_replay_page import HTMLReplayPage

class MainWindow(QtWidgets.QStackedWidget):
    def __init__(self):
        super().__init__()

        # Page(s) Delcarations
        self.disclaimer_page = DisclaimerPage()
        self.home_page = HomePage()
        self.live_game_page = LiveGamePage()
        self.html_replay_page = HTMLReplayPage()

        # Page(s) Accessible
        self.addWidget(self.disclaimer_page)
        self.addWidget(self.home_page)
        self.addWidget(self.live_game_page)
        self.addWidget(self.html_replay_page)

        # Window Title Handlers
        self.currentChanged.connect(self.update_window_title)
        self.update_window_title()


        # Globals
        self.data_retrieval_method: str | None = None
        self.page_history: list[QtWidgets.QWidget] = []

        # Signal Connections
        self.disclaimer_page.signal_disclaimer_tos_accepted.connect(self.on_disclaimer_accepted)
        self.home_page.signal_data_retrieval_method_selected.connect(self.show_method_page)

        # Back Button Connections (every page except the disclaimer)
        self.home_page.signal_back.connect(self.go_back)
        self.live_game_page.signal_back.connect(self.go_back)
        self.html_replay_page.signal_back.connect(self.go_back)

    def on_disclaimer_accepted(self) -> None:
        self.show_home_page()

        # the disclaimer cannot be returned to, so Home becomes the bottom of the history
        self.page_history.clear()

    def show_method_page(self, method: str) -> None:
        self.data_retrieval_method = method
        print(f"Data retrieval method selected: {method}")

        if method == "HTML Replay":
            self.show_html_replay_page()
        elif method == "Live Game":
            self.show_live_game_page()

    def show_disclaimer_page(self):
        self.navigate_to(self.disclaimer_page)

    def show_home_page(self):
        self.navigate_to(self.home_page)

    def show_live_game_page(self):
        self.navigate_to(self.live_game_page)

    def show_html_replay_page(self):
        self.navigate_to(self.html_replay_page)

    def update_window_title(self) -> None:
        page = self.currentWidget()
        if page is not None and page.windowTitle() != "":
            self.setWindowTitle(f"PSD Scraper - {page.windowTitle()}")
        else:
            self.setWindowTitle("PSD Scraper")

    # goes forward: remembers the page being left, then switches
    def navigate_to(self, page: QtWidgets.QWidget) -> None:
        current_page = self.currentWidget()
        if current_page is not None and current_page is not page:
            self.page_history.append(current_page)
        self.setCurrentWidget(page)

    # goes back: switches directly (not through navigate_to), so the page being left is not remembered
    def go_back(self) -> None:
        if len(self.page_history) == 0:
            return
        previous_page = self.page_history.pop()
        self.setCurrentWidget(previous_page)

 


if __name__ == "__main__":
    app = QtWidgets.QApplication([])

    window = MainWindow()
    window.resize(800, 600)
    window.show()

    sys.exit(app.exec()) 