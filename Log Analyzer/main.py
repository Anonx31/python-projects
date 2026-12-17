# main.py
import os
from log_parser import load_events
from database import setup_database, insert_events
from sql_queries import run_query
from detect_suspicious import detect_attacks
from report_export import export_reports

def main():
    print("🚀 Starting Log Analyzer Pipeline...\n")
    
    # Step 1: Check if log exists, if not, generate it
    if not os.path.exists("server.log"):
        print("server.log missing. Please run generate_log.py first!")
        return
        
    # Step 2: Parse
    print("Parsing logs...")
    events, bad = load_events()
    
    # Step 4: Database
    print("Storing in database...")
    conn = setup_database()
    insert_events(conn, events)
    conn.close()
    
    # Step 5 & 6: Analyze & Detect
    print("\nRunning analytics...")
    detect_attacks()
    
    # Step 7: Export
    print("\nExporting reports...")
    export_reports()
    
    print("\n🎉 Pipeline Complete!")

if __name__ == "__main__":
    main()