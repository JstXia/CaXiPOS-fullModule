
import sys
from PyQt6.QtWidgets import QApplication
from login.login_window import LoginWindow
from theme import APP_STYLE
import os

if __name__ == '__main__':
    app = QApplication(sys.argv)
    # apply simple stylesheet
    app.setStyleSheet(APP_STYLE)
    w = LoginWindow(logo_path=r"/mnt/data/Screenshot 2025-11-03 025712.png")
    w.show()
    sys.exit(app.exec())
