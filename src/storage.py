import sqlite3
from datetime import datetime, timedelta
import os

DB_PATH = 'data.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS processed_files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            category TEXT NOT NULL,
            summary TEXT,
            processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def log_processed_file(filename, category, summary):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO processed_files (filename, category, summary)
        VALUES (?, ?, ?)
    ''', (filename, category, summary))
    conn.commit()
    conn.close()

def get_recent_logs(hours=24):
    """Retrieves logs from the last N hours."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    time_threshold = datetime.now() - timedelta(hours=hours)

    cursor.execute('''
        SELECT filename, category, summary, processed_at
        FROM processed_files
        WHERE processed_at >= ?
        ORDER BY category, processed_at
    ''', (time_threshold,))

    rows = cursor.fetchall()
    conn.close()

    # Convert to list of dicts for easier handling
    return [
        {"filename": r[0], "category": r[1], "summary": r[2], "processed_at": r[3]}
        for r in rows
    ]
