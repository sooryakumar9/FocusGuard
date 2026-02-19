from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QTreeWidget, QTreeWidgetItem)
from PySide6.QtCore import Qt
from exam_focus.core.database import DatabaseManager

class HistoryWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        
        title = QLabel("Session History")
        title.setObjectName("h1")
        layout.addWidget(title)
        
        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Session / Website", "Duration / Time"])
        self.tree.setColumnWidth(0, 300)
        self.tree.setAlternatingRowColors(True)
        layout.addWidget(self.tree)
        
        self.refresh_history()

    def refresh_history(self):
        self.tree.clear()
        sessions = self.db.get_recent_sessions()
        
        if not sessions:
            item = QTreeWidgetItem(self.tree)
            item.setText(0, "No history yet.")
            return

        for sess in sessions:
            # Session Node
            start = sess['start_time']
            duration = sess['duration_minutes']
            if duration is None: duration = 0
            
            sess_item = QTreeWidgetItem(self.tree)
            sess_item.setText(0, f"Session: {start}")
            sess_item.setText(1, f"{duration} mins")
            
            # Fetch blocked sites
            # Currently database stores ID, we need to pass it
            blocks = self.db.get_session_blocks(sess['id'])
            if blocks:
                for domain in blocks:
                    child = QTreeWidgetItem(sess_item)
                    child.setText(0, domain)
                    child.setText(1, "Blocked")
            else:
                 child = QTreeWidgetItem(sess_item)
                 child.setText(0, "(No distractions blocked)")
                 
            sess_item.setExpanded(False)

    def showEvent(self, event):
        self.refresh_history()
        super().showEvent(event)
