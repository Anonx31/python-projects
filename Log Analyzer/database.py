# database.py
import sqlite3
from log_parser import load_events

DB_NAME = "logs.db"

def setup_database():
    """Creates the table if it doesn't exist."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            ip TEXT,
            status TEXT,
            user TEXT,
            UNIQUE(timestamp, ip, status, user)
        )
    """)
    conn.commit()
    return conn

def insert_events(conn, events):
    """Inserts events, ignoring duplicates."""
    cursor = conn.cursor()
    inserted = 0
    
    for e in events:
        try:
            cursor.execute("""
                INSERT INTO events (timestamp, ip, status, user)
                VALUES (?, ?, ?, ?)
            """, (e["timestamp"], e["ip"], e["status"], e["user"]))
            inserted += 1
        except sqlite3.IntegrityError:
            # This triggers if the event already exists (UNIQUE constraint)
            pass
            
    conn.commit()
    print(f"✅ Inserted {inserted} new events into database.")

if __name__ == "__main__":
    conn = setup_database()
    events, _ = load_events()
    insert_events(conn, events)
    conn.close()