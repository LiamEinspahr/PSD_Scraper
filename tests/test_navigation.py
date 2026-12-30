import pytest
from PySide6 import QtCore, QtWidgets
from PySide6.QtWebEngineWidgets import QWebEngineView

import psd_scraper_entry
from pages._base_page import BasePage


# Stands in for LiveGamePage. The real page loads https://pokemonshowdown.com/ as soon as it
# is built, and these tests should send no traffic to that site. Navigation only needs a page
# to switch to with a working Back button, so the stub has just that.
class StubLiveGamePage(BasePage):
    ROW_COUNT = 12
    COLUMN_COUNT = 12

    def __init__(self):
        super().__init__()

        self.set_window_title("Live Game Stub")
        self.add_back_button()


# A fixture is set-up code that pytest runs for every test that names it as an argument.
# monkeypatch swaps LiveGamePage for the stub, and puts the real one back after each test.
@pytest.fixture
def window(qtbot, monkeypatch):
    monkeypatch.setattr(psd_scraper_entry, "LiveGamePage", StubLiveGamePage)

    main_window = psd_scraper_entry.MainWindow()
    qtbot.addWidget(main_window)

    return main_window


# The Continue and Back buttons are local variables inside each page, so find them by text.
def find_button(page, text):
    for button in page.findChildren(QtWidgets.QPushButton):
        if button.text() == text:
            return button

    raise LookupError(f"No '{text}' button on {type(page).__name__}")


def click(qtbot, button):
    qtbot.mouseClick(button, QtCore.Qt.MouseButton.LeftButton)


def accept_disclaimer(qtbot, window):
    click(qtbot, find_button(window.disclaimer_page, "Continue"))


def choose_method(qtbot, window, index):
    window.home_page.combobox_data_retrieval_method.setCurrentIndex(index)
    click(qtbot, find_button(window.home_page, "Continue"))


# (combo box index, MainWindow attribute of the page it should open, window title).
# The order matches the home page's items: HTML Replay first, Live Game second.
METHOD_CASES = [
    (0, "html_replay_page", "PSD Scraper - HTML Replay Data Retrieval"),
    (1, "live_game_page", "PSD Scraper - Live Game Stub"),
]


# Guards the other tests: if the stub stopped being used, they would load the real site.
def test_window_uses_stub_and_no_web_view(window):

    # Assert
    assert isinstance(window.live_game_page, StubLiveGamePage)
    assert len(window.findChildren(QWebEngineView)) == 0


def test_starts_on_disclaimer(window):

    # Assert
    assert window.currentWidget() is window.disclaimer_page
    assert window.windowTitle() == "PSD Scraper - Disclaimer"
    assert len(window.page_history) == 0


def test_disclaimer_continue_goes_home(qtbot, window):

    # Act
    accept_disclaimer(qtbot, window)

    # Assert
    assert window.currentWidget() is window.home_page
    assert window.windowTitle() == "PSD Scraper - Home"


# Accepting the disclaimer clears the history, so Back from Home has nowhere to go.
# Home has no Back button, so its back signal is sent directly.
def test_disclaimer_cannot_be_returned_to(qtbot, window):

    # Arrange
    accept_disclaimer(qtbot, window)

    # Act
    window.home_page.signal_back.emit()

    # Assert
    assert window.currentWidget() is window.home_page
    assert len(window.page_history) == 0


# Also catches the combo box text and show_method_page's "HTML Replay" / "Live Game"
# drifting apart: if they stop matching, Continue stays on Home and this fails.
@pytest.mark.parametrize("index, page_name, title", METHOD_CASES)
def test_home_continue_opens_method_page(qtbot, window, index, page_name, title):

    # Arrange
    accept_disclaimer(qtbot, window)
    expected_page = getattr(window, page_name)
    expected_method = window.home_page.combobox_data_retrieval_method.itemText(index)

    # Act
    choose_method(qtbot, window, index)

    # Assert
    assert window.currentWidget() is expected_page
    assert window.windowTitle() == title
    assert window.data_retrieval_method == expected_method
    assert window.page_history == [window.home_page]


@pytest.mark.parametrize("index, page_name, title", METHOD_CASES)
def test_back_from_method_page_returns_home(qtbot, window, index, page_name, title):

    # Arrange
    accept_disclaimer(qtbot, window)
    choose_method(qtbot, window, index)
    method_page = getattr(window, page_name)

    # Act
    click(qtbot, find_button(method_page, "Back"))

    # Assert
    assert window.currentWidget() is window.home_page
    assert window.windowTitle() == "PSD Scraper - Home"
    assert len(window.page_history) == 0


def test_go_back_with_empty_history_stays_put(window):

    # Act
    window.go_back()

    # Assert
    assert window.currentWidget() is window.disclaimer_page
    assert len(window.page_history) == 0
