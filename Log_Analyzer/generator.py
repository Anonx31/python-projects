# Generate random log entries and INSERT them into the database.

import sqlite3
import random
from datetime import datetime, timedelta

DB_NAME = "logs.db"
IPS = ["10.0.0.5", "10.0.0.7", "10.0.0.9", "192.168.1.10", "192.168.1.20"]
STATUSES = ["SUCCESS", "SUCCESS", "SUCCESS", "FAILED"]  # weighted


def generate_and_insert(db_name=DB_NAME, num_entries=50):
    """Insert random log entries into the logs table."""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # Optional: clear old entries for a fresh run
    cursor.execute("DELETE FROM logs")

    base_time = datetime.now() - timedelta(hours=12)
    rows = []
    for i in range(num_entries):
        ip = random.choice(IPS)
        status = random.choice(STATUSES)
        ts = (base_time + timedelta(minutes=i * 14)).strftime("%Y-%m-%d %H:%M:%S")
        rows.append((ip, status, ts))

    cursor.executemany(
        "INSERT INTO logs (ip, status, ts) VALUES (?, ?, ?)", rows
    )
    conn.commit()
    conn.close()
    print(f"✅ Inserted {len(rows)} log entries into '{db_name}'")


if __name__ == "__main__":
    generate_and_insert()