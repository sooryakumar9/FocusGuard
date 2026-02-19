import sys
import os

# Add the current directory to sys.path so we can import the module
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

from exam_focus.core.service import run, BlockingLogic

if __name__ == "__main__":
    print("Starting FocusGuard Privileged Service...")
    
    # Check for Admin/Root
    is_admin = False
    try:
        is_admin = os.getuid() == 0
    except AttributeError:
        import ctypes
        is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
        
    if not is_admin:
        print("ERROR: This service must be run as Administrator/Root.")
        if os.name == 'nt':
            print("Please right-click and 'Run as Administrator'.")
        else:
            print("Please run with sudo.")
        input("Press Enter to exit...")
        sys.exit(1)
        
    try:
        BlockingLogic.create_backup()
        run()
    except KeyboardInterrupt:
        print("\nService stopped.")
