# Create the SQLite database and logs table.

import sqlite3

DB_NAME = "logs.db"


def setup_database(db_name=DB_NAME):
    """Create logs table if it doesn't exist."""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            ip      TEXT NOT NULL,
            status  TEXT NOT NULL,
            ts      TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
    print(f"✅ Database '{db_name}' ready (table: logs)")


if __name__ == "__main__":
    setup_database()