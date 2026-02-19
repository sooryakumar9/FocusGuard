from setuptools import setup

APP = ['exam_focus/main.py']
DATA_FILES = []
# If you had resources, you'd add them here:
# DATA_FILES = [('resources', ['exam_focus/resources'])]

OPTIONS = {
    'argv_emulation': True,
    'packages': ['PyQt6', 'apscheduler', 'cryptography', 'keyring', 'python_hosts', 'sqlite3'],
    'includes': ['exam_focus.ui', 'exam_focus.core', 'exam_focus.utils'],
    'iconfile': 'exam_focus/resources/icons/app_icon.icns' if False else None, # Placeholder if icon exists
    'plist': {
        'CFBundleName': 'FocusGuard',
        'CFBundleDisplayName': 'FocusGuard',
        'CFBundleIdentifier': 'com.focusguard.app',
        'CFBundleVersion': '1.0.0',
        'NSRequiresAquaSystemAppearance': False,
        'NSHighResolutionCapable': True,
    }
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
