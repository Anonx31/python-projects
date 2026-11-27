# report_export.py
import sqlite3
import csv

DB_NAME = "logs.db"

def export_reports():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Get Summary Stats
    cursor.execute("SELECT COUNT(*) FROM events")
    total = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM events WHERE status = 'FAILED'")
    failed = cursor.fetchone()[0]
    
    # Get Flagged IPs
    cursor.execute("""
        SELECT ip, COUNT(*) as fails
        FROM events
        WHERE status = 'FAILED'
        GROUP BY ip
        HAVING fails > 5
    """)
    flagged = cursor.fetchall()
    conn.close()

    # 1. Write to report.txt
    with open("report.txt", "w") as f:
        f.write("=== LOG ANALYZER REPORT ===\n")
        f.write(f"Total Events: {total}\n")
        f.write(f"Total Failed Logins: {failed}\n")
        f.write("\nFlagged IPs:\n")
        for ip, count in flagged:
            f.write(f" - {ip}: {count} failures\n")
            
    # 2. Write to report.csv
    with open("report.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["IP Address", "Failed Attempts"])
        for ip, count in flagged:
            writer.writerow([ip, count])
            
    print("✅ Exported report.txt and report.csv")

if __name__ == "__main__":
    export_reports()