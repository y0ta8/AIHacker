import csv
from pathlib import Path

input_txt = Path(r"C:\Users\HP\Desktop\AiHacker\Tools A\xss\xss_results.txt")
output_csv = Path(r"C:\Users\HP\Desktop\AiHacker\report\xss_clean.csv")

rows = []
with input_txt.open("r", encoding="utf-8") as f:
    content = f.read()
    entries = content.split("------------------------------------------------------------")
    for entry in entries:
        entry = entry.strip()
        if not entry:
            continue
        url = ""
        payload = ""
        for line in entry.splitlines():
            line = line.strip()
            if line.startswith("[+] Payload:"):
                payload = line.replace("[+] Payload:", "").strip()
            elif line.startswith("http") or line.startswith("https"):
                url = line
        if url or payload:
            rows.append({"url": url, "payload": payload})

# Save to CSV
with output_csv.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["url", "payload"])
    writer.writeheader()
    writer.writerows(rows)

print(f"[+] Parsed results saved to {output_csv}")

