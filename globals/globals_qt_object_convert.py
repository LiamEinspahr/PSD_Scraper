from enum import Enum
from PySide6.QtWidgets import (  # Or replace PySide6 with PyQt6
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFrame,
    QGroupBox,
    QLabel,
    QLineEdit,
    QListWidget,
    QPlainTextEdit,
    QProgressBar,
    QPushButton,
    QRadioButton,
    QScrollArea,
    QSlider,
    QSpinBox,
    QTabWidget,
    QTableWidget,
    QTextEdit,
    QTreeWidget,
    QWidget,
)


class QtObjectConvert(Enum):
    button = QPushButton
    label = QLabel
    line = QLineEdit
    richtext = QTextEdit
    plaintext = QPlainTextEdit
    spinbox = QSpinBox
    doublespinbox = QDoubleSpinBox
    checkbox = QCheckBox
    radio = QRadioButton
    combobox = QComboBox
    slider = QSlider
    widget = QWidget
    frame = QFrame
    groupbox = QGroupBox
    scrollarea = QScrollArea
    tabs = QTabWidget
    progressbar = QProgressBar
    list = QListWidget
    table = QTableWidget
    tree = QTreeWidget

    @classmethod
    def from_str(cls, name: str):
        """Look up a widget class case-insensitively (e.g., 'Button' or 'button')."""
        return cls[name.lower()].value

    def create(self, *args, **kwargs):
        """Instantiate the widget directly from the enum member."""
        return self.value(*args, **kwargs)
