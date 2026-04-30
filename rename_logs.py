import os
from datetime import date

# 1. Define the directory
folder_path = './logs'
today = str(date.today())

# Ensure the logs folder exists so the script doesn't crash
if not os.path.exists(folder_path):
    os.makedirs(folder_path)
    print(f"Created {folder_path} folder. Put some .log files in there!")

# 2. Start the loop
for filename in os.listdir(folder_path):
    if filename.endswith(".log"):
        old_path = os.path.join(folder_path, filename)
        new_name = f"{today}-{filename}"
        new_path = os.path.join(folder_path, new_name)
        
        print(f"Renaming {filename} to {new_name}...")
        os.rename(old_path, new_path)
