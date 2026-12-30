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


def build_widgets(count):
    widgets = []

    for number in range(count):
        widgets.append(QtWidgets.QLabel(f"Widget {number}"))

    return widgets


def test_place_group_holds_widgets_in_order(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widgets = build_widgets(3)

    # Act
    group = page.place_group(widgets, 0, 0)

    # Assert
    assert isinstance(group, QtWidgets.QHBoxLayout)
    assert group.count() == 3

    for position in range(3):
        assert group.itemAt(position).widget() is widgets[position]
        assert widgets[position].parentWidget() is page


@pytest.mark.parametrize("row, column, row_span, column_span", CELLS)
def test_place_group_puts_group_in_cell(qtbot, row, column, row_span, column_span):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widgets = build_widgets(2)

    # Act
    group = page.place_group(widgets, row, column, "center", row_span, column_span)

    # Assert
    index = page.layout_main.indexOf(group)
    assert page.layout_main.getItemPosition(index) == (row, column, row_span, column_span)


@pytest.mark.parametrize("alignment", ALIGNMENT_KEYS)
def test_place_group_sets_alignment(qtbot, alignment):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widgets = build_widgets(2)

    # Act
    group = page.place_group(widgets, 0, 0, alignment)

    # Assert
    assert group.alignment() == page.helper_get_alignment(alignment)


def test_place_group_default_alignment_is_center(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widgets = build_widgets(2)

    # Act
    group = page.place_group(widgets, 0, 0)

    # Assert
    assert group.alignment() == QtCore.Qt.AlignmentFlag.AlignCenter


# No alignment means the group stretches to fill its whole cell.
def test_place_group_alignment_none_fills_cell(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widgets = build_widgets(2)

    # Act
    group = page.place_group(widgets, 0, 0, None)

    # Assert
    assert group.alignment() == QtCore.Qt.AlignmentFlag(0)


# helper_check_cell has its own exhaustive test. This only checks that place_group calls it,
# and that a bad cell is rejected before anything is added to the grid.
def test_place_group_rejects_cell_outside_grid(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    widgets = build_widgets(2)

    # Act + Assert
    with pytest.raises(ValueError):
        page.place_group(widgets, 0, 5)

    assert page.layout_main.count() == 0
