import pytest
from PySide6 import QtCore
from pages._base_page import BasePage

VALID_ALIGNMENTS_KEY_VALUES = {
    "top-left": QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignTop,
    "top": QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignTop,
    "top-right": QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignTop,
    "left": QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignVCenter,
    "center": QtCore.Qt.AlignmentFlag.AlignCenter,
    "right": QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter,
    "bottom-left": QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignBottom,
    "bottom": QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignBottom,
    "bottom-right": QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignBottom,
}

TEST_VALID_ALIGNMENT_KEYS = [
    "top-left", "top", "top-right",
    "left", "center", "right",
    "bottom-left", "bottom", "bottom-right",
]

TEST_INVALID_ALIGNMENT_KEYS = [
    "upside-down", "inside-out", "right-side-up",
    "top-center", "center-center", "bottom-center",
    "left-most", "right-most", "top-most", "bottom-most"
]


@pytest.mark.parametrize("alignment", TEST_VALID_ALIGNMENT_KEYS)
def test_helper_get_alignment_accepts_valids(qtbot, alignment):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act
    result = page.helper_get_alignment(alignment)

    # Assert
    assert result == VALID_ALIGNMENTS_KEY_VALUES[alignment]


@pytest.mark.parametrize("alignment", TEST_INVALID_ALIGNMENT_KEYS)
def test_helper_get_alignment_rejects_invalids(qtbot, alignment):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act + Assert
    with pytest.raises(ValueError):
        page.helper_get_alignment(alignment)