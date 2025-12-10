
# Theme file: colors and global stylesheet
COLOR_DARK = '#032f4b'
COLOR_PRIMARY = '#0b6fa4'
COLOR_ACCENT = '#50bfe6'
COLOR_BG = '#e6f7ff'
TEXT_COLOR = '#ffffff'

APP_STYLE = f"""
QWidget {{
    background: {COLOR_BG};
    font-family: Arial, sans-serif;
    font-size: 12px;
}}
QPushButton {{
    background: {COLOR_PRIMARY};
    color: white;
    border-radius: 6px;
    padding: 6px 10px;
}}
QPushButton#flat {{
    background: transparent;
    color: {COLOR_DARK};
}}
QLineEdit, QPlainTextEdit, QComboBox, QSpinBox {{
    background: white;
    border: 1px solid #cfd8e3;
    border-radius: 4px;
    padding: 4px;
}}
QTableWidget {{
    background: white;
    gridline-color: #dfeaf2;
}}
QHeaderView::section {{
    background: {COLOR_PRIMARY};
    color: white;
    padding: 4px;
    border: none;
}}
QStackedWidget {{
    background: transparent;
}}
QFrame#sidebar {{
    background: {COLOR_DARK};
}}
QLabel#title {{
    color: white;
    font-weight: bold;
    font-size: 16px;
}}
"""
