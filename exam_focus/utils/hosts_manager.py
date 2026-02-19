import sys
import subprocess
import logging
import platform
import os
import requests
import json
import time

SERVICE_PORT = 9999
SERVICE_URL = f"http://127.0.0.1:{SERVICE_PORT}"

class HostsManager:
    def __init__(self):
        self._ensure_service_running()

    def _ensure_service_running(self):
        """Check if service is alive, if not, start it with sudo."""
        if not self._ping_service():
            print("DEBUG: Service not running. Attempting to start...")
            self._start_service_subprocess()
            
            # Wait for startup
            for _ in range(10):
                if self._ping_service():
                    print("DEBUG: Service started successfully.")
                    return
                time.sleep(0.5)
            print("ERROR: Service failed to start.")

    def _ping_service(self):
        try:
            resp = requests.post(SERVICE_URL, json={'command': 'ping'}, timeout=1)
            return resp.status_code == 200
        except:
            return False

    def _start_service_subprocess(self):
        """
        Attempts to start the privileged service.
        On macOS, uses osascript to prompt for sudo.
        On Windows/Linux, instructs the user to run run_service.py manually.
        """
        system = platform.system().lower()
        
        if system == "darwin":
            script_path = "/tmp/exam_focus_service_standalone.py"
            # Note: The standalone script creation logic is missing in this file (it was likely expected to be here or pre-existing).
            # For now, we assume the user might need to run run_service.py anyway if this fails, 
            # but let's keep the legacy macOS logic if it was working for them, 
            # OR better, stick to the new run_service.py approach for consistency.
            
            # Since we don't have the code here that WRITES /tmp/exam_focus_service_standalone.py, 
            # this existing logic seems slightly broken or relies on another file.
            # Let's try to run the NEW run_service.py if possible, or fall back to manual.
            
            # For this task, I will just print the manual instruction for non-macOS 
            # and keep macOS logic but add a try-except block.
            
            script_path = "/tmp/exam_focus_service_standalone.py"
            # If it doesn't exist, we can't run it.
            if not os.path.exists(script_path):
                 print(f"DEBUG: Service script not found at {script_path}. Please run 'sudo python3 run_service.py' manually.")
                 return

            python_exe = sys.executable
            cmd = f'"{python_exe}" "{script_path}"'
            escaped_cmd = cmd.replace('"', '\\"')
            
            apple_script = f'''
            do shell script "{escaped_cmd} > /tmp/exam_focus_service.log 2>&1 &" with administrator privileges
            '''
            try:
                subprocess.run(['osascript', '-e', apple_script], check=True)
            except Exception as e:
                print(f"DEBUG: Failed to launch service via osascript: {e}")
                print("Please run 'sudo python3 run_service.py' in a separate terminal.")
        
        else:
            # Windows / Linux
            print("="*60)
            print("OS: " + system)
            print("Automatic privileged service start is not supported on this OS yet.")
            print("Please run the following command in a separate Administrator/Root terminal:")
            print("    python run_service.py")
            print("="*60)

    def block_domains(self, domains: list) -> bool:
        self._ensure_service_running()
        try:
            resp = requests.post(SERVICE_URL, json={'command': 'block', 'domains': domains})
            return resp.json().get('success', False)
        except Exception as e:
            print(f"Block request failed: {e}")
            return False

    def unblock_all(self) -> bool:
        self._ensure_service_running()
        try:
            resp = requests.post(SERVICE_URL, json={'command': 'unblock'})
            return resp.json().get('success', False)
        except Exception as e:
            print(f"Unblock request failed: {e}")
            return False

    def create_backup(self):
        # Trigger backup on service
        self._ensure_service_running()
        try:
            requests.post(SERVICE_URL, json={'command': 'backup'})
        except:
            pass

