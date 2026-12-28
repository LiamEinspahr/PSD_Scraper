from PySide6 import QtCore, QtWidgets

from static_text.static_text_handler import process_static_text


class DisclaimerPage(QtWidgets.QWidget):
    continued = QtCore.Signal()

    def __init__(self):
        super().__init__()

        self.disclaimer = process_static_text("disclaimer.txt", True)
        self.text = QtWidgets.QLabel(self.disclaimer, alignment=QtCore.Qt.AlignCenter)
        self.text.setWordWrap(True)

        self.button = QtWidgets.QPushButton("Continue")
        self.button.clicked.connect(self.continued.emit)

        layout = QtWidgets.QVBoxLayout(self)
        layout.addWidget(self.text)
        layout.addWidget(self.button)