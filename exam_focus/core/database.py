import sqlite3
import json
import logging
from datetime import datetime, date, timedelta
from typing import List, Dict, Optional, Any

class DatabaseManager:
    def __init__(self, db_path: str = "exam_focus.db"):
        self.db_path = db_path
        self._init_db()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        """Initialize the database schema."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Block Lists table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS block_lists (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                type TEXT NOT NULL, -- 'custom', 'preset', 'category'
                rules TEXT NOT NULL, -- JSON formatted list of domains/keywords
                enabled BOOLEAN DEFAULT 1,
                is_protected BOOLEAN DEFAULT 0
            )
        ''')
        
        # Schedules table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS schedules (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                start_time TEXT NOT NULL, -- HH:MM
                end_time TEXT NOT NULL, -- HH:MM
                days TEXT NOT NULL, -- JSON list of day indices (0=Mon, 6=Sun)
                mode TEXT NOT NULL, -- 'study', 'exam'
                active BOOLEAN DEFAULT 1
            )
        ''')
        
        # History table (for activity log)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                event_type TEXT NOT NULL, -- 'block', 'app_start', 'app_stop', 'auth_fail'
                details TEXT
            )
        ''')
        
        # Statistics table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS daily_stats (
                date TEXT PRIMARY KEY, -- YYYY-MM-DD
                focus_minutes INTEGER DEFAULT 0,
                distractions_blocked INTEGER DEFAULT 0
            )
        ''')
        
        # Sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                start_time DATETIME DEFAULT CURRENT_TIMESTAMP,
                end_time DATETIME,
                duration_minutes INTEGER
            )
        ''')

        # History table (for activity log) - Add session_id if possible, but for now we won't migrate schema complexly
        # We will just link by time or add session_id column if it doesn't exist?
        # Simpler: just ensure history exists. We'll filter by time range for the "dropdown" feature.
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                event_type TEXT NOT NULL, -- 'block', 'app_start', 'app_stop', 'auth_fail'
                details TEXT,
                session_id INTEGER
            )
        ''')
        
        # Check if session_id column exists in history (for migration)
        # Pragma table_info? Or just ignore for MVP.
        try:
            cursor.execute("ALTER TABLE history ADD COLUMN session_id INTEGER")
        except sqlite3.OperationalError:
            pass # Column likely exists
        
        conn.commit()
        conn.close()
        logging.info("Database initialized successfully.")

    # --- Block List Operations ---
    def get_all_block_lists(self) -> List[Dict[str, Any]]:
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM block_lists ORDER BY name")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def add_block_list(self, name: str, list_type: str, rules: List[str]):
        """Add a new block list."""
        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO block_lists (name, type, rules) VALUES (?, ?, ?)",
                (name, list_type, json.dumps(rules))
            )
            conn.commit()
        except sqlite3.IntegrityError:
            logging.warning(f"Block list '{name}' already exists.")
        finally:
            conn.close()

    def update_block_list(self, list_id: int, rules: List[str]):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE block_lists SET rules = ? WHERE id = ?", (json.dumps(rules), list_id))
        conn.commit()
        conn.close()

    def delete_block_list(self, list_id: int):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM block_lists WHERE id = ?", (list_id,))
        conn.commit()
        conn.close()

    def toggle_block_list(self, list_id: int, enabled: bool):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE block_lists SET enabled = ? WHERE id = ?", (enabled, list_id))
        conn.commit()
        conn.close()

    # --- Stats Operations ---
    def add_focus_time(self, minutes: int):
        today = date.today().isoformat()
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO daily_stats (date, focus_minutes) 
            VALUES (?, ?)
            ON CONFLICT(date) DO UPDATE SET focus_minutes = focus_minutes + ?
        ''', (today, minutes, minutes))
        conn.commit()
        conn.close()

    def record_blocked_attempt(self, domain: str, **kwargs):
        today = date.today().isoformat()
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO daily_stats (date, distractions_blocked) 
            VALUES (?, 1)
            ON CONFLICT(date) DO UPDATE SET distractions_blocked = distractions_blocked + 1
        ''', (today,))
        
        # Also log to history
        cursor.execute("INSERT INTO history (event_type, details, session_id) VALUES (?, ?, ?)", 
                       ("block", domain, kwargs.get('session_id')))
        
        conn.commit()
        conn.close()

    def get_today_stats(self) -> Dict[str, int]:
        today = date.today().isoformat()
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM daily_stats WHERE date = ?", (today,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return dict(row)
        return {"focus_minutes": 0, "distractions_blocked": 0}

    def get_weekly_stats(self) -> List[Dict[str, Any]]:
        end_date = date.today()
        start_date = end_date - timedelta(days=6)
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM daily_stats WHERE date >= ? AND date <= ? ORDER BY date",
            (start_date.isoformat(), end_date.isoformat())
        )
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    # --- Session Management ---
    def start_session(self) -> int:
        """Starts a new session and returns its ID."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO sessions (start_time) VALUES (CURRENT_TIMESTAMP)")
        session_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return session_id

    def end_session(self, session_id: int):
        """Ends a session and calculates duration."""
        if not session_id: return
        
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Calculate duration
        cursor.execute("SELECT start_time FROM sessions WHERE id = ?", (session_id,))
        row = cursor.fetchone()
        if row:
            start_str = row[0]
            # Parse SQLite timestamp (UTC usually)
            # Format: YYYY-MM-DD HH:MM:SS
            try:
                start_dt = datetime.strptime(start_str, "%Y-%m-%d %H:%M:%S")
                end_dt = datetime.utcnow() # Use UTC to match SQLite CURRENT_TIMESTAMP
                duration = int((end_dt - start_dt).total_seconds() / 60)
                
                cursor.execute(
                    "UPDATE sessions SET end_time = CURRENT_TIMESTAMP, duration_minutes = ? WHERE id = ?",
                    (duration, session_id)
                )
            except Exception as e:
                logging.error(f"Error updating session: {e}")
                
        conn.commit()
        conn.close()

    def get_recent_sessions(self, limit=20) -> List[Dict[str, Any]]:
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM sessions WHERE end_time IS NOT NULL ORDER BY start_time DESC LIMIT ?", (limit,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def get_session_blocks(self, session_id: int) -> List[str]:
        """Returns list of domains blocked during this session."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT details FROM history WHERE session_id = ? AND event_type = 'block'", (session_id,))
        rows = cursor.fetchall()
        conn.close()
        # blocked items might be duplicates, return unique
        return list(set([row[0] for row in rows]))

    # --- Analysis Operations ---
    def get_current_streak(self) -> int:
        """Calculate consecutive days with focus time > 0 ending today/yesterday."""
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Get all dates with activity in descending order
        cursor.execute("SELECT date FROM daily_stats WHERE focus_minutes > 0 ORDER BY date DESC")
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            return 0
            
        streak = 0
        today = date.today()
        # Allow streak to continue if we focused today OR yesterday (so missing today doesn't break it immediately until tomorrow)
        last_date_str = rows[0]['date']
        last_date = date.fromisoformat(last_date_str)
        
        if (today - last_date).days > 1:
            return 0 # Streak broken
            
        # Iterate backwards
        check_date = last_date
        date_set = {row['date'] for row in rows}
        
        while check_date.isoformat() in date_set:
            streak += 1
            check_date -= timedelta(days=1)
            
        return streak

    def get_top_blocked_domains(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Return top blocked domains by count."""
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        # Aggregate from history details where event = 'block'
        cursor.execute('''
            SELECT details as domain, COUNT(*) as count 
            FROM history 
            WHERE event_type = 'block' 
            GROUP BY details 
            ORDER BY count DESC 
            LIMIT ?
        ''', (limit,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
