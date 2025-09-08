import subprocess
import csv
import json
from pathlib import Path

# -----------------------
# Configuration
# -----------------------
target = "test.rebex.net"   # Public test FTP server
port = "21"
username = "demo"
password_list = r"C:\Users\HP\Desktop\AiHacker\Tools\hydra_passlist.txt"
output_csv = Path(r"C:\Users\HP\Desktop\AiHacker\report\hydra_results.csv")
output_json = Path(r"C:\Users\HP\Desktop\AiHacker\report\hydra_results.json")

# -----------------------
# Run Hydra
# -----------------------
hydra_cmd = [
    "hydra",
    "-l", username,
    "-P", password_list,
    f"ftp://{target}:{port}",
    "-t", "4"
]

print("[*] Running Hydra...")
result = subprocess.run(hydra_cmd, capture_output=True, text=True)

# Save raw Hydra output for reference
raw_output_file = output_csv.parent / "hydra_raw.txt"
with open(raw_output_file, "w", encoding="utf-8") as f:
    f.write(result.stdout)

# -----------------------
# Parse Hydra output
# -----------------------
hydra_results = []

for line in result.stdout.splitlines():
    line = line.strip()
    if "login:" in line and "password:" in line:
        # Example line: [21][ftp] host: test.rebex.net   login: demo   password: password
        parts = line.split()
        try:
            login_index = parts.index("login:") + 1
            pass_index = parts.index("password:") + 1
            hydra_results.append({
                "target": target,
                "protocol": "FTP",
                "login": parts[login_index],
                "password": parts[pass_index]
            })
        except ValueError:
            continue

# -----------------------
# Save results
# -----------------------
# CSV
with open(output_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["target", "protocol", "login", "password"])
    writer.writeheader()
    writer.writerows(hydra_results)

# JSON
with open(output_json, "w", encoding="utf-8") as f:
    json.dump(hydra_results, f, indent=4)

print(f"[+] Hydra results saved to {output_csv} and {output_json}")
