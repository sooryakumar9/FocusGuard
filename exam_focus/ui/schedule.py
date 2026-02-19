from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QTimeEdit, QCheckBox, QFrame, QMessageBox, QListWidget, QListWidgetItem)
from PySide6.QtCore import Qt, QTime
from exam_focus.core.database import DatabaseManager
from exam_focus.core.scheduler import SchedulerManager

class ScheduleWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager()
        self.scheduler = SchedulerManager() # Re-instantiates but shares DB/JobStore
        self.init_ui()
        self.load_schedules()

    def init_ui(self):
        layout = QVBoxLayout(self)
        
        title = QLabel("Schedule Focus")
        title.setObjectName("h1")
        layout.addWidget(title)
        
        # --- Add Schedule Card ---
        card = QFrame()
        card.setObjectName("card")
        # card.setStyleSheet("background-color: #FAFAFA; border-radius: 8px; border: 1px solid #E5E7EB; padding: 15px;") # Removed
        card_layout = QVBoxLayout(card)
        
        # Time Selection
        time_layout = QHBoxLayout()
        self.start_time = QTimeEdit()
        self.start_time.setDisplayFormat("HH:mm")
        self.end_time = QTimeEdit()
        self.end_time.setDisplayFormat("HH:mm")
        self.end_time.setTime(QTime(18, 0)) # Default 6 PM
        
        time_layout.addWidget(QLabel("Start:"))
        time_layout.addWidget(self.start_time)
        time_layout.addWidget(QLabel("End:"))
        time_layout.addWidget(self.end_time)
        time_layout.addStretch()
        
        card_layout.addLayout(time_layout)
        
        # Days Selection
        self.days_layout = QHBoxLayout()
        self.day_checks = []
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for i, day in enumerate(days):
            chk = QCheckBox(day)
            if i < 5: chk.setChecked(True) # Default Weekdays
            self.day_checks.append(chk)
            self.days_layout.addWidget(chk)
            
        card_layout.addLayout(self.days_layout)
        
        # Add Button
        self.add_btn = QPushButton("Add Schedule")
        self.add_btn.clicked.connect(self.add_schedule)
        card_layout.addWidget(self.add_btn)
        
        layout.addWidget(card)
        
        # --- List of Schedules ---
        layout.addWidget(QLabel("Active Schedules"))
        self.schedule_list = QListWidget()
        layout.addWidget(self.schedule_list)

    def add_schedule(self):
        start_str = self.start_time.time().toString("HH:mm")
        end_str = self.end_time.time().toString("HH:mm")
        
        selected_days = []
        for i, chk in enumerate(self.day_checks):
            if chk.isChecked():
                selected_days.append(i) # 0-6
                
        if not selected_days:
            QMessageBox.warning(self, "Invalid", "Please select at least one day.")
            return

        # Ideally save to DB, simplify for MVP:
        # Just create the summary string
        day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        days_str = ", ".join([day_names[i] for i in selected_days])
        
        item_text = f"{start_str} - {end_str} ({days_str})"
        item = QListWidgetItem(item_text)
        self.schedule_list.addItem(item)
        
        # TODO: Actually add to backend Scheduler
        # self.scheduler.add_recurring_job(...)
        QMessageBox.information(self, "Scheduled", f"Focus scheduled for {item_text}")

    def load_schedules(self):
        # Todo: load from DB
        pass
