import pytest
from static_text import static_text_handler
from static_text.static_text_handler import format_static_text, process_static_text, read_static_text


# The text files the pages load. If one is renamed or deleted, read_static_text returns an
# empty list instead of raising, and the page shows blank text. This catches that.
REAL_FILES = ["disclaimer.txt", "html_replay.txt", "live_game.txt", "tos.txt"]

# (lines given, string expected)
FORMAT_CASES = [
    ([], ""),
    (["One"], "One"),
    (["One\n", "Two\n", "Three"], "One\nTwo\nThree"),
    (["One\n", "Two\n"], "One\nTwo"),
    (["One\n", "\n", "Three"], "One\n\nThree"),
]


# monkeypatch points the handler at pytest's temporary folder (tmp_path) for one test, so
# these tests read their own throwaway files instead of the real static_text folder.
@pytest.fixture
def text_folder(tmp_path, monkeypatch):
    monkeypatch.setattr(static_text_handler, "STATIC_TEXT_HANDLER_DIR", tmp_path)
    return tmp_path


# Windows line endings (\r\n), written as raw bytes so Python can't convert them on the way in.
def write_test_file(folder):
    path = folder / "test.txt"
    path.write_bytes(b"Line 1\r\nLine 2\r\nLine 3")


@pytest.mark.parametrize("lines, expected", FORMAT_CASES)
def test_format_static_text(lines, expected):

    # Act
    result = format_static_text(lines)

    # Assert
    assert result == expected


# Reading in text mode turns \r\n into \n, so every line but the last ends in a plain \n.
def test_read_static_text_returns_lines(text_folder):

    # Arrange
    write_test_file(text_folder)

    # Act
    result = read_static_text("test.txt")

    # Assert
    assert result == ["Line 1\n", "Line 2\n", "Line 3"]


def test_read_static_text_missing_file_returns_empty_list(text_folder):

    # Act
    result = read_static_text("missing.txt")

    # Assert
    assert result == []


def test_process_static_text_formatted(text_folder):

    # Arrange
    write_test_file(text_folder)

    # Act
    result = process_static_text("test.txt", True)

    # Assert
    assert result == "Line 1\nLine 2\nLine 3"


def test_process_static_text_unformatted(text_folder):

    # Arrange
    write_test_file(text_folder)

    # Act
    result = process_static_text("test.txt", False)

    # Assert
    assert result == ["Line 1\n", "Line 2\n", "Line 3"]


def test_process_static_text_missing_file(text_folder):

    # Act
    formatted = process_static_text("missing.txt", True)
    unformatted = process_static_text("missing.txt", False)

    # Assert
    assert formatted == ""
    assert unformatted == []


@pytest.mark.parametrize("file_name", REAL_FILES)
def test_real_static_text_files_have_content(file_name):

    # Act
    result = read_static_text(file_name)

    # Assert
    assert len(result) > 0
