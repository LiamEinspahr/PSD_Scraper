from PySide6 import QtCore, QtWidgets, QtWebEngineWidgets
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtCore import QUrl
from PySide6.QtWidgets import QApplication, QMainWindow

from browser.ad_blocker import AdBlocker
from browser.console_logging_page import ConsoleLoggingPage
from pages._base_page import BasePage
from static_text.static_text_handler import process_static_text


class LiveGamePage(BasePage):
    ROW_COUNT = 12
    COLUMN_COUNT = 12

    def __init__(self):
        super().__init__()

        self.set_window_title("Live Game Data Retrieval")
        self.add_back_button()

        # Text browsers
        console_logs = self.create_text_browser("", False, True)
        data_collection_logs = self.create_text_browser("logs", False, True)

        # Web view: the box on screen that shows the website
        view = QWebEngineView()

        # Web page: the website itself, with console logging added (must be set before the URL)
        web_page = ConsoleLoggingPage(view) # This line is to tell web_page what view OWNS it (which is "view")
        web_page.signal_console_message.connect(console_logs.append) # A subscriber on the outside, listens to whats emitted then fires the tied method
        view.setPage(web_page) # Now we display (separate from owning)

        # Ad blocker
        self.ad_blocker = AdBlocker()
        web_page.profile().setUrlRequestInterceptor(self.ad_blocker)

        # Load the site last, once everything above is ready
        web_page.setUrl(QUrl("https://pokemonshowdown.com/"))

        # Layout
        self.place(view, row=0, column=0, alignment=None, row_span=8, column_span=10)
        self.place(data_collection_logs, row=0, column=10, alignment=None, row_span=8, column_span=2)
        self.place(console_logs, row=8, column=0, alignment=None, row_span=3, column_span=12)


    