
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget, QPushButton, QHBoxLayout, QInputDialog, QMessageBox

class AdminCashiers(QWidget):
    def __init__(self):
        super().__init__()
        self.cashiers = []  # list of usernames
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        title = QLabel('Manage Cashiers')
        layout.addWidget(title)

        self.listw = QListWidget()
        layout.addWidget(self.listw)

        btn_layout = QHBoxLayout()
        btn_add = QPushButton('Add Cashier')
        btn_edit = QPushButton('Edit Selected')
        btn_delete = QPushButton('Delete Selected')
        btn_add.clicked.connect(self.add_cashier)
        btn_edit.clicked.connect(self.edit_cashier)
        btn_delete.clicked.connect(self.delete_cashier)
        btn_layout.addWidget(btn_add)
        btn_layout.addWidget(btn_edit)
        btn_layout.addWidget(btn_delete)
        layout.addLayout(btn_layout)

    def refresh(self):
        self.listw.clear()
        self.listw.addItems(self.cashiers)

    def add_cashier(self):
        name, ok = QInputDialog.getText(self, 'Add', 'Cashier username:')
        if not ok or not name: return
        self.cashiers.append(name)
        self.refresh()

    def edit_cashier(self):
        r = self.listw.currentRow()
        if r < 0: return
        name, ok = QInputDialog.getText(self, 'Edit', 'Username:', text=self.cashiers[r])
        if not ok or not name: return
        self.cashiers[r] = name
        self.refresh()

    def delete_cashier(self):
        r = self.listw.currentRow()
        if r < 0: return
        confirm = QMessageBox.question(self, 'Delete','Delete selected cashier?')
        if confirm == QMessageBox.StandardButton.Yes:
            self.cashiers.pop(r)
            self.refresh()
