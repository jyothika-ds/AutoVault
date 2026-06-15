import csv
import os
from datetime import datetime

LOG_FILE = "logs/backup_log.csv"

def initialize_log():
    """
    Create the CSV log file if it doesn't exist
    with proper column headers
    """
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Timestamp",
                "File Name",
                "File Size (KB)",
                "SHA256 Hash",
                "Cloud Provider",
                "Status",
                "Encrypted"
            ])

def log_backup(filename, filesize, sha256, cloud, status, encrypted=True):
    """
    Log every backup operation to CSV file
    This creates an audit trail of all backups
    """
    initialize_log()
    
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            filename,
            round(filesize / 1024, 2),
            sha256,
            cloud,
            status,
            "Yes" if encrypted else "No"
        ])

def get_all_logs():
    """
    Read all logs and return as list
    Used to display logs in Streamlit dashboard
    """
    initialize_log()
    logs = []
    
    with open(LOG_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            logs.append(row)
    
    return logs