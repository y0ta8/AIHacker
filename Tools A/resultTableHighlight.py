# resultTableHighlight.py

results = [
    {"url": "/admin", "status": 403},
    {"url": "/index.php", "status": 200}
]

for r in results:
    status = r["status"]
    color = "\033[92m" if status == 200 else "\033[91m"  # green/red
    reset = "\033[0m"
    print(f"{r['url']}: {color}{status}{reset}")
