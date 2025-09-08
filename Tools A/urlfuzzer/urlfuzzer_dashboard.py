import os
import csv
import requests
import json
from datetime import datetime

# -------- CONFIG --------
CSV_FILE = r"C:\Users\HP\Desktop\AiHacker\Tools A\urlfuzzer\urlfuzzer_results.csv"


API_URL = "http://localhost:8080/api/v2/tables/mresmsl1ajo1ue5/records"


API_TOKEN = "b90lxoC5JiMq0d9TaSHws7Smsz_6qjGAby3jm9RT"

HEADERS = {
    "xc-token": API_TOKEN,
    "Content-Type": "application/json"
}

# -------- FUNCTION TO UPLOAD CSV TO NOCODB --------
def upload_csv_to_nocodb(csv_file_path):
    try:
        with open(csv_file_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            row_count = 0
            for row in reader:
                data = {
                    "Title": row.get("URL", "No URL"),
                    "result_summary": f"Status: {row.get('Status', 'Unknown')}",
                    "severity": "Meduim",  # Matches NocoDB options exactly
                    "CreatedDate": datetime.now().strftime("%Y-%m-%d"),
                    "result_file": ""  # Optional
                }

                response = requests.post(API_URL, headers=HEADERS, data=json.dumps(data))
                if response.status_code in (200, 201):
                    print(f"✅ Inserted: {data['Title']}")
                    row_count += 1
                else:
                    print(f"[ERROR] {csv_file_path}: Failed row -> {response.status_code} {response.text}")

            print(f"Finished uploading {os.path.basename(csv_file_path)}: {row_count} rows processed.\n")
    except FileNotFoundError:
        print(f"[ERROR] CSV file not found: {csv_file_path}")
    except Exception as e:
        print(f"[EXCEPTION] {e} while processing {csv_file_path}")

# -------- MAIN SCRIPT --------
if __name__ == "__main__":
    print(f"Uploading {CSV_FILE}...")
    upload_csv_to_nocodb(CSV_FILE)

