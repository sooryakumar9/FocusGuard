import sys
import os
import json
import logging
import platform
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from python_hosts import Hosts, HostsEntry

# Configure Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

PORT = 9999
HOST = '127.0.0.1'

class BlockingLogic:
    """Core logic moved from HostsManager"""
    @staticmethod
    def _flush_dns():
        system = platform.system().lower()
        try:
            if system == "darwin":
                import subprocess
                subprocess.run(['dscacheutil', '-flushcache'], check=False)
                subprocess.run(['killall', '-HUP', 'mDNSResponder'], check=False)
            elif system == "windows":
                subprocess.run(['ipconfig', '/flushdns'], check=False)
            elif system == "linux":
                # unexpected, but try systemd-resolve or resolvectl if available
                try:
                    subprocess.run(['resolvectl', 'flush-caches'], check=False)
                except:
                    subprocess.run(['systemd-resolve', '--flush-caches'], check=False)
            
            logging.info(f"DNS Cache flushed for {system}.")
        except Exception as e:
            logging.error(f"DNS Flush failed: {e}")

    @staticmethod
    def block_domains(domains):
        logging.info(f"Blocking domains: {domains}")
        if not domains:
             return True
        
        try:
            hosts = Hosts()
            new_entries = []
            for domain in domains:
                new_entries.append(HostsEntry(entry_type='ipv4', address='127.0.0.1', names=[domain]))
                if not domain.startswith("www."):
                     new_entries.append(HostsEntry(entry_type='ipv4', address='127.0.0.1', names=[f"www.{domain}"]))
            
            hosts.add(new_entries)
            hosts.write() # Write directly to /etc/hosts (we are root)
            BlockingLogic._flush_dns()
            return True
        except Exception as e:
            logging.error(f"Error blocking: {e}")
            return False

    @staticmethod
    def unblock_all():
        logging.info("Unblocking all.")
        clean_hosts_path = os.path.expanduser("~/.exam_focus_hosts.clean")
        # Note: ~ will resolve to /var/root if running as sudo, or original user?
        # Better to pass the user path or store backup in a global place.
        # For simplicity, we assume we created the backup at /tmp/hosts.clean or similar shared place
        # OR we just rely on python-hosts to remove entries.
        
        # Let's fix the backup path issue. 
        # When running as strict root, ~ is /var/root.
        # We should use a fixed path or logic to remove WHAT WE ADDED.
        
        # Strategy: Use python-hosts to check for 127.0.0.1 entries and remove them?
        # Too risky.
        
        # Let's use a fixed backup path that is readable/writable.
        backup_path = "/tmp/exam_focus_hosts.clean"
        
        if os.path.exists(backup_path):
            try:
                import shutil
                shutil.copy2(backup_path, "/etc/hosts")
                BlockingLogic._flush_dns()
                return True
            except Exception as e:
                logging.error(f"Restore failed: {e}")
                return False
        else:
             logging.error("No backup found at " + backup_path)
             return False

    @staticmethod
    def create_backup():
        backup_path = "/tmp/exam_focus_hosts.clean"
        if not os.path.exists(backup_path):
            try:
                import shutil
                shutil.copy2("/etc/hosts", backup_path)
                logging.info(f"Backup created at {backup_path}")
            except Exception as e:
                logging.error(f"Backup failed: {e}")

class RequestHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            data = json.loads(post_data.decode('utf-8'))
            command = data.get('command')
            
            success = False
            if command == 'ping':
                success = True
            elif command == 'backup':
                BlockingLogic.create_backup()
                success = True
            elif command == 'block':
                domains = data.get('domains', [])
                success = BlockingLogic.block_domains(domains)
            elif command == 'unblock':
                success = BlockingLogic.unblock_all()
            
            self.send_response(200 if success else 500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'success': success}).encode('utf-8'))
            
        except Exception as e:
            logging.error(f"Request error: {e}")
            self.send_response(500)
            self.end_headers()

def run():
    server = HTTPServer((HOST, PORT), RequestHandler)
    logging.info(f"Starting Privileged Service on {HOST}:{PORT}")
    server.serve_forever()

if __name__ == '__main__':
    # Ensure we are root/admin
    is_admin = False
    try:
        is_admin = os.getuid() == 0
    except AttributeError:
        import ctypes
        is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0

    if not is_admin:
        print("Must be run as root/admin.")
        sys.exit(1)
        
    # Auto-create backup on start
    BlockingLogic.create_backup()
    run()
