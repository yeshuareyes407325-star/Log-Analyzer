import json
import argparse
import sqlite3
import time 
from converter import flatten_json_file
from rotate_logs import rotate_log_file

def send_alert(error_count):
    print("\n" + "="*50)
    print(f"🚨 CRITICAL ALERT: {error_count} ERRORS DETECTED! 🚨")
    print("Action: Sending Email to SysAdmin...")
    print("="*50 + "\n")

parser = argparse.ArgumentParser(description="Analyze JSON logs for specific severity levels.")
parser.add_argument('--file', type=str, required=True, help="Path to the JSONL log file")
parser.add_argument('--level', type=str, required=False, help="Filter by a specific severity level (e.g., ERROR)")
parser.add_argument('--watch', action='store_true', help="Keep the script running to monitor new logs live")
parser.add_argument('--rotate', action='store_true', help="Compress and wipe the log file")
args = parser.parse_args()

if args.rotate:
    print("Rotation flag detected. Initiating log maintenance...")
    rotate_log_file(args.file)
    print("Existing program after rotation.")
    exit()

connection = sqlite3.connect("database.db")
cursor = connection.cursor()

create_table_query = """
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    level TEXT,
    endpoint TEXT
);
"""
cursor.execute(create_table_query)

insert_query = """
INSERT INTO logs (timestamp, level, endpoint)
VALUES (?, ?, ?);
"""

tally = {}

if args.file.endswith(".json"):
    print("Standard JSON detected. Triggering auto-converter...")
    file_to_read = flatten_json_file(args.file, "auto_converted.jsonl")
else:
    file_to_read = args.file

try:
    with open(args.file, 'r') as file:
        print(f"Processing historical logs in '{file_to_read}'...")
        for line_number, line in enumerate(file, start=1):
            clean_line = line.strip()
            if not clean_line:
                continue
            
            try:
                log_dictionary = json.loads(clean_line)
                timestamp = log_dictionary.get("timestamp")
                severity_level = log_dictionary.get("level")
                endpoint = log_dictionary.get("endpoint")
                
                if args.level and severity_level != args.level:
                    continue
                
                cursor.execute(insert_query, (timestamp, severity_level, endpoint))
                
                if severity_level in tally:
                    tally[severity_level] += 1
                else:
                    tally[severity_level] = 1
                
            except json.JSONDecodeError:
                pass 

        connection.commit()
        print("\n--- Historical Log Tally ---")
        if not tally: print("No matching logs found.")
        for key, value in tally.items():
            print(f"{key}: {value}")
        print("----------------------------")

        if args.watch:
            print(f"\n[Live Monitor]: Watching '{file_to_read}' for new logs... (Press Ctrl+C to stop)")
            
            ERROR_THRESHOLD = 3
            current_error_count = 0

            while True:
                line = file.readline()
                
                if line:
                    clean_line = line.strip()
                    if not clean_line:
                        continue
                    
                    try:
                        log_dictionary = json.loads(clean_line)
                        timestamp = log_dictionary.get("timestamp")
                        severity_level = log_dictionary.get("level")
                        endpoint = log_dictionary.get("endpoint")
                        
                        if args.level and severity_level != args.level:
                            continue
                        
                        cursor.execute(insert_query, (timestamp, severity_level, endpoint))
                        connection.commit() 
                        
                        print(f"[LIVE DETECTED] {timestamp} | {severity_level} | {endpoint}")

                        if severity_level =="ERROR":
                            current_error_count += 1 
                            if current_error_count >= ERROR_THRESHOLD:
                                send_alert(current_error_count)
                                current_error_count = 0
                    
                    except json.JSONDecodeError:
                        print("--> WARNING: Skipped malformed live JSON line.")
                else:
                    time.sleep(1)

except FileNotFoundError:
    print(f"--> CAUGHT ERROR: The file '{args.file}' does not exist. Please check the name of the path and try again")

if not args.watch:
    connection.close()