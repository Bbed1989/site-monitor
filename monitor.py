import csv
import os
from datetime import datetime

import requests

CSV_FILE = "results.csv"
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")


def save_result(url, status, time_ms):
    is_new = not os.path.exists(CSV_FILE)
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["date", "url", "status", "time_ms"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), url, status, time_ms])


def notify(text):
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        print("Telegram is not configured, notification skipped")
        return
    try:
        response = requests.post(
            f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage",
            data={"chat_id": TELEGRAM_CHAT_ID, "text": text},
            timeout=10,
        )
        if response.ok:
            print("Telegram notification sent")
        else:
            print(f"Telegram notification failed: {response.status_code} {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Telegram notification failed: {type(e).__name__}")


with open("urls.txt", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]

width = max(len(url) for url in urls)

print(f"{'URL':<{width}}  {'Code':>5}  {'Time, ms':>8}")
print("-" * (width + 17))

down = []

for url in urls:
    try:
        response = requests.get(url, timeout=10)
        elapsed_ms = response.elapsed.total_seconds() * 1000
        save_result(url, response.status_code, round(elapsed_ms))
        print(f"{url:<{width}}  {response.status_code:>5}  {elapsed_ms:>8.0f}")
        if response.status_code >= 500:
            down.append(f"{url} -> {response.status_code}")
    except requests.exceptions.Timeout:
        save_result(url, "TIMEOUT", "")
        print(f"{url:<{width}}  {'ERR':>5}  {'-':>8}  Unreachable : timeout")
        down.append(f"{url} -> timeout")
    except requests.exceptions.ConnectionError:
        save_result(url, "NO_CONNECTION", "")
        print(f"{url:<{width}}  {'ERR':>5}  {'-':>8}  Unreachable : no connection")
        down.append(f"{url} -> no connection")
    except requests.exceptions.RequestException as e:
        save_result(url, type(e).__name__, "")
        print(f"{url:<{width}}  {'ERR':>5}  {'-':>8}  Error: {type(e).__name__}")
        down.append(f"{url} -> {type(e).__name__}")

if down:
    notify("Site monitor: unavailable\n" + "\n".join(down))