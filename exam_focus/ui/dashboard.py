from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QFrame, QGridLayout, QGraphicsDropShadowEffect)
from PySide6.QtCore import Qt, QTimer, Signal, QRectF, QSize
from PySide6.QtGui import QFont, QColor, QPainter, QPen, QRadialGradient, QBrush
from exam_focus.ui.styles import LIGHT_STYLE, DARK_STYLE
import random

QUOTES = [
    "Focus is the key to all success.",
    "The secret of future is hidden in your daily routine.",
    "Don't watch the clock; do what it does. Keep going.",
    "Starve your distractions, feed your focus.",
    "Success is the sum of small efforts, repeated day in and day out.",
    "The only way to do great work is to love what you do.",
    "Discipline is doing what needs to be done, even if you don't want to do it."
]

class CircularProgress(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(250, 250)
        self.value = 0
        self.max_value = 60 # Seconds per minute loop for animation
        self.width = 250
        self.height = 250
        self.progress_width = 15
        self.progress_rounded_cap = True
        self.progress_color = QColor("#10B981")
        # self.text_color removed to use palette
        self.font_family = "Segoe UI"
        self.font_size = 30
        self.suffix = ""
        self.text = "00:00:00"

    def set_value(self, value):
        self.value = value
        self.repaint()

    def set_text(self, text):
        self.text = text
        self.repaint()
        
    def paintEvent(self, event):
        width = self.width - self.progress_width
        height = self.height - self.progress_width
        margin = self.progress_width / 2
        value = (self.value / self.max_value) * 360
        
        painter = QPainter()
        painter.begin(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        rect = QRectF(margin, margin, width, height)
        
        # Background Circle
        pen = QPen()
        pen.setColor(QColor("#E5E7EB"))
        pen.setWidth(self.progress_width)
        pen.setCapStyle(Qt.RoundCap)
        painter.setPen(pen)
        painter.drawArc(rect, 0, 360 * 16)
        
        # Progress Arc
        pen.setColor(self.progress_color)
        pen.setWidth(self.progress_width)
        pen.setCapStyle(Qt.RoundCap)
        painter.setPen(pen)
        painter.drawArc(rect, 90 * 16, -value * 16)
        
        # Text
        pen.setColor(self.palette().color(self.foregroundRole()))
        painter.setPen(pen)
        font = QFont(self.font_family, self.font_size)
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(rect, Qt.AlignCenter, self.text)
        
        painter.end()

class Dashboard(QWidget):
    toggle_blocking_signal = Signal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.blocking_active = False
        self.init_ui()
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_timer)
        self.seconds_elapsed = 0

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        
        # --- Header ---
        header_layout = QHBoxLayout()
        title = QLabel("Dashboard")
        title.setObjectName("h1")
        header_layout.addWidget(title)
        
        # Quote
        self.quote_lbl = QLabel(f'"{random.choice(QUOTES)}"')
        self.quote_lbl.setObjectName("subtitle")
        self.quote_lbl.setWordWrap(True)
        self.quote_lbl.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        header_layout.addWidget(self.quote_lbl)
        
        layout.addLayout(header_layout)

        # --- Main Focus Area ---
        focus_frame = QFrame()
        focus_frame.setObjectName("card")
        focus_layout = QVBoxLayout(focus_frame)
        focus_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Circular Timer
        self.progress = CircularProgress()
        focus_layout.addWidget(self.progress)
        
        focus_layout.addSpacing(20)
        
        # Start Button
        self.toggle_btn = QPushButton("START FOCUS")
        self.toggle_btn.setFixedSize(240, 60)
        self.toggle_btn.setObjectName("startBtn")
        self.toggle_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        
        # Drop Shadow for Button
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 50))
        shadow.setOffset(0, 4)
        self.toggle_btn.setGraphicsEffect(shadow)
        
        self.toggle_btn.clicked.connect(self.on_toggle_clicked)
        focus_layout.addWidget(self.toggle_btn)
        
        layout.addWidget(focus_frame)

        # --- Stats Grid ---
        stats_layout = QGridLayout()
        
        self.stat_blocked = self.create_stat_card("Blocked Today", "0")
        self.stat_focus = self.create_stat_card("Focus Time", "0m")
        self.stat_streak = self.create_stat_card("Current Streak", "0 Days")
        
        stats_layout.addWidget(self.stat_blocked, 0, 0)
        stats_layout.addWidget(self.stat_focus, 0, 1)
        stats_layout.addWidget(self.stat_streak, 0, 2)
        
        layout.addLayout(stats_layout)
        layout.addStretch()
        
        self.refresh_stats()

    def create_stat_card(self, title, initial_value):
        card = QFrame()
        card.setObjectName("card")
        l = QVBoxLayout(card)
        
        t = QLabel(title)
        t.setObjectName("statTitle")
        
        v = QLabel(initial_value)
        v.setObjectName("statValue")
        v.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        l.addWidget(t)
        l.addWidget(v)
        
        # Store ref
        # title "Blocked Today" -> lbl_blocked
        key = title.split()[0].lower() # blocked, focus, current
        if key == "current": key = "streak"
        setattr(self, f"lbl_{key}", v)
        
        return card

    def refresh_stats(self):
        from exam_focus.core.database import DatabaseManager
        db = DatabaseManager()
        stats = db.get_today_stats()
        
        # Blocked
        if hasattr(self, 'lbl_blocked'):
             self.lbl_blocked.setText(str(stats.get('distractions_blocked', 0)))
             
        # Focus Time
        if hasattr(self, 'lbl_focus'):
             mins = stats.get('focus_minutes', 0)
             if mins < 60:
                 self.lbl_focus.setText(f"{mins}m")
             else:
                 h = mins // 60
                 m = mins % 60
                 self.lbl_focus.setText(f"{h}h {m}m")
        
        # Streak
        if hasattr(self, 'lbl_streak'):
             streak = db.get_current_streak()
             self.lbl_streak.setText(f"{streak} Days")

    def on_toggle_clicked(self):
        if self.blocking_active:
             self.toggle_blocking_signal.emit(False)
        else:
             self.toggle_blocking_signal.emit(True)

    def set_blocking_state(self, active: bool):
        self.blocking_active = active
        if active:
            self.toggle_btn.setText("STOP SESSION")
            self.toggle_btn.setObjectName("stopBtn")
            self.toggle_btn.style().unpolish(self.toggle_btn)
            self.toggle_btn.style().polish(self.toggle_btn)
            
            self.timer.start(1000)
            self.progress.set_text("Focusing...")
        else:
            self.toggle_btn.setText("START FOCUS")
            self.toggle_btn.setObjectName("startBtn")
            self.toggle_btn.style().unpolish(self.toggle_btn)
            self.toggle_btn.style().polish(self.toggle_btn)

            self.timer.stop()
            self.seconds_elapsed = 0
            self.progress.set_value(0)
            self.progress.set_text("00:00:00")

    def update_timer(self):
        self.seconds_elapsed += 1
        m, s = divmod(self.seconds_elapsed, 60)
        h, m = divmod(m, 60)
        
        # Update text
        self.progress.set_text(f"{h:02d}:{m:02d}:{s:02d}")
        
        # Animate circle (1 full circle per minute for visual effect)
        self.progress.set_value(s)
