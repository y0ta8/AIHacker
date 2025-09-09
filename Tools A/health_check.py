from datetime import datetime
import os

os.makedirs("logs", exist_ok=True)

def heartbeat():
    with open("logs/health.txt", "w") as f:
        f.write(f"Scheduler alive at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

if __name__ == "__main__":
    heartbeat()
