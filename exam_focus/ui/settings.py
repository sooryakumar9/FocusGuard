from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QCheckBox, 
                             QPushButton, QFrame, QMessageBox, QLineEdit, QComboBox)
from exam_focus.core.security import SecurityManager

class SettingsWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.security = SecurityManager()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        
        title = QLabel("Settings")
        title.setObjectName("h1")
        layout.addWidget(title)

        # --- Theme Section ---
        theme_frame = QFrame()
        theme_frame.setObjectName("card")
        theme_layout = QHBoxLayout(theme_frame)
        
        theme_layout.addWidget(QLabel("Appearance:"))
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["System", "Light", "Dark"])
        self.theme_combo.currentTextChanged.connect(self.change_theme)
        theme_layout.addWidget(self.theme_combo)
        theme_layout.addStretch()
        
        layout.addWidget(theme_frame)
        layout.addSpacing(10)
        
        # --- Security Section ---
        sec_frame = QFrame()
        sec_frame.setObjectName("card")
        sec_layout = QVBoxLayout(sec_frame)
        
        sec_title = QLabel("Security")
        sec_title.setObjectName("h2")
        sec_layout.addWidget(sec_title)
        
        self.status_lbl = QLabel()
        self.update_status_label()
        sec_layout.addWidget(self.status_lbl)
        
        self.set_pass_btn = QPushButton("Set/Change Master Password")
        self.set_pass_btn.clicked.connect(self.change_password)
        sec_layout.addWidget(self.set_pass_btn)
        
        layout.addWidget(sec_frame)
        layout.addStretch()

    def update_status_label(self):
        if self.security.is_password_set():
            self.status_lbl.setText("Status: <span style='color:#10B981'>Password Protected</span>")
        else:
            self.status_lbl.setText("Status: <span style='color:#EF4444'>Unprotected</span>")

    def change_theme(self, text):
        from PySide6.QtWidgets import QApplication
        from exam_focus.ui.styles import LIGHT_STYLE, DARK_STYLE
        
        app = QApplication.instance()
        if text == "Dark":
            app.setStyleSheet(DARK_STYLE)
        elif text == "Light":
            app.setStyleSheet(LIGHT_STYLE)
        else:
            # System - simplified to Light for now or could detail detect
            app.setStyleSheet(LIGHT_STYLE)

    def change_password(self):
        # In a real app, use QInputDialog or a custom dialog
        # Here we just show a placeholder
        from PySide6.QtWidgets import QInputDialog
        text, ok = QInputDialog.getText(self, "Set Password", "Enter new Master Password:", QLineEdit.EchoMode.Password)
        if ok and text:
            if self.security.set_password(text):
                QMessageBox.information(self, "Success", "Password updated successfully.")
                self.update_status_label()
            else:
                QMessageBox.critical(self, "Error", "Failed to save password.")
