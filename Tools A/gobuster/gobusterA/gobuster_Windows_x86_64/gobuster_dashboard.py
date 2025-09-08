import csv
from pathlib import Path

input_csv = Path(r"C:\Users\HP\Desktop\AiHacker\report\gobuster_clean.csv")
dashboard_csv = input_csv.parent / "gobuster_dashboard.csv"

enhanced_rows = []

with input_csv.open("r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["is_directory"] = row["path"].endswith("/")
        row["exists"] = int(row["status"]) in [200, 301]
        enhanced_rows.append(row)

# Save enhanced CSV
fieldnames = ["path", "status", "size", "redirect", "is_directory", "exists"]
with dashboard_csv.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(enhanced_rows)

print(f"[+] Dashboard-ready CSV saved to {dashboard_csv}")
