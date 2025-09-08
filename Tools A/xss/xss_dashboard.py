import csv
import json
from datetime import datetime
from pathlib import Path
import requests

# -------- CONFIG --------
INPUT_FILE = Path(r"C:\Users\HP\Desktop\AiHacker\Tools A\xss\xss_results.txt")
API_URL = "http://localhost:8080/api/v2/tables/mresmsl1ajo1ue5/records"
API_TOKEN = "Hs7m_KrJbXrvsc9HKP1-bZ3gfryVxWEStsKMSlW9"

HEADERS = {
    "xc-token": API_TOKEN,
    "Content-Type": "application/json"
}

# -------- PARSE XSStrike RESULTS --------
rows = []
if INPUT_FILE.exists():
    with INPUT_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if "Payload:" in line:
                url, payload = line.split("Payload:", 1)
                rows.append({"url": url.strip(), "payload": payload.strip()})
            else:
                rows.append({"url": line, "payload": ""})
else:
    print(f"[!] Result file not found: {INPUT_FILE}")
    exit()

if not rows:
    print(f"[!] No rows found in {INPUT_FILE}. Please check if the file has data.")
    exit()

# -------- PUSH TO DASHBOARD --------
for row in rows:
    data = {
        "Title": row.get("url", "No URL"),
        "result_summary": row.get("payload", ""),
        "target_id": 1,
        "CreatedDate": datetime.now().strftime("%Y-%m-%d"),
        "severity": "Meduim"  # must match NocoDB options
    }
    response = requests.post(API_URL, headers=HEADERS, data=json.dumps(data))
    if response.status_code in (200, 201):
        print(f"✅ Uploaded: {data['Title']}")
    else:
        print(f"[ERROR] Failed to upload {data['Title']}: {response.status_code} {response.text}")

print(f"\n[+] Finished uploading {len(rows)} records to dashboard.")

