import sys
from PySide6 import QtWidgets

from pages.disclaimer_page import DisclaimerPage


if __name__ == "__main__":
    app = QtWidgets.QApplication([])

    window = DisclaimerPage()
    window.resize(800, 600)
    window.show()

    sys.exit(app.exec())