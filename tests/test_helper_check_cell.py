import pytest
from pages._base_page import BasePage


# A throwaway page with a non-square grid. On a square grid, mixing up ROW_COUNT and
# COLUMN_COUNT would go unnoticed because both are the same number; 3 by 7 catches it.
class NonSquarePage(BasePage):
    ROW_COUNT = 3
    COLUMN_COUNT = 7


# The grids to test. Every page uses the same helper_check_cell, so two grid shapes are
# enough: the 5 by 5 default and the non-square one above.
GRID_CLASSES = [BasePage, NonSquarePage]


# Positions are indexes: valid 0 to COUNT - 1. Test one step past each edge: -1 and COUNT.
# Spans are counts: valid 1 to COUNT. Test one step past each edge: 0 and COUNT + 1.
# range() stops before its end value, so each end gets + 1.
def build_cases():
    cases = []
    case_ids = []

    for grid_class in GRID_CLASSES:
        first_row = -1
        last_row = grid_class.ROW_COUNT
        first_column = -1
        last_column = grid_class.COLUMN_COUNT
        first_row_span = 0
        last_row_span = grid_class.ROW_COUNT + 1
        first_column_span = 0
        last_column_span = grid_class.COLUMN_COUNT + 1

        for row in range(first_row, last_row + 1):
            for column in range(first_column, last_column + 1):
                for row_span in range(first_row_span, last_row_span + 1):
                    for column_span in range(first_column_span, last_column_span + 1):
                        cases.append((grid_class, row, column, row_span, column_span))
                        case_ids.append(f"{grid_class.__name__}-r{row}-c{column}-rs{row_span}-cs{column_span}")

    return cases, case_ids


CASES, CASE_IDS = build_cases()


# The expected answer, written as a plain rule instead of copying helper_check_cell's math.
# A cell fits when it starts inside the grid, is at least 1 cell big, and ends by the edge.
def cell_should_fit(row_count, column_count, row, column, row_span, column_span):
    if row < 0 or column < 0:
        return False

    if row_span < 1 or column_span < 1:
        return False

    if row + row_span > row_count:
        return False

    if column + column_span > column_count:
        return False

    return True


# parametrize is the loop: pytest calls this function once per case, passing that case's
# grid class and four values in as arguments. ids names each case in the output.
@pytest.mark.parametrize("grid_class, row, column, row_span, column_span", CASES, ids=CASE_IDS)
def test_helper_check_cell_all_combinations(qtbot, grid_class, row, column, row_span, column_span):
    # Arrange
    page = grid_class()
    qtbot.addWidget(page)
    should_fit = cell_should_fit(grid_class.ROW_COUNT, grid_class.COLUMN_COUNT, row, column, row_span, column_span)

    # Act + Assert
    if should_fit:
        # Fits: the call must not raise. Getting past this line is the pass.
        page.helper_check_cell(row, column, row_span, column_span)
    else:
        # Doesn't fit: the test fails unless the call raises ValueError.
        with pytest.raises(ValueError):
            page.helper_check_cell(row, column, row_span, column_span)
