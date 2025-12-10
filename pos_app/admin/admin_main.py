
from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QListWidget, QStackedWidget, QLabel, QFrame, QVBoxLayout
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from .admin_dashboard import AdminDashboard
from .admin_products import AdminProducts
from .admin_cashiers import AdminCashiers
from .admin_reports import AdminReports

class AdminMainWindow(QMainWindow):
    def __init__(self, username='admin', logo_path=None):
        super().__init__()
        self.username = username
        self.logo_path = logo_path
        self.setWindowTitle('Admin - POS Dashboard')
        self.setMinimumSize(1000,600)
        self.setup_ui()

    def setup_ui(self):
        root = QWidget()
        self.setCentralWidget(root)
        layout = QHBoxLayout(root)

        sidebar = QFrame()
        sidebar.setMinimumWidth(220)
        sidebar.setObjectName('sidebar')
        sb_layout = QVBoxLayout(sidebar)
        sb_layout.setContentsMargins(12,12,12,12)

        if self.logo_path:
            pix = QPixmap(self.logo_path)
            logo = QLabel()
            logo.setPixmap(pix.scaledToWidth(140, Qt.TransformationMode.SmoothTransformation))
            logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
            sb_layout.addWidget(logo)

        self.menu = QListWidget()
        self.menu.addItems(['Dashboard','Products','Cashiers','Sales Report','Logout'])
        self.menu.currentRowChanged.connect(self.switch_page)
        sb_layout.addWidget(self.menu)
        sb_layout.addStretch()

        self.stack = QStackedWidget()
        self.dashboard = AdminDashboard()
        self.products = AdminProducts()
        self.cashiers = AdminCashiers()
        self.reports = AdminReports()

        self.stack.addWidget(self.dashboard)
        self.stack.addWidget(self.products)
        self.stack.addWidget(self.cashiers)
        self.stack.addWidget(self.reports)

        layout.addWidget(sidebar)
        layout.addWidget(self.stack, 1)

        self.menu.setCurrentRow(0)

    def switch_page(self, index):
        if index == 4:  # Logout
            self.close()
        else:
            self.stack.setCurrentIndex(index)
