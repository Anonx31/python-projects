# 🛡️ Log Analyzer (Python + SQL)

A cybersecurity-focused data pipeline that generates server logs, stores them in an SQLite database, detects brute-force attacks, and exports a summary report.

## Features
- **Log Generation:** Simulates 500 realistic server login events (including attacker IPs).
- **Parsing:** Extracts timestamp, IP, status, and username using Python dictionaries.
- **SQL Database:** Stores events in SQLite3 and prevents duplicate inserts.
- **Analysis:** Runs SQL `GROUP BY` queries to find top offenders.
- **Detection:** Flags IPs with more than 5 failed logins and lists targeted users.
- **Export:** Saves findings to `report.txt` and `report.csv`.

## 🛠️ Tech Stack
- **Python 3** (Standard Library: `sqlite3`, `csv`, `datetime`, `random`)
- **SQL** (SQLite)
- **Git** for version control

## 🚀 How to Run
1. Clone this repository.
2. Generate the log file:
   ```bash
   python generate_log.py