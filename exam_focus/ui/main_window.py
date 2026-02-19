import sys
import time
from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QListWidget, QStackedWidget, QMessageBox, QLabel)
from PySide6.QtCore import Qt
from exam_focus.ui.styles import LIGHT_STYLE, DARK_STYLE
# Import sub-views
from exam_focus.ui.dashboard import Dashboard
from exam_focus.ui.blocklist import BlockListWidget
from exam_focus.ui.settings import SettingsWidget
from exam_focus.ui.schedule import ScheduleWidget
from exam_focus.ui.statistics import StatsWidget
from exam_focus.ui.history import HistoryWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("FocusGuard")
        self.resize(1000, 700)
        
        # Style is now managed globally by QApplication (see main.py and settings.py)
        
        self.init_ui()
        
    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # --- Sidebar ---
        sidebar = QWidget()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(250)
        # sidebar.setStyleSheet("background-color: #F8F8F8; border-right: 1px solid #E5E7EB;") # Moved to Styles
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 20, 20, 20)
        sidebar_layout.setSpacing(10)
        
        # App Title in Sidebar
        app_title = QLabel("FocusGuard")
        app_title.setObjectName("h1")
        sidebar_layout.addWidget(app_title)
        sidebar_layout.addSpacing(20)
        
        # Navigation Buttons
        self.nav_dashboard = self.create_nav_btn("Dashboard")
        self.nav_blocklists = self.create_nav_btn("Block Lists")
        self.nav_schedule = self.create_nav_btn("Schedule")
        self.nav_stats = self.create_nav_btn("Statistics")
        self.nav_history = self.create_nav_btn("History")
        self.nav_settings = self.create_nav_btn("Settings")
        
        sidebar_layout.addWidget(self.nav_dashboard)
        sidebar_layout.addWidget(self.nav_blocklists)
        sidebar_layout.addWidget(self.nav_schedule)
        sidebar_layout.addWidget(self.nav_stats)
        sidebar_layout.addWidget(self.nav_history)
        sidebar_layout.addStretch()
        sidebar_layout.addWidget(self.nav_settings)
        
        # --- Main Content Area ---
        self.content_area = QStackedWidget()
        self.content_area.setContentsMargins(40, 40, 40, 40)
        
        # Instantiate Views
        self.dashboard_view = Dashboard()
        self.dashboard_view.toggle_blocking_signal.connect(self.handle_blocking_toggle)
        
        self.blocklist_view = BlockListWidget()
        self.schedule_view = ScheduleWidget()
        self.stats_view = StatsWidget()
        self.history_view = HistoryWidget()
        self.settings_view = SettingsWidget()
        
        self.content_area.addWidget(self.dashboard_view)
        self.content_area.addWidget(self.blocklist_view)
        self.content_area.addWidget(self.schedule_view)
        self.content_area.addWidget(self.stats_view)
        self.content_area.addWidget(self.history_view)
        self.content_area.addWidget(self.settings_view)
        
        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.content_area)
        
        # Connect Nav
        self.nav_dashboard.clicked.connect(lambda: self.content_area.setCurrentIndex(0))
        self.nav_blocklists.clicked.connect(lambda: self.content_area.setCurrentIndex(1))
        self.nav_schedule.clicked.connect(lambda: self.content_area.setCurrentIndex(2))
        self.nav_stats.clicked.connect(lambda: self.content_area.setCurrentIndex(3))
        self.nav_history.clicked.connect(lambda: self.content_area.setCurrentIndex(4))
        self.nav_settings.clicked.connect(lambda: self.content_area.setCurrentIndex(5))

        # Helper Managers
        from exam_focus.core.database import DatabaseManager
        from exam_focus.utils.hosts_manager import HostsManager
        from exam_focus.core.security import SecurityManager
        import json
        
        self.db = DatabaseManager()
        self.hosts = HostsManager()
        self.security = SecurityManager()

    def create_nav_btn(self, text):
        btn = QPushButton(text)
        btn.setObjectName("navButton")
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        return btn

    def handle_blocking_toggle(self, should_start):
        print(f"DEBUG: handle_blocking_toggle called with {should_start}")
        if should_start:
            # 1. Gather all domains from enabled block lists
            lists = self.db.get_all_block_lists()
            domains_to_block = []
            
            for item in lists:
                if item['enabled']:
                    try:
                        import json
                        rules = json.loads(item['rules'])
                        domains_to_block.extend(rules)
                    except Exception as e:
                        print(f"Error parsing rules for {item['name']}: {e}")
            
            print(f"DEBUG: Domains to block: {domains_to_block}")
            if not domains_to_block:
                QMessageBox.information(self, "No Rules", "No block lists are enabled or empty rules. Please add sites to block.")
                # Even if no rules, if we started, we should probably stop the UI from toggling.
                # But here we just return, meaning UI stays 'Study Mode Inactive'
                return

            # 2. Execute Block
            success = self.hosts.block_domains(domains_to_block)
            print(f"DEBUG: block_domains result: {success}")
            if success:
                # START SESSION
                self.current_session_id = self.db.start_session()
                self.session_start_time = time.time() # Track for immediate UI update?
                
                # Log blocked items to this session for history visibility
                for domain in domains_to_block:
                    self.db.record_blocked_attempt(domain, session_id=self.current_session_id)
                
                self.dashboard_view.set_blocking_state(True)
                self.nav_blocklists.setEnabled(False) # Prevent editing while active
                self.nav_settings.setEnabled(False) 
            else:
                 QMessageBox.critical(self, "Error", "Failed to enable blocking. Admin privileges are required.")

        else:
            # STOP Request
            print("DEBUG: Stop request received.")
            # 1. Check Password
            if self.security.is_password_set():
                from PySide6.QtWidgets import QInputDialog, QLineEdit
                pwd, ok = QInputDialog.getText(self, "Unlock", "Enter Master Password to stop:", QLineEdit.EchoMode.Password)
                if not ok:
                    print("DEBUG: Password dialog cancelled.")
                    return
                if not self.security.verify_password(pwd):
                    QMessageBox.warning(self, "Wrong Password", "Incorrect password.")
                    return

            # 2. Unblock
            success = self.hosts.unblock_all()
            print(f"DEBUG: unblock_all result: {success}")
            
            # If unblock fails, we still might want to reset the UI if it's just a system error
            # but warn the user.
            if success:
                # END SESSION
                if hasattr(self, 'current_session_id'):
                    self.db.end_session(self.current_session_id)
                    
                    # Calculate duration for Daily Stats
                    if hasattr(self, 'dashboard_view'):
                         duration_sec = self.dashboard_view.seconds_elapsed
                         minutes = int(duration_sec / 60)
                         if minutes > 0:
                             self.db.add_focus_time(minutes)
                
                self.dashboard_view.set_blocking_state(False)
                self.dashboard_view.refresh_stats() # Update "Focus Time" on dashboard
                
                self.nav_blocklists.setEnabled(True)
                self.nav_settings.setEnabled(True)
                
                # Refresh history if visible
                if hasattr(self, 'history_view'):
                    self.history_view.refresh_history()
            else:
                 # Fallback: force update for now to let user retry or see state, but warn.
                 # Actually, if sudo fails, we are stuck.
                 QMessageBox.critical(self, "Error", "Failed to disable blocking. Check system logs.")
                 # Force UI reset for debugging purposes if user insists? 
                 # Maybe allow them to escape if they really can't unblock.

