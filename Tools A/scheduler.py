import schedule
import time
import subprocess
from datetime import datetime


def run_ai_hacker():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] >>> AI Hacker scan started...")
    cmd = [
        "python",
        r"C:\Users\HP\Desktop\AiHacker\Tools A\master\aiHacker_master.py",
        "--target", "http://testphp.vulnweb.com"
    ]
    subprocess.run(cmd)
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] >>> AI Hacker scan finished!")

# ------------------------------
# TEST MODE: run immediately once
run_ai_hacker()
# ------------------------------




print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Scheduler finished test run.")
