import random
import datetime

# Set the seed so we get the exact same random results every time
random.seed(42)

# Setup internal and attacker IPs
internal_ips = [f"192.168.1.{i}" for i in range(10, 20)]
attacker_ips = ["203.0.113.50", "198.51.100.23"]

# We will store our events here
events = []

# Start the log slightly in the past
current_time = datetime.datetime(2026, 11, 20, 8, 0, 0)

# 1. Generate 400 normal events (10% FAILED)
for _ in range(400):
    ip = random.choice(internal_ips)
    # 10% chance to be FAILED, else SUCCESS
    status = "FAILED" if random.random() < 0.10 else "SUCCESS"
    user = f"user_{random.randint(1, 20)}"
    
    # Format the time as: YYYY-MM-DD HH:MM:SS
    time_str = current_time.strftime("%Y-%m-%d %H:%M:%S")
    
    # Create the line exactly as your target format
    line = f"{time_str} {ip} {status} user={user}"
    events.append(line)
    
    # Add 1 to 5 seconds to the clock
    current_time += datetime.timedelta(seconds=random.randint(1, 5))

# 2. Generate 100 attack events (ALL FAILED)
for _ in range(100):
    ip = random.choice(attacker_ips)
    status = "FAILED"
    user = f"user_{random.randint(1, 20)}"
    
    time_str = current_time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"{time_str} {ip} {status} user={user}"
    events.append(line)
    
    current_time += datetime.timedelta(seconds=random.randint(1, 5))

# 3. Sort events by time (since we generated normal and attack events separately, they might be out of order)
events.sort()

# 4. Write to server.log
with open("server.log", "w") as file:
    for event in events:
        file.write(event + "\n")

print("✅ Successfully generated server.log with 500 events!")