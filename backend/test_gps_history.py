
import getpass
import requests

BASE_URL = "http://127.0.0.1:8000"
token = getpass.getpass("Admin API token (input hidden): ").strip()

headers = {"Authorization": f"Token {token}"}

response = requests.get(
    f"{BASE_URL}/api/tracking/gps/",
    headers=headers,
    params={"vehicle": 1},
    timeout=15,
)

print("HTTP status:", response.status_code)

if response.ok:
    data = response.json()
    results = data.get("results", data) if isinstance(data, dict) else data

    print("GPS records found:", len(results))
    for item in results[:5]:
        print(
            "ID:", item["id"],
            "| Vehicle:", item["vehicle_registration"],
            "| Latitude:", item["latitude"],
            "| Longitude:", item["longitude"],
            "| Speed:", item["speed_kmh"],
        )
else:
    print(response.text)
