# sql_queries.py
import sqlite3

DB_NAME = "logs.db"

def run_query(query, title):
    """Helper function to run a query and print results nicely."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    
    print(f"\n--- {title} ---")
    for row in results:
        print(row)

if __name__ == "__main__":
    # 1. Failed logins per IP
    q1 = """
        SELECT ip, COUNT(*) as fails
        FROM events
        WHERE status = 'FAILED'
        GROUP BY ip
        ORDER BY fails DESC;
    """
    run_query(q1, "Failed Logins per IP")

    # 2. IPs with more than 5 failed logins (HAVING)
    q2 = """
        SELECT ip, COUNT(*) as fails
        FROM events
        WHERE status = 'FAILED'
        GROUP BY ip
        HAVING fails > 5
        ORDER BY fails DESC;
    """
    run_query(q2, "IPs with > 5 Failures")

    # 3. Failed logins per user
    q3 = """
        SELECT user, COUNT(*) as fails
        FROM events
        WHERE status = 'FAILED'
        GROUP BY user
        ORDER BY fails DESC;
    """
    run_query(q3, "Failed Logins per User")

    # 4. Failed logins per hour of the day
    # SQLite uses strftime to extract the hour from 'YYYY-MM-DD HH:MM:SS'
    q4 = """
        SELECT strftime('%H', timestamp) as hour, COUNT(*) as fails
        FROM events
        WHERE status = 'FAILED'
        GROUP BY hour
        ORDER BY fails DESC;
    """
    run_query(q4, "Failed Logins per Hour")