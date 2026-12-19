import requests

with open("urls.txt", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]

width = max(len(url) for url in urls)

print(f"{'URL':<{width}}  {'Code':>5}  {'Time, ms':>8}")
print("-" * (width + 17))

try:
    for url in urls:
        response = requests.get(url, timeout=10)
        elapsed_ms = response.elapsed.total_seconds() * 1000
        print(f"{url:<{width}}  {response.status_code:>5}  {elapsed_ms:>8.0f}")
except requests.exceptions.Timeout:
        print(f"{url:<{width}}  {'ERR':>5}  {'-':>8}  Unreachable : timeout")
except requests.exceptions.ConnectionError:
        print(f"{url:<{width}}  {'ERR':>5}  {'-':>8}  Unreachable : no connection")
except requests.exceptions.RequestException as e:
        print(f"{url:<{width}}  {'ERR':>5}  {'-':>8}  Error: {type(e).__name__}")

