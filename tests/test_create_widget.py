import pytest
from PySide6 import QtCore, QtWidgets
from pages._base_page import BasePage

# Button
# Checkbox
# Combo Box
# Label
# Line Edit
# Text Browser


def test_create_button(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    clicks = []

    def record_click():
        clicks.append(1)

    # Act
    button = page.create_button("Test", record_click, enabled=False)
    qtbot.mouseClick(button, QtCore.Qt.MouseButton.LeftButton)

    # Assert
    assert button.text() == "Test"
    assert button.isEnabled() == False
    assert len(clicks) == 0


def test_create_checkbox(qtbot):

    # Arrange 
    page = BasePage()
    qtbot.addWidget(page)
    clicks = []

    def record_click():
            clicks.append(1)

    # Act
    checkbox = page.create_checkbox("Test", False, record_click, True)
    qtbot.mouseClick(checkbox, QtCore.Qt.MouseButton.LeftButton)

    # Assert
    assert checkbox.text() == "Test"
    assert checkbox.isChecked() == True
    assert checkbox.isEnabled() == True
    assert len(clicks) == 1



def test_create_combo_box(qtbot):
    # Arrange 
    page = BasePage()
    qtbot.addWidget(page)
    selections = []

    def record_selection(input: str):
        selections.append(input)

    # Act
    combo_box = page.create_combo_box(
         ["Option 1", "Option 2", "Option 3"],
         record_selection,
         -1,
         True
    )

    for iter in range(3):
        qtbot.keyClick(combo_box, QtCore.Qt.Key.Key_Down)

    # Assert
    assert combo_box.count() == 3
    assert combo_box.currentIndex() == 2
    assert combo_box.isEnabled() == True
    assert len(selections) == 3
    assert selections == ["Option 1", "Option 2", "Option 3"]


def test_create_combo_box_selected_by_text(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act
    combo_box = page.create_combo_box(["Option 1", "Option 2", "Option 3"], selected="Option 2")

    # Assert
    assert combo_box.currentIndex() == 1
    assert combo_box.currentText() == "Option 2"


# Text matching is exact and case-sensitive, so "option 2" is as unknown as "Missing".
@pytest.mark.parametrize("selected", ["Missing", "option 2", ""])
def test_create_combo_box_rejects_unknown_text(qtbot, selected):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act + Assert
    with pytest.raises(ValueError):
        page.create_combo_box(["Option 1", "Option 2", "Option 3"], selected=selected)


# With 3 options the valid indexes are -1 (no selection) through 2.
@pytest.mark.parametrize("selected", [-1, 0, 1, 2])
def test_create_combo_box_accepts_valid_index(qtbot, selected):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act
    combo_box = page.create_combo_box(["Option 1", "Option 2", "Option 3"], selected=selected)

    # Assert
    assert combo_box.currentIndex() == selected


# One step past each edge (-2 and 3), plus values further out.
@pytest.mark.parametrize("selected", [-2, -5, 3, 10])
def test_create_combo_box_rejects_out_of_range_index(qtbot, selected):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act + Assert
    with pytest.raises(ValueError):
        page.create_combo_box(["Option 1", "Option 2", "Option 3"], selected=selected)


def test_create_label(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act
    label = page.create_label("Test", wrap=True, alignment="top-left", color="red", enabled=False)

    # Assert
    assert label.text() == "Test"
    assert label.wordWrap() == True
    assert label.alignment() == QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignTop
    assert label.styleSheet() == "color: red"
    assert label.isEnabled() == False


def test_create_line_edit(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)
    submits = []

    def record_submit():
        submits.append(1)

    # Act
    line_edit = page.create_line_edit(placeholder="Type here", on_submit=record_submit, enabled=True)
    qtbot.keyClicks(line_edit, "Hello")
    qtbot.keyClick(line_edit, QtCore.Qt.Key.Key_Return)

    # Assert
    assert line_edit.placeholderText() == "Type here"
    assert line_edit.text() == "Hello"
    assert line_edit.isEnabled() == True
    assert len(submits) == 1


def test_create_text_browser(qtbot):

    # Arrange
    page = BasePage()
    qtbot.addWidget(page)

    # Act
    browser = page.create_text_browser("<b>Test</b>", is_html=True, open_external_links=False, enabled=False)

    # Assert
    assert browser.toPlainText() == "Test"
    assert browser.openExternalLinks() == False
    assert browser.isEnabled() == False
