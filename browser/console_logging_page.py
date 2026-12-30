from PySide6 import QtCore
from PySide6.QtWebEngineCore import QWebEnginePage


# Almost identical to a regular QWebEnginepage except overridie the javaScriptConsoleMessage method to route to UI rather than
# console / terminal
class ConsoleLoggingPage(QWebEnginePage):
    signal_console_message = QtCore.Signal(str) # this sets up a CHANNEL of communication

    def javaScriptConsoleMessage(self, level, message, line_number, source_id):
        if level == QWebEnginePage.JavaScriptConsoleMessageLevel.ErrorMessageLevel:
            level_name = "ERROR"
        elif level == QWebEnginePage.JavaScriptConsoleMessageLevel.WarningMessageLevel:
            level_name = "WARN"
        else:
            level_name = "INFO"

        # Quasai-Publisher: Tell subscribers OUTSIDE OF THE CLASS this information
        self.signal_console_message.emit(f"[{level_name}] {message} ({source_id}:{line_number})") 
