import subprocess
import argparse
import json
import os
import datetime
import requests
from pathlib import Path
import csv

# ==============================
# Helpers
# ==============================
def run_command(command, output_file=None):
    """Run a system command and save output if needed."""
    print(f"[+] Running: {' '.join(command)}")
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        output = result.stdout
        if output_file:
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(output)
        return output
    except subprocess.CalledProcessError as e:
        print(f"[!] Error running command: {e}")
        if output_file:
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(e.stdout + "\n" + e.stderr)
        return None

def save_json(data, path):
    """Save dict to JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def check_file(path, tool_name):
    """Check if file exists and is accessible."""
    if not os.path.exists(path):
        print(f"[!] {tool_name} not found at {path}. Skipping.")
        return False
    return True

# ==============================
# Module Wrappers
# ==============================
def run_gobuster(target, reports_dir):
    gobuster_path = r"C:\Users\HP\Desktop\AiHacker\Tools A\gobuster\gobusterA\gobuster_Windows_x86_64\gobuster.exe"
    wordlist = r"C:\Users\HP\Desktop\AiHacker\Tools A\gobuster\gobusterA\Commands_wordlist.txt"
    output_file = os.path.join(reports_dir, "gobuster_result.txt")

    if not check_file(gobuster_path, "Gobuster") or not check_file(wordlist, "Wordlist"):
        return {"tool": "gobuster", "skipped": True}

    cmd = [gobuster_path, "dir", "-u", target, "-w", wordlist]
    run_command(cmd, output_file)
    return {"tool": "gobuster", "output_file": output_file}

def run_sqlmap(target, reports_dir):
    sqlmap_path = r"C:\Users\HP\Desktop\AiHacker\Tools A\sqlmap\sqlmap_parse.py"
    output_file = os.path.join(reports_dir, "sqlmap_result.txt")

    if not check_file(sqlmap_path, "SQLMap"):
        return {"tool": "sqlmap", "skipped": True}

    cmd = ["python", sqlmap_path, "-u", target, "--batch"]
    run_command(cmd, output_file)
    return {"tool": "sqlmap", "output_file": output_file}

def run_hydra(targets, reports_dir):
    passlist = r"C:\Users\HP\Desktop\AiHacker\passlist.txt"
    report_dir = Path(reports_dir)
    report_dir.mkdir(exist_ok=True)

    output_csv = report_dir / "hydra_results.csv"
    output_json = report_dir / "hydra_results.json"
    hydra_results = []

    if isinstance(targets, str):
        targets = [{"host": targets, "protocol": "FTP", "port": "21"}]

    for t in targets:
        host = t["host"]
        proto = t["protocol"].upper()
        port = t.get("port", "")

        if proto == "FTP":
            cmd = ["hydra", "-l", "demo", "-P", passlist, f"ftp://{host}:{port}", "-t", "4"]
        elif proto == "SSH":
            cmd = ["hydra", "-l", "demo", "-P", passlist, f"ssh://{host}:{port}", "-t", "4"]
        elif proto == "HTTP-POST":
            cmd = [
                "hydra", "-l", "demo", "-P", passlist,
                f"http-post-form://{host}/post:username=^USER^&password=^PASS^:Invalid login", "-t", "4"
            ]
        else:
            print(f"[-] Unsupported protocol: {proto}")
            continue

        print(f"[*] Running Hydra on {host} ({proto})...")
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        except subprocess.CalledProcessError as e:
            print(f"[!] Error running Hydra on {host}: {e}")
            continue

        raw_file = report_dir / f"hydra_raw_{host}_{proto}.txt"
        with open(raw_file, "w", encoding="utf-8") as f:
            f.write(result.stdout)

        for line in result.stdout.splitlines():
            line = line.strip()
            if "login:" in line and "password:" in line:
                parts = line.split()
                try:
                    login_index = parts.index("login:") + 1
                    pass_index = parts.index("password:") + 1
                    hydra_results.append({
                        "target": host,
                        "protocol": proto,
                        "login": parts[login_index],
                        "password": parts[pass_index]
                    })
                except ValueError:
                    continue

    if hydra_results:
        with open(output_csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["target", "protocol", "login", "password"])
            writer.writeheader()
            writer.writerows(hydra_results)
        with open(output_json, "w", encoding="utf-8") as f:
            json.dump(hydra_results, f, indent=4)
        print(f"[+] Hydra results saved to {output_csv} and {output_json}")
    else:
        print("[*] No valid login found.")

    return {"tool": "hydra", "output_csv": str(output_csv), "output_json": str(output_json)}

def run_xsstrike(target, reports_dir):
    xsstrike_path = r"C:\Users\HP\Desktop\AiHacker\Tools A\xss\xsstrike.py"
    output_file = os.path.join(reports_dir, "xss_result.txt")

    if not check_file(xsstrike_path, "XSStrike"):
        return {"tool": "xsstrike", "skipped": True}

    cmd = ["python", xsstrike_path, "-u", target]
    run_command(cmd, output_file)
    return {"tool": "xsstrike", "output_file": output_file}

def run_passive_scan(target, reports_dir):
    output_file = os.path.join(reports_dir, "passive_result.json")
    findings = {"tool": "passive_scan", "target": target, "issues": []}

    try:
        r = requests.get(target, timeout=10)
        headers = r.headers
        missing_headers = []
        for h in ["X-Frame-Options", "Content-Security-Policy", "X-Content-Type-Options", "Strict-Transport-Security"]:
            if h not in headers:
                missing_headers.append(h)
        findings["issues"].append({"missing_headers": missing_headers})
    except Exception as e:
        findings["error"] = str(e)

    save_json(findings, output_file)
    return findings

# ==============================
# Master Runner
# ==============================
def main():
    parser = argparse.ArgumentParser(description="AI Hacker Master Wrapper")
    parser.add_argument("--target", required=True, help="Target URL or IP")
    parser.add_argument("--reports", default="reports", help="Directory for reports")
    args = parser.parse_args()

    target = args.target
    reports_dir = args.reports
    os.makedirs(reports_dir, exist_ok=True)

    full_report = {
        "target": target,
        "scan_date": str(datetime.datetime.now()),
        "results": []
    }

    # Run modules
    full_report["results"].append(run_gobuster(target, reports_dir))
    full_report["results"].append(run_sqlmap(target, reports_dir))

    # Define Hydra targets
    hydra_targets = [
        {"host": "test.rebex.net", "protocol": "FTP", "port": "21"},
        {"host": "sftp-demo.rebex.net", "protocol": "SSH", "port": "22"},
        {"host": target, "protocol": "HTTP-POST", "port": "80"}
    ]
    full_report["results"].append(run_hydra(hydra_targets, reports_dir))

    full_report["results"].append(run_xsstrike(target, reports_dir))
    full_report["results"].append(run_passive_scan(target, reports_dir))

    final_path = os.path.join(reports_dir, "full_scan.json")
    save_json(full_report, final_path)

    print(f"\n[+] All scans finished. Combined report saved to {final_path}")

if __name__ == "__main__":
    main()
