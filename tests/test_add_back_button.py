import pytest
from PySide6 import QtCore, QtWidgets
from pages._base_page import BasePage


# A throwaway page with a non-square grid. On a square grid, mixing up ROW_COUNT and
# COLUMN_COUNT would go unnoticed because both are the same number; 3 by 7 catches it.
class NonSquarePage(BasePage):
    ROW_COUNT = 3
    COLUMN_COUNT = 7


GRID_CLASSES = [BasePage, NonSquarePage]


def test_add_back_button_returns_back_button(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act
    button = page.add_back_button()

    # Assert
    assert isinstance(button, QtWidgets.QPushButton)
    assert button.text() == "Back"
    assert button.isEnabled() == True


# With no row given, the button goes in the last row of whatever grid the page has.
@pytest.mark.parametrize("grid_class", GRID_CLASSES)
def test_add_back_button_default_position(qtbot, grid_class):

    # Arrange
    page = grid_class()
    qtbot.addWidget(page)

    # Act
    button = page.add_back_button()

    # Assert
    index = page.layout_main.indexOf(button)
    assert page.layout_main.getItemPosition(index) == (grid_class.ROW_COUNT - 1, 0, 1, 1)

    item = page.layout_main.itemAtPosition(grid_class.ROW_COUNT - 1, 0)
    assert item.alignment() == QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignBottom


def test_add_back_button_custom_position(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act
    button = page.add_back_button(row=0, column=4, alignment="top-right")

    # Assert
    index = page.layout_main.indexOf(button)
    assert page.layout_main.getItemPosition(index) == (0, 4, 1, 1)

    item = page.layout_main.itemAtPosition(0, 4)
    assert item.alignment() == QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignTop


# waitSignal fails the test if signal_back is not emitted within the timeout.
def test_add_back_button_click_emits_signal_back(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    button = page.add_back_button()

    # Act + Assert
    with qtbot.waitSignal(page.signal_back, timeout=1000):
        qtbot.mouseClick(button, QtCore.Qt.MouseButton.LeftButton)


def test_add_back_button_rejects_cell_outside_grid(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act + Assert
    with pytest.raises(ValueError):
        page.add_back_button(row=5)

    assert page.layout_main.count() == 0
