import sys
from PySide6.QtWidgets import QApplication
from exam_focus.ui.main_window import MainWindow
from exam_focus.core.database import DatabaseManager
from exam_focus.utils.hosts_manager import HostsManager

def main():
    # Initialize Core Components
    db = DatabaseManager()
    hosts = HostsManager()
    
    # Ensure hosts backup exists
    hosts.create_backup()

    # Initialize App
    app = QApplication(sys.argv)
    
    # Set App Info
    app.setApplicationName("FocusGuard")
    app.setOrganizationName("FocusGuardTeam")
    app.setOrganizationDomain("focusguard.app")

    # Set Default Global Style
    from exam_focus.ui.styles import LIGHT_STYLE
    app.setStyleSheet(LIGHT_STYLE)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
