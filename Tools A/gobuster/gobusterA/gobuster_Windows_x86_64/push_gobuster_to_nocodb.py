import json
import requests
from datetime import datetime

# === Load parsed Gobuster results ===
with open(r"C:\Users\HP\Desktop\AiHacker\report\gobuster_clean.json", "r", encoding="utf-8") as f:
    parsed_results = json.load(f)

# === NocoDB API Configuration ===
API_URL = "http://localhost:8080/api/v2/tables/mrebzlt4uznbebf/records"  
API_KEY = "AMmejSJS5R9TBPlLpp7cbwPOiB1b-EG8feWZ2DwX"

HEADERS = {
    "xc-token": API_KEY,
    "Content-Type": "application/json"
}

# === Metadata ===
target_url = "http://testphp.vulnweb.com/"
tool_name = "Gobuster"
output_file = "gobuster_result.txt"
current_date = datetime.now().isoformat()

# === Prepare data to push (single example entry) ===
data_to_push = {
    "Tool Name": tool_name,
    "Target": target_url,
    "Date": current_date,
    "Status": "Completed",  # manually set valid option
    "Severity": "Low",      # manually set valid option
    "Output File": output_file,
    "Results Summary": "5 paths found",
    "Full Output": "[JSON data]",
    "Notes": "Automatically pushed from AI Hacker"
}

# === Push to NocoDB ===
try:
    response = requests.post(API_URL, headers=HEADERS, json=data_to_push)
    if response.status_code in (200, 201):
        print(f"[+] Data successfully inserted to Scan_Results")
    else:
        print(f"[!] Failed to insert data: {response.status_code} | {response.text}")
except Exception as e:
    print(f"[ERROR] Could not push data: {e}")

