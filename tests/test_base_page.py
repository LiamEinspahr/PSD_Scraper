import pytest
from pages._base_page import BasePage


GRID_SIZE = 5


# Every (row, column, row_span, column_span) combo, going one step past each edge:
# rows/columns -1 to 5 and spans 0 to 6. That is 7 * 7 * 7 * 7 = 2401 cases.
def build_cases():
    cases = []
    for row in range(-1, GRID_SIZE + 1):
        for column in range(-1, GRID_SIZE + 1):
            for row_span in range(0, GRID_SIZE + 2):
                for column_span in range(0, GRID_SIZE + 2):
                    cases.append((row, column, row_span, column_span))
    return cases


# The expected answer, written as a plain rule instead of copying helper_check_cell's math.
# A cell fits when it starts inside the grid, is at least 1 cell big, and ends by the edge.
def cell_should_fit(row, column, row_span, column_span):
    if row < 0 or column < 0:
        return False

    if row_span < 1 or column_span < 1:
        return False

    if row + row_span > GRID_SIZE:
        return False

    if column + column_span > GRID_SIZE:
        return False

    return True


# parametrize is the loop: pytest calls this function once per case from build_cases(),
# passing that case's four values in as arguments.
@pytest.mark.parametrize("row, column, row_span, column_span", build_cases())
def test_helper_check_cell_all_combinations(qtbot, row, column, row_span, column_span):
    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act + Assert
    if cell_should_fit(row, column, row_span, column_span):
        # Fits: the call must not raise. Getting past this line is the pass.
        page.helper_check_cell(row, column, row_span, column_span)
    else:
        # Doesn't fit: the test fails unless the call raises ValueError.
        with pytest.raises(ValueError):
            page.helper_check_cell(row, column, row_span, column_span)
