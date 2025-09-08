import requests
import json
from datetime import datetime  


API_URL = "http://localhost:8080/api/v2/tables/mresmsl1ajo1ue5/records"


API_TOKEN = "0gHsNidjE5MvtpTk2QwgaVs9fm-V-N9oxDPrRVKw"

headers = {
    "xc-token": API_TOKEN,
    "Content-Type": "application/json"
}


scan_result = {
    "Title": "http://testphp.vulnweb.com",  # Text
    "result_summary": "Boolean-based blind SQLi found in parameter 'artist'",  # Long text
    "target_id": 1,  # Number (adjust if needed)
    "CreatedDate": datetime.now().strftime("%Y-%m-%d"),  # Date
    "severity": "High"  # Single select: Medium, Low, High, Critical
}

# Send result to NocoDB
response = requests.post(API_URL, headers=headers, data=json.dumps(scan_result))

if response.status_code in (200, 201):
    print("✅ Inserted successfully!")
else:
    print(f"❌ Failed to insert: {response.status_code}")
    print(response.text)
