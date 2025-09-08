# AI Hacker

Automated Pentesting Tool Dashboard.

## Tools Included
- Nmap
- Gobuster
- Hydra
- SQLMap
- XSStrike
- URLFuzzer
- Passive Security Checks

## Master Script
- Master script (aiHacker_master.py) runs all tools and generates combined reports.

aiHacker_master.py runs all integrated tools in one go: 
python "Tools A/master/aiHacker_master.py" --target TARGET_URL --reports reports

- Automates Gobuster, SQLMap, Hydra, XSStrike, and passive security checks.
- Saves a combined report in reports/full_scan.json.
- Useful for a full, end-to-end pentest on a target.

## How to Run
1. Run `scheduler.py` to automate full scans.
2. Use the individual tool scripts in the `Tools A` folder if needed.

## Reports
All generated reports are saved in the `reports/` folder.

## Notes
- This project is for educational and testing purposes only.
- Use responsibly.
