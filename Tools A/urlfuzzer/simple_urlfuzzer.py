import requests

target_url = "http://testphp.vulnweb.com/FUZZ"

# Mini built-in wordlist
paths = ["admin", "login", "test", "uploads", "images"]

for path in paths:
    url = target_url.replace("FUZZ", path)
    try:
        response = requests.get(url)
        print(f"{url} - Status: {response.status_code}")
    except requests.RequestException as e:
        print(f"{url} - Error: {e}")

