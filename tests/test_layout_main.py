import pytest
from pages._base_page import BasePage


# A throwaway page with a non-square grid. On a square grid, mixing up ROW_COUNT and
# COLUMN_COUNT would go unnoticed because both are the same number; 3 by 7 catches it.
class NonSquarePage(BasePage):
    ROW_COUNT = 3
    COLUMN_COUNT = 7


GRID_CLASSES = [BasePage, NonSquarePage]


@pytest.mark.parametrize("grid_class", GRID_CLASSES)
def test_layout_main_is_the_page_layout(qtbot, grid_class):

    # Arrange + Act
    page = grid_class()
    qtbot.addWidget(page)

    # Assert
    assert page.layout() is page.layout_main


@pytest.mark.parametrize("grid_class", GRID_CLASSES)
def test_layout_main_matches_grid_size(qtbot, grid_class):

    # Arrange + Act
    page = grid_class()
    qtbot.addWidget(page)

    # Assert
    assert page.layout_main.rowCount() == grid_class.ROW_COUNT
    assert page.layout_main.columnCount() == grid_class.COLUMN_COUNT


# Every row and column has stretch 1, so all cells share the space equally.
@pytest.mark.parametrize("grid_class", GRID_CLASSES)
def test_layout_main_cells_are_equal_size(qtbot, grid_class):

    # Arrange + Act
    page = grid_class()
    qtbot.addWidget(page)

    # Assert
    for row in range(grid_class.ROW_COUNT):
        assert page.layout_main.rowStretch(row) == 1

    for column in range(grid_class.COLUMN_COUNT):
        assert page.layout_main.columnStretch(column) == 1
