from datetime import datetime
import os
import requests
import csv

CSV_FILE = "results.csv"

def save_result(url, status, time_ms):
    is_new = not os.path.exists(CSV_FILE)
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["date", "url", "status", "time_ms"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), url, status, time_ms])

with open("urls.txt", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]

width = max(len(url) for url in urls)

print(f"{'URL':<{width}}  {'Code':>5}  {'Time, ms':>8}")
print("-" * (width + 17))

try:
    for url in urls:
        response = requests.get(url, timeout=10)
        elapsed_ms = response.elapsed.total_seconds() * 1000
        save_result(url, response.status_code, round(elapsed_ms))
        print(f"{url:<{width}}  {response.status_code:>5}  {elapsed_ms:>8.0f}")
except requests.exceptions.Timeout:
        save_result(url, "TIMEOUT", "")
        print(f"{url:<{width}}  {'ERR':>5}  {'-':>8}  Unreachable : timeout")
except requests.exceptions.ConnectionError:
        save_result(url, "NO_CONNECTION", "")
        print(f"{url:<{width}}  {'ERR':>5}  {'-':>8}  Unreachable : no connection")
except requests.exceptions.RequestException as e:
        save_result(url, type(e).__name__, "")
        print(f"{url:<{width}}  {'ERR':>5}  {'-':>8}  Error: {type(e).__name__}")
