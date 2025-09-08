import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv

# --- Configuration ---
base_url = "http://testphp.vulnweb.com"  # target URL
wordlist = ["admin", "login", "images", "vendor", "CVS"] 
threads = 10  # number of concurrent threads
output_file = "urlfuzzer_results.csv"

# --- Function to test URLs ---
def test_url(path):
    url = f"{base_url}/{path}"
    try:
        response = requests.get(url, timeout=5)
        status = response.status_code
        return (url, status)
    except requests.RequestException as e:
        return (url, f"Error: {e}")

# --- Multi-threaded scanning ---
results = []

with ThreadPoolExecutor(max_workers=threads) as executor:
    future_to_url = {executor.submit(test_url, word): word for word in wordlist}
    for future in as_completed(future_to_url):
        url, status = future.result()
        print(f"[{status}] {url}")
        results.append((url, status))

# --- Save results to CSV ---
with open(output_file, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["URL", "Status"])
    writer.writerows(results)

print(f"\nResults saved to {output_file}")
