import requests

url = "https://restful-booker.herokuapp.com/booking"

response = requests.get(url, timeout=10)
elapsed_ms = response.elapsed.total_seconds() * 1000

print(f"Status code: {response.status_code}")
print(f"Time: {elapsed_ms:.0f} мс")