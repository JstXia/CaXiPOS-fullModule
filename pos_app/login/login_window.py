
from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QFrame
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt
from admin.admin_main import AdminMainWindow
from cashier.cashier_pos import CashierPOSWindow

class LoginWindow(QWidget):
    def __init__(self, logo_path=None):
        super().__init__()
        self.logo_path = logo_path
        self.setWindowTitle('POS System - Login')
        self.setMinimumSize(700,420)
        self.setup_ui()

    def setup_ui(self):
        main_layout = QHBoxLayout(self)

        # Left: logo + welcome
        left = QFrame()
        left.setMinimumWidth(280)
        left.setObjectName('sidebar')
        left_layout = QVBoxLayout(left)
        left_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if self.logo_path:
            pix = QPixmap(self.logo_path)
            logo = QLabel()
            logo.setPixmap(pix.scaledToWidth(160, Qt.TransformationMode.SmoothTransformation))
            logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
            left_layout.addWidget(logo)

        title = QLabel('Welcome to\nPyPOS')
        title.setObjectName('title')
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setFont(QFont('Arial', 18))
        left_layout.addWidget(title)

        # Right: login form
        right = QFrame()
        right_layout = QVBoxLayout(right)
        right_layout.setContentsMargins(60,40,60,40)
        right_layout.setSpacing(12)

        user_lbl = QLabel('Username')
        self.user_in = QLineEdit()
        pass_lbl = QLabel('Password')
        self.pass_in = QLineEdit()
        self.pass_in.setEchoMode(QLineEdit.EchoMode.Password)

        btn_login = QPushButton('Login')
        btn_exit = QPushButton('Exit')
        btn_login.clicked.connect(self.handle_login)
        btn_exit.clicked.connect(self.close)

        right_layout.addWidget(user_lbl)
        right_layout.addWidget(self.user_in)
        right_layout.addWidget(pass_lbl)
        right_layout.addWidget(self.pass_in)
        right_layout.addSpacing(10)
        right_layout.addWidget(btn_login)
        right_layout.addWidget(btn_exit)
        right_layout.addStretch()

        main_layout.addWidget(left, 1)
        main_layout.addWidget(right, 2)

    def handle_login(self):
        # Front-end only: simple role selection logic based on username
        username = self.user_in.text().strip()
        pwd = self.pass_in.text().strip()
        if username == '' or pwd == '':
            QMessageBox.warning(self, 'Input required', 'Enter username and password')
            return
        # Convention: usernames starting with 'admin' => admin, others => cashier
        if username.lower().startswith('admin'):
            w = AdminMainWindow(username=username, logo_path=self.logo_path)
            w.show()
            self.close()
        else:
            w = CashierPOSWindow(cashier_name=username, logo_path=self.logo_path)
            w.show()
            self.close()
