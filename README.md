# FocusGuard

**FocusGuard** is a robust distraction-blocking application designed to help students and professionals maintain deep focus. By modifying the system host files, it acts as a "hard" blocker that cannot be easily bypassed during a session.

Built with **Python** and **PySide6** (Qt).

---

## Features

-   **Hard Blocking**: Blocks unwanted websites at the system level (`/etc/hosts` or `C:\Windows\System32\drivers\etc\hosts`).
-   **Security**: Optional Master Password to prevent stopping a session early.
-   **Clean UI**: Minimalist "No Blue" interface to reduce eye strain.
-   **Analytics**: Track your focus time and history locally.

---

## Installation

### Prerequisites

-   **Python 3.10+** installed.
-   **Administrator/Root Access**: Required to modify system host files.

### 1. Clone the Repository

```bash
git clone https://github.com/soorykumar9/FocusGuard.git
cd FocusGuard
```

### 2. Install Dependencies

It is recommended to use a virtual environment.

```bash
# Create venv
python -m venv venv

# Activate venv
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

---

## Running the Application

FocusGuard requires two components: the **UI** (User Interface) and the **Privileged Service** (runs as Admin/Root to modify hosts).

### Option A: Automatic (macOS Only)
On macOS, running the main app will attempt to ask for sudo permissions automatically.

```bash
python -m exam_focus.main
```

### Option B: Manual Service (Recommended for Windows/Linux)

Since the app needs to edit system files, it's reliable to run the service manually in a separate terminal with elevated privileges.

**Step 1: Start the Service**

*   **Windows**: Open Command Prompt **as Administrator**.
*   **Linux/macOS**: Open Terminal.

```bash
# Windows (Admin CMD)
python run_service.py

# Linux / macOS
sudo python3 run_service.py
```

*Keep this terminal open.*

**Step 2: Start the UI**

Open a new terminal (normal user permissions) and run:

```bash
python -m exam_focus.main
```

---

## Usage Guide

1.  **Block Lists**: Navigate to the "Block Lists" tab. Add domains you want to block (e.g., `twitter.com`, `instagram.com`).
2.  **Dashboard**: Go to the Dashboard and click **START FOCUS**.
    *   If the service is running, the websites will be instantly blocked on your computer.
    *   Try opening a blocked site in your browser; it should fail to load.
3.  **Stop Focus**: Click **STOP** (or **GIVE UP**) to unblock.
    *   If you set a Master Password in **Settings**, you must enter it to stop.

---

## Troubleshooting

### "Service not running"
-   Ensure you ran `run_service.py` with **Administrator/Sudo** privileges.
-   Check if port **9999** is available.

### "Websites are not blocked"
-   **Browser Cache**: Browsers modify DNS caching.
    -   **Chrome**: Go to `chrome://net-internals/#dns` and click "Clear host cache".
    -   **Firefox**: usage dependent.
    -   **General**: Restart your browser.
-   **HTTPS**: Some browsers use "DNS over HTTPS" (DoH). You may need to disable this in browser settings if hosts file blocking is bypassed.

### "Dll load failed" (Windows)
-   Ensure you installed `PySide6` correctly. Try `pip install --force-reinstall PySide6`.

---

## License

Personal & Educational Use.
