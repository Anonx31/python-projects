# analyze_logs.py
from log_parser import load_events

def get_failed_logins_per_ip(events):
    """Counts FAILED logins per IP and returns top 5."""
    failed_counts = {}
    
    for event in events:
        if event["status"] == "FAILED":
            ip = event["ip"]
            if ip in failed_counts:
                failed_counts[ip] += 1
            else:
                failed_counts[ip] = 1
                
    # Sort dictionary by count descending
    sorted_ips = sorted(failed_counts.items(), key=lambda x: x[1], reverse=True)
    return sorted_ips[:5]

if __name__ == "__main__":
    events, _ = load_events()
    top_ips = get_failed_logins_per_ip(events)
    
    print("\n=== TOP 5 IPs WITH FAILED LOGINS ===")
    for ip, count in top_ips:
        print(f"{ip}: {count} failures")