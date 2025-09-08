import os
import csv
import requests
import json
from datetime import datetime

# -------- CONFIG --------
CSV_FOLDER = r"C:\Users\HP\Desktop\AiHacker\Tools A\sqlmap\testphp.vulnweb.com\dump\acuart"


API_URL = "http://localhost:8080/api/v2/tables/mresmsl1ajo1ue5/records"


API_TOKEN = "0gHsNidjE5MvtpTk2QwgaVs9fm-V-N9oxDPrRVKw"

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
                # Use 'Target' column if exists, else first column
                title_column = "Target" if "Target" in row else list(row.keys())[0]

                data = {
                    "Title": row.get(title_column, "No Title"),
                    "result_summary": row.get("Details", "") or row.get("description", ""),
                    "target_id": 1,
                    "CreatedDate": datetime.now().strftime("%Y-%m-%d"),
                    "result_file": "",  # Optional: add file path if needed
                    "severity": row.get("Severity", "Meduim")  # Must match NocoDB options: Low, Meduim, High, Critical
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
def main():
    csv_files = [f for f in os.listdir(CSV_FOLDER) if f.endswith(".csv")]
    if not csv_files:
        print(f"No CSV files found in {CSV_FOLDER}")
        return

    for file_name in csv_files:
        file_path = os.path.join(CSV_FOLDER, file_name)
        print(f"Uploading {file_name}...")
        upload_csv_to_nocodb(file_path)

if __name__ == "__main__":
    main()
