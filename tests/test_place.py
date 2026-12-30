import pytest
from PySide6 import QtCore, QtWidgets
from pages._base_page import BasePage


# (row, column, row_span, column_span) on the default 5 by 5 grid:
# the first cell, the last cell, a block in the middle, and the whole grid.
CELLS = [
    (0, 0, 1, 1),
    (4, 4, 1, 1),
    (1, 2, 2, 3),
    (0, 0, 5, 5),
]

ALIGNMENT_KEYS = [
    "top-left", "top", "top-right",
    "left", "center", "right",
    "bottom-left", "bottom", "bottom-right",
]


@pytest.mark.parametrize("row, column, row_span, column_span", CELLS)
def test_place_puts_widget_in_cell(qtbot, row, column, row_span, column_span):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widget = QtWidgets.QLabel("Test")

    # Act
    page.place(widget, row, column, "center", row_span, column_span)

    # Assert
    index = page.layout_main.indexOf(widget)
    assert page.layout_main.getItemPosition(index) == (row, column, row_span, column_span)
    assert widget.parentWidget() is page


@pytest.mark.parametrize("alignment", ALIGNMENT_KEYS)
def test_place_sets_alignment(qtbot, alignment):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widget = QtWidgets.QLabel("Test")

    # Act
    page.place(widget, 0, 0, alignment)

    # Assert
    item = page.layout_main.itemAtPosition(0, 0)
    assert item.alignment() == page.helper_get_alignment(alignment)


def test_place_default_alignment_is_center(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widget = QtWidgets.QLabel("Test")

    # Act
    page.place(widget, 0, 0)

    # Assert
    item = page.layout_main.itemAtPosition(0, 0)
    assert item.alignment() == QtCore.Qt.AlignmentFlag.AlignCenter


# No alignment means the widget stretches to fill its whole cell.
def test_place_alignment_none_fills_cell(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widget = QtWidgets.QLabel("Test")

    # Act
    page.place(widget, 0, 0, None)

    # Assert
    item = page.layout_main.itemAtPosition(0, 0)
    assert item.alignment() == QtCore.Qt.AlignmentFlag(0)


# helper_check_cell has its own exhaustive test. This only checks that place calls it,
# and that a bad cell is rejected before anything is added to the grid.
def test_place_rejects_cell_outside_grid(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widget = QtWidgets.QLabel("Test")

    # Act + Assert
    with pytest.raises(ValueError):
        page.place(widget, 5, 0)

    assert page.layout_main.count() == 0
