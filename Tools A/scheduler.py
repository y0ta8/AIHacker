import schedule
import time
import subprocess
from datetime import datetime
from logger_setup import logger
import os
import requests

# -------------------------------
# Notification functions
# -------------------------------
TELEGRAM_BOT = os.getenv("TG_BOT_TOKEN")
TELEGRAM_CHAT = os.getenv("TG_CHAT_ID")
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK")

def send_telegram(message: str):
    if not TELEGRAM_BOT or not TELEGRAM_CHAT:
        return
    try:
        requests.post(
            f"https://api.telegram.org/bot{TELEGRAM_BOT}/sendMessage",
            json={"chat_id": TELEGRAM_CHAT, "text": message}
        )
    except Exception as e:
        logger.error(f"Telegram send failed: {e}")

def send_discord(message: str):
    if not DISCORD_WEBHOOK:
        return
    try:
        requests.post(DISCORD_WEBHOOK, json={"content": message})
    except Exception as e:
        logger.error(f"Discord send failed: {e}")

# -------------------------------
# AI Hacker Runner
# -------------------------------
def run_ai_hacker():
    target = "http://testphp.vulnweb.com"
    tool_name = "AI Hacker Master Script"

    logger.info(f"Started {tool_name} scan on {target}")
    send_telegram(f"🚀 {tool_name} scan started on {target}")
    send_discord(f"🚀 {tool_name} scan started on {target}")

    cmd = [
        "python",
        r"C:\Users\HP\Desktop\AiHacker\Tools A\master\aiHacker_master.py",
        "--target", target
    ]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            logger.info(f"{tool_name} scan finished successfully on {target}")
            send_telegram(f"✅ {tool_name} scan finished successfully on {target}")
            send_discord(f"✅ {tool_name} scan finished successfully on {target}")
        else:
            logger.error(f"{tool_name} scan failed on {target}, return code {result.returncode}")
            send_telegram(f"⚠️ {tool_name} scan failed on {target}, return code {result.returncode}")
            send_discord(f"⚠️ {tool_name} scan failed on {target}, return code {result.returncode}")
    except Exception as e:
        logger.error(f"{tool_name} scan exception on {target}: {e}")
        send_telegram(f"❌ {tool_name} scan exception on {target}: {e}")
        send_discord(f"❌ {tool_name} scan exception on {target}: {e}")

    logger.info(f"Scan finished at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# -------------------------------
# TEST MODE: run immediately once
# -------------------------------
run_ai_hacker()
logger.info("Scheduler finished test run.")
print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Scheduler finished test run.")

# -------------------------------
# AUTOMATIC SCHEDULE
# -------------------------------
# Example: run every day at 10:00 AM
schedule.every().day.at("10:00").do(run_ai_hacker)

print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Scheduler started. Waiting for next run...")

while True:
    schedule.run_pending()
    time.sleep(30)  # check every 30 seconds
