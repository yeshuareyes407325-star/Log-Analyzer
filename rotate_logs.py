import os
import zipfile
from datetime import datetime

def rotate_log_file(log_file):
    archive_folder = "archives"

    if not os.path.exists(archive_folder):
        os.makedirs(archive_folder)
        print(f"Created new folder: {archive_folder}")

    if os.path.exists(log_file) and os.path.getsize(log_file) > 0:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        zip_filename = f"{archive_folder}/log_archive_{timestamp}.zip"
        
        print(f"Archiving '{log_file}'...")
        
        with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(log_file)
            
        print(f"Success! Logs compressed into '{zip_filename}'")
        
        with open(log_file, 'w') as file:
            pass 
            
        print(f"'{log_file}' has been wiped clean and is ready for new logs.")
    else:
        print(f"No active logs found in '{log_file}' to rotate.")