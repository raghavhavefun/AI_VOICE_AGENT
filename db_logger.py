import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calls_log.db")

def init_db():
    """Initialize the SQLite database and create tables if they do not exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create calls table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS calls (
        room_name TEXT PRIMARY KEY,
        phone_number TEXT,
        start_time TEXT
    )
    """)
    
    # Create transcripts table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transcripts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        room_name TEXT,
        speaker TEXT,
        text TEXT,
        timestamp TEXT,
        FOREIGN KEY(room_name) REFERENCES calls(room_name)
    )
    """)
    
    conn.commit()
    conn.close()

def log_call_start(room_name: str, phone_number: str):
    """Log the start of a call with the caller's phone number and timestamp."""
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        cursor.execute(
            "INSERT OR REPLACE INTO calls (room_name, phone_number, start_time) VALUES (?, ?, ?)",
            (room_name, phone_number, start_time)
        )
        conn.commit()
    except Exception as e:
        print(f"Error logging call start: {e}")
    finally:
        conn.close()

def log_transcript(room_name: str, speaker: str, text: str):
    """Log a single transcript item (User or Agent message)."""
    if not text or not text.strip():
        return
        
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        cursor.execute(
            "INSERT INTO transcripts (room_name, speaker, text, timestamp) VALUES (?, ?, ?, ?)",
            (room_name, speaker, text, timestamp)
        )
        conn.commit()
    except Exception as e:
        print(f"Error logging transcript: {e}")
    finally:
        conn.close()
