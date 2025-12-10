
from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QHBoxLayout, QTableWidget, QTableWidgetItem, QPushButton, QLineEdit, QSpinBox, QMessageBox, QFrame
from PyQt6.QtCore import Qt
from .receipt_window import ReceiptWindow

class CashierPOSWindow(QMainWindow):
    def __init__(self, cashier_name='cashier', logo_path=None):
        super().__init__()
        self.cashier_name = cashier_name
        self.logo_path = logo_path
        self.setWindowTitle('Cashier - POS')
        self.setMinimumSize(1000,600)
        self.products = []  # frontend products list
        self.cart = []
        self.next_pid = 1
        self.setup_ui()
        self.populate_sample_products()

    def setup_ui(self):
        root = QWidget()
        self.setCentralWidget(root)
        layout = QHBoxLayout(root)

        left = QFrame()
        left.setMinimumWidth(520)
        left_layout = QVBoxLayout(left)
        title = QLabel(f'Cashier: {self.cashier_name}')
        left_layout.addWidget(title)

        self.search = QLineEdit()
        self.search.setPlaceholderText('Search products (filter by name)')
        self.search.textChanged.connect(self.refresh_products)
        left_layout.addWidget(self.search)

        self.table = QTableWidget(0,3)
        self.table.setHorizontalHeaderLabels(['ID','Name','Price'])
        left_layout.addWidget(self.table)

        btn_add = QPushButton('Add Selected to Cart')
        btn_add.clicked.connect(self.add_selected_to_cart)
        left_layout.addWidget(btn_add)

        right = QFrame()
        right_layout = QVBoxLayout(right)
        cart_title = QLabel('Cart')
        right_layout.addWidget(cart_title)
        self.cart_table = QTableWidget(0,4)
        self.cart_table.setHorizontalHeaderLabels(['Name','Qty','Price','Total'])
        right_layout.addWidget(self.cart_table)

        pay_layout = QHBoxLayout()
        self.total_lbl = QLabel('Total: 0.00')
        self.cash_in = QLineEdit()
        self.cash_in.setPlaceholderText('Cash received')
        btn_pay = QPushButton('Pay & Print Receipt')
        btn_pay.clicked.connect(self.handle_payment)
        pay_layout.addWidget(self.total_lbl)
        pay_layout.addWidget(self.cash_in)
        pay_layout.addWidget(btn_pay)
        right_layout.addLayout(pay_layout)

        layout.addWidget(left)
        layout.addWidget(right,1)

    def populate_sample_products(self):
        samples = [
            ('Apple', 0.50, 50),
            ('Banana', 0.30, 60),
            ('Bread', 1.20, 30),
            ('Milk', 0.90, 20),
        ]
        for name,price,stock in samples:
            self.products.append({'id': self.next_pid, 'name':name, 'price':price, 'stock':stock})
            self.next_pid += 1
        self.refresh_products()

    def refresh_products(self):
        q = self.search.text().lower()
        self.table.setRowCount(0)
        for p in self.products:
            if q and q not in p['name'].lower():
                continue
            r = self.table.rowCount()
            self.table.insertRow(r)
            self.table.setItem(r,0,QTableWidgetItem(str(p['id'])))
            self.table.setItem(r,1,QTableWidgetItem(p['name']))
            self.table.setItem(r,2,QTableWidgetItem(f"{p['price']:.2f}"))

    def add_selected_to_cart(self):
        r = self.table.currentRow()
        if r < 0:
            QMessageBox.warning(self, 'Select', 'Choose a product first')
            return
        pid = int(self.table.item(r,0).text())
        p = next((x for x in self.products if x['id']==pid), None)
        if not p:
            return
        # ask for qty
        qty, ok = QSpinBox.getInteger(self, 'Quantity','Quantity:', 1, 1, 999)
        # fallback simple: add 1
        qty = 1
        self.cart.append({'name':p['name'],'qty':qty,'price':p['price']})
        self.refresh_cart()

    def refresh_cart(self):
        self.cart_table.setRowCount(0)
        total = 0.0
        for it in self.cart:
            r = self.cart_table.rowCount()
            self.cart_table.insertRow(r)
            self.cart_table.setItem(r,0,QTableWidgetItem(it['name']))
            self.cart_table.setItem(r,1,QTableWidgetItem(str(it['qty'])))
            self.cart_table.setItem(r,2,QTableWidgetItem(f"{it['price']:.2f}"))
            self.cart_table.setItem(r,3,QTableWidgetItem(f"{it['qty']*it['price']:.2f}")) 
            total += it['qty']*it['price']
        self.total = total
        self.total_lbl.setText(f'Total: {total:.2f}')

    def handle_payment(self):
        try:
            cash = float(self.cash_in.text())
        except:
            QMessageBox.warning(self, 'Input', 'Enter valid cash amount')
            return
        if cash < self.total:
            QMessageBox.warning(self, 'Insufficient', 'Cash is less than total')
            return
        change = cash - self.total
        # open receipt window
        rwin = ReceiptWindow(store_name='PyPOS', cashier=self.cashier_name, items=self.cart, total=self.total, cash=cash, change=change)
        rwin.show()
        # clear cart
        self.cart = []
        self.refresh_cart()
        self.cash_in.clear()
