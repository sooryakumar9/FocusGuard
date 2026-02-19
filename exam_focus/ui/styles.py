
# Light Mode Styles
LIGHT_STYLE = """
QMainWindow {
    background-color: #FFFFFF;
}
QWidget {
    color: #212121;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
QPushButton {
    background-color: #10B981;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 12px 24px;
    font-size: 14px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: #059669;
}
QPushButton:pressed {
    background-color: #047857;
}
QPushButton:disabled {
    background-color: #A0A0A0;
}
QPushButton#dangerButton {
    background-color: #EF4444;
    color: white;
}
QPushButton#dangerButton:hover {
    background-color: #DC2626;
}
QPushButton#warningButton {
    background-color: #F59E0B;
    color: #212121;
}
QPushButton#secondaryButton {
    background-color: #F8F8F8;
    color: #212121;
    border: 1px solid #E5E7EB;
}
QLabel {
    color: #212121;
    font-size: 14px;
}
QLabel#h1 {
    font-size: 24px;
    font-weight: bold;
    color: #212121;
}
QLabel#h2 {
    font-size: 18px;
    font-weight: bold;
    color: #212121;
}
QLabel#subtitle {
    font-size: 12px;
    color: #757575;
}
QLineEdit {
    background-color: #F8F8F8;
    border: 1px solid #E5E7EB;
    border-radius: 6px;
    padding: 8px;
    color: #212121;
    selection-background-color: #10B981;
}
QLineEdit:focus {
    border: 2px solid #10B981;
}
QTextEdit, QTimeEdit {
    background-color: #F8F8F8;
    border: 1px solid #E5E7EB;
    border-radius: 6px;
    padding: 8px;
    color: #212121;
}
QListWidget, QTableWidget, QTreeWidget, QTreeView {
    background-color: #FAFAFA;
    border: 1px solid #E5E7EB;
    border-radius: 8px;
    alternate-background-color: #F0F0F0;
    selection-background-color: #10B981;
    selection-color: white;
}
QHeaderView {
    background-color: #F8F8F8;
    border: none;
}
QHeaderView::section {
    background-color: #F8F8F8;
    color: #212121;
    border: 1px solid #E5E7EB;
    padding: 4px;
}
QTableCornerButton::section {
    background-color: #F8F8F8;
    border: 1px solid #E5E7EB;
}
QCheckBox {
    color: #212121;
    spacing: 5px;
}
QGroupBox {
    color: #212121;
    border: 1px solid #E5E7EB;
    border-radius: 6px;
    margin-top: 10px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px;
}
QTabWidget::pane {
    border: 1px solid #E5E7EB;
    border-radius: 4px;
}
QTabBar::tab {
    background: #F8F8F8;
    border: 1px solid #E5E7EB;
    padding: 8px 16px;
    margin-right: 4px;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
}
QTabBar::tab:selected {
    background: #FFFFFF;
    border-bottom-color: #FFFFFF;
    color: #10B981;
    font-weight: bold;
}
QProgressBar {
    border: 1px solid #E5E7EB;
    border-radius: 4px;
    text-align: center;
}
QProgressBar::chunk {
    background-color: #10B981;
}
QComboBox {
    border: 1px solid #E5E7EB;
    border-radius: 6px;
    padding: 4px;
    min-width: 6em;
}
QFrame#card {
    background-color: #FAFAFA;
    border-radius: 8px;
    border: 1px solid #E5E7EB;
}
QPushButton#startBtn {
    background-color: #10B981;
    border-radius: 30px;
    font-size: 22px;
    font-weight: bold;
    color: white;
}
QPushButton#startBtn:hover {
    background-color: #059669;
}
QPushButton#stopBtn {
    background-color: #EF4444; 
    border-radius: 30px;
    font-size: 22px;
    font-weight: bold;
    color: white;
}
QPushButton#stopBtn:hover {
    background-color: #DC2626;
}
QLabel#statTitle {
    color: #757575;
    font-size: 12px;
}
QLabel#statValue {
    color: #212121;
    font-size: 20px;
    font-weight: bold;
}
QWidget#sidebar {
    background-color: #F8F8F8; 
    border-right: 1px solid #E5E7EB;
}
QPushButton#navButton {
    text-align: left;
    background-color: transparent;
    border: none;
    padding: 12px;
    color: #212121;
}
QPushButton#navButton:hover {
    background-color: #E5E7EB;
    border-radius: 6px;
}
"""

# Dark Mode Styles
DARK_STYLE = """
QMainWindow {
    background-color: #1A1A1A;
}
QWidget {
    color: #F5F5F5;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
QPushButton {
    background-color: #34D399;
    color: #1A1A1A;
    border: none;
    border-radius: 8px;
    padding: 12px 24px;
    font-size: 14px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: #10B981;
}
QPushButton:pressed {
    background-color: #059669;
}
QPushButton:disabled {
    background-color: #404040;
    color: #808080;
}
QPushButton#dangerButton {
    background-color: #F87171;
    color: #1A1A1A;
}
QPushButton#dangerButton:hover {
    background-color: #EF4444;
}
QPushButton#warningButton {
    background-color: #FBBF24;
    color: #1A1A1A;
}
QPushButton#secondaryButton {
    background-color: #2D2D2D;
    color: #F5F5F5;
    border: 1px solid #404040;
}
QLabel {
    color: #F5F5F5;
    font-size: 14px;
}
QLabel#h1 {
    font-size: 24px;
    font-weight: bold;
    color: #F5F5F5;
}
QLabel#h2 {
    font-size: 18px;
    font-weight: bold;
    color: #F5F5F5;
}
QLabel#subtitle {
    font-size: 12px;
    color: #A0A0A0;
}
QLineEdit {
    background-color: #2D2D2D;
    border: 1px solid #404040;
    border-radius: 6px;
    padding: 8px;
    color: #F5F5F5;
    selection-background-color: #34D399;
    selection-color: #1A1A1A;
}
QLineEdit:focus {
    border: 2px solid #34D399;
}
QTextEdit, QTimeEdit {
    background-color: #2D2D2D;
    border: 1px solid #404040;
    border-radius: 6px;
    padding: 8px;
    color: #F5F5F5;
}
QListWidget, QTableWidget, QTreeWidget, QTreeView {
    background-color: #333333;
    border: 1px solid #404040;
    border-radius: 8px;
    alternate-background-color: #2A2A2A;
    selection-background-color: #34D399;
    selection-color: #1A1A1A;
    color: #F5F5F5;
}
QHeaderView {
    background-color: #2D2D2D;
    border: none;
}
QHeaderView::section {
    background-color: #2D2D2D;
    color: #F5F5F5;
    border: 1px solid #404040;
    padding: 4px;
}
QTableCornerButton::section {
    background-color: #2D2D2D;
    border: 1px solid #404040;
}
QCheckBox {
    color: #F5F5F5;
    spacing: 5px;
}
QGroupBox {
    color: #F5F5F5;
    border: 1px solid #404040;
    border-radius: 6px;
    margin-top: 10px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px;
}
QTabWidget::pane {
    border: 1px solid #404040;
    border-radius: 4px;
}
QTabBar::tab {
    background: #2D2D2D;
    border: 1px solid #404040;
    padding: 8px 16px;
    margin-right: 4px;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
    color: #A0A0A0;
}
QTabBar::tab:selected {
    background: #1A1A1A;
    border-bottom-color: #1A1A1A;
    color: #34D399;
    font-weight: bold;
}
QProgressBar {
    border: 1px solid #404040;
    border-radius: 4px;
    text-align: center;
    color: #F5F5F5;
}
QProgressBar::chunk {
    background-color: #34D399;
}
QComboBox {
    background-color: #2D2D2D;
    border: 1px solid #404040;
    border-radius: 6px;
    padding: 4px;
    color: #F5F5F5;
}
QComboBox QAbstractItemView {
    background-color: #2D2D2D;
    color: #F5F5F5;
    selection-background-color: #34D399;
    selection-color: #1A1A1A;
}
QFrame#card {
    background-color: #2D2D2D;
    border-radius: 8px;
    border: 1px solid #404040;
}
QPushButton#startBtn {
    background-color: #34D399;
    border-radius: 30px;
    font-size: 22px;
    font-weight: bold;
    color: #1A1A1A;
}
QPushButton#startBtn:hover {
    background-color: #10B981;
}
QPushButton#stopBtn {
    background-color: #F87171; 
    border-radius: 30px;
    font-size: 22px;
    font-weight: bold;
    color: #1A1A1A;
}
QPushButton#stopBtn:hover {
    background-color: #EF4444;
}
QLabel#statTitle {
    color: #A0A0A0;
    font-size: 12px;
}
QLabel#statValue {
    color: #F5F5F5;
    font-size: 20px;
    font-weight: bold;
}
QWidget#sidebar {
    background-color: #2D2D2D; 
    border-right: 1px solid #404040;
}
QPushButton#navButton {
    text-align: left;
    background-color: transparent;
    border: none;
    padding: 12px;
    color: #F5F5F5;
}
QPushButton#navButton:hover {
    background-color: #333333;
    border-radius: 6px;
}
"""
