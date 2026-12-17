# log_parser.py

def parse_line(line):
    """Parses a single log line into a dictionary."""
    parts = line.strip().split(" ")
    
    # Check if the line has exactly 4 parts
    if len(parts) != 4:
        return None
        
    # The parts are: 0=Date, 1=Time, 2=IP, 3=Status, 4=user=xxx
    # Wait, date and time are separated by a space, so we need to combine them.
    # Actually, let's use split(" ", 3) to split only the first 3 spaces.
    parts = line.strip().split(" ", 3)
    
    if len(parts) != 4:
        return None
        
    timestamp = parts[0] + " " + parts[1]
    ip = parts[2]
    status = parts[3]
    
    # user=username is in parts[4], so we split it by "="
    user = "unknown"
    if len(parts) > 4:
        user_part = parts[4]
        if "=" in user_part:
            user = user_part.split("=")[1]
            
    return {
        "timestamp": timestamp,
        "ip": ip,
        "status": status,
        "user": user
    }

def load_events(filename="server.log"):
    """Reads the file and returns a list of parsed dictionaries."""
    events = []
    bad_lines = 0
    
    try:
        with open(filename, "r") as file:
            for line in file:
                if not line.strip(): # Skip empty lines
                    continue
                parsed = parse_line(line)
                if parsed:
                    events.append(parsed)
                else:
                    bad_lines += 1
    except FileNotFoundError:
        print(f"Error: {filename} not found. Run generate_log.py first.")
        return [], 0

    return events, bad_lines

if __name__ == "__main__":
    events, bad_lines = load_events()
    
    # Calculate summary
    total = len(events)
    successful = sum(1 for e in events if e["status"] == "SUCCESS")
    failed = sum(1 for e in events if e["status"] == "FAILED")
    unique_ips = len(set(e["ip"] for e in events))
    
    print("=== LOG PARSER SUMMARY ===")
    print(f"Total valid events: {total}")
    print(f"Successful logins : {successful}")
    print(f"Failed logins     : {failed}")
    print(f"Unique IPs        : {unique_ips}")
    print(f"Bad/Malformed     : {bad_lines}")