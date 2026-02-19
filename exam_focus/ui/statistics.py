from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QTabWidget)
from PySide6.QtCore import Qt
import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from exam_focus.core.database import DatabaseManager

class StatsWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        
        title = QLabel("Focus Statistics")
        title.setObjectName("h1")
        layout.addWidget(title)
        
        # Tabs for different charts
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        
        # --- Tab 1: Weekly Focus (Bar Chart) ---
        self.tab_focus = QWidget()
        self.init_focus_tab()
        self.tabs.addTab(self.tab_focus, "Weekly Focus")
        
        # --- Tab 2: Distractions (Pie Chart) ---
        self.tab_distractions = QWidget()
        self.init_distractions_tab()
        self.tabs.addTab(self.tab_distractions, "Top Distractions")
        
        # Refresh data when showing
        self.refresh_charts()

    def init_focus_tab(self):
        layout = QVBoxLayout(self.tab_focus)
        
        self.focus_canvas = FigureCanvasQTAgg(Figure(figsize=(5, 4), dpi=100))
        self.focus_canvas.figure.subplots_adjust(bottom=0.20, left=0.15, right=0.95, top=0.90)
        self.focus_ax = self.focus_canvas.figure.add_subplot(111)
        
        layout.addWidget(self.focus_canvas)

    def init_distractions_tab(self):
        layout = QVBoxLayout(self.tab_distractions)
        
        self.dist_canvas = FigureCanvasQTAgg(Figure(figsize=(5, 4), dpi=100))
        self.dist_canvas.figure.subplots_adjust(bottom=0.1, left=0.1, right=0.9, top=0.9)
        self.dist_ax = self.dist_canvas.figure.add_subplot(111)
        
        layout.addWidget(self.dist_canvas)

    def refresh_charts(self):
        self.plot_focus_chart()
        self.plot_distractions_chart()

    def plot_focus_chart(self):
        self.focus_ax.clear()
        
        stats = self.db.get_weekly_stats()
        dates = [s['date'][5:] for s in stats] # MM-DD
        minutes = [s['focus_minutes'] for s in stats]
        
        if not dates:
            dates = ["No Data"]
            minutes = [0]
            
        bars = self.focus_ax.bar(dates, minutes, color='#10B981')
        self.focus_ax.set_ylabel('Minutes')
        self.focus_ax.set_title('Focus Time (Last 7 Days)')
        
        # Style tweaks
        self.focus_ax.spines['top'].set_visible(False)
        self.focus_ax.spines['right'].set_visible(False)
        
        self.focus_canvas.draw()

    def plot_distractions_chart(self):
        self.dist_ax.clear()
        
        data = self.db.get_top_blocked_domains(limit=5)
        
        if not data:
            self.dist_ax.text(0.5, 0.5, "No Blocks Recorded", 
                              horizontalalignment='center', verticalalignment='center')
        else:
            labels = [d['domain'] for d in data]
            counts = [d['count'] for d in data]
            # Colors: Green shades
            colors = ['#10B981', '#34D399', '#6EE7B7', '#A7F3D0', '#D1FAE5']
            
            self.dist_ax.pie(counts, labels=labels, autopct='%1.1f%%', 
                             startangle=90, colors=colors[:len(counts)])
            self.dist_ax.axis('equal') 
            
        self.dist_ax.set_title('Top Blocked Sites')
        self.dist_canvas.draw()

    def showEvent(self, event):
        self.refresh_charts()
        super().showEvent(event)
