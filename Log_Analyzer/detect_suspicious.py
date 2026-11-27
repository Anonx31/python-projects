# detect_suspicious.py
import sqlite3

DB_NAME = "logs.db"
THRESHOLD = 5  # Change this to adjust sensitivity

def detect_attacks():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Find IPs with failures above the threshold
    cursor.execute("""
        SELECT ip, COUNT(*) as fails
        FROM events
        WHERE status = 'FAILED'
        GROUP BY ip
        HAVING fails > ?
    """, (THRESHOLD,))
    
    flagged_ips = cursor.fetchall()
    
    print("\n=== 🚨 SUSPICIOUS ACTIVITY ALERTS 🚨 ===")
    if not flagged_ips:
        print("No suspicious IPs detected.")
    else:
        for ip, count in flagged_ips:
            print(f"ALERT: IP {ip} has {count} failed logins!")
            
            # Get the usernames this IP tried
            cursor.execute("""
                SELECT DISTINCT user FROM events 
                WHERE ip = ? AND status = 'FAILED'
            """, (ip,))
            users_tried = [row[0] for row in cursor.fetchall()]
            print(f"  -> Targeted Users: {', '.join(users_tried)}")
            
    conn.close()

if __name__ == "__main__":
    detect_attacks()