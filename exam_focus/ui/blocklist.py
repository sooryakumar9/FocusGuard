from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QTableWidget, QTableWidgetItem, QHeaderView, 
                             QLineEdit, QCheckBox, QMessageBox, QFrame)
from PySide6.QtCore import Qt
from exam_focus.core.database import DatabaseManager
from exam_focus.utils.validators import validate_domain, sanitize_domain
import json

class BlockListWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager()
        self.init_ui()
        self.load_data()

    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Block List Management")
        title.setObjectName("h1")
        layout.addWidget(title)
        
        # --- Add New Block List Section ---
        add_frame = QFrame()
        add_frame.setObjectName("card")
        # add_frame.setStyleSheet("background-color: #FAFAFA; border-radius: 8px; border: 1px solid #E5E7EB; padding: 10px;") # Removed
        add_layout = QHBoxLayout(add_frame)
        
        self.input_url = QLineEdit()
        self.input_url.setPlaceholderText("Enter domain (e.g., facebook.com)")
        self.input_url.setMinimumHeight(40)
        
        self.add_btn = QPushButton("Block Site")
        self.add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_btn.setMinimumHeight(40)
        self.add_btn.setStyleSheet("""
            QPushButton {
                background-color: #10B981;
                color: white;
                font-weight: bold;
                padding: 0 20px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #059669;
            }
        """)
        self.add_btn.clicked.connect(self.add_entry)
        
        add_layout.addWidget(self.input_url)
        add_layout.addWidget(self.add_btn)
        
        layout.addWidget(add_frame)
        
        # --- Table ---
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Enabled", "Domain/List Name", "Actions"])
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.table)
        
        # --- Pre-configured Categories (Hardcoded for now) ---
        # In a full app, these would come from a 'presets' json
        
    def load_data(self):
        self.table.setRowCount(0)
        lists = self.db.get_all_block_lists()
        
        for row_idx, item in enumerate(lists):
            self.table.insertRow(row_idx)
            
            # Checkbox
            chk = QCheckBox()
            chk.setChecked(bool(item['enabled']))
            chk.stateChanged.connect(lambda state, i=item['id']: self.toggle_list(i, state))
            cell_widget = QWidget()
            chk_layout = QHBoxLayout(cell_widget)
            chk_layout.addWidget(chk)
            chk_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            chk_layout.setContentsMargins(0,0,0,0)
            self.table.setCellWidget(row_idx, 0, cell_widget)
            
            # Name
            name_item = QTableWidgetItem(item['name'])
            # Tooltip showing rules
            try:
                rules = json.loads(item['rules'])
                name_item.setToolTip(", ".join(rules))
            except:
                pass
            self.table.setItem(row_idx, 1, name_item)
            
            # Actions
            del_btn = QPushButton("Delete")
            del_btn.setObjectName("dangerButton")
            del_btn.setFixedSize(100, 35) # Increased size
            del_btn.clicked.connect(lambda checked, i=item['id']: self.delete_list(i))
            
            cell_action = QWidget()
            act_layout = QHBoxLayout(cell_action)
            act_layout.addWidget(del_btn)
            act_layout.setContentsMargins(0,0,0,0)
            self.table.setCellWidget(row_idx, 2, cell_action)

    def add_entry(self):
        raw_domain = self.input_url.text()
        domain = sanitize_domain(raw_domain)
        
        if not validate_domain(domain):
            QMessageBox.warning(self, "Invalid Domain", "Please enter a valid domain (e.g., example.com)")
            return
            
        # For MVP, we treat each domain as a separate 'list' or we could add to a 'Custom' list.
        # Let's create a single entry list for simplicity for now.
        
        self.db.add_block_list(name=domain, list_type="custom", rules=[domain])
        self.input_url.clear()
        self.load_data()

    def toggle_list(self, list_id, state):
        enabled = (state == 2) # 2 is Checked
        self.db.toggle_block_list(list_id, enabled)

    def delete_list(self, list_id):
        confirm = QMessageBox.question(self, "Confirm Delete", "Are you sure you want to unblock this site?",
                                       QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if confirm == QMessageBox.StandardButton.Yes:
            self.db.delete_block_list(list_id)
            self.load_data()
