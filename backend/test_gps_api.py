
import getpass
import requests

BASE_URL = "http://127.0.0.1:8000"

token = getpass.getpass("Paste your admin API token (input hidden): ").strip()

headers = {
    "Authorization": f"Token {token}",
    "Content-Type": "application/json",
}

payload = {
    "vehicle": 1,
    "latitude": 13.085000,
    "longitude": 80.275000,
    "speed_kmh": 35.5,
    "recorded_at": "2026-12-07T13:34:00Z",
}

response = requests.post(
    f"{BASE_URL}/api/tracking/gps/",
    json=payload,
    headers=headers,
    timeout=15,
)

print("HTTP status:", response.status_code)

try:
    print("Response:", response.json())
except ValueError:
    print("Response:", response.text)
