import random
import time
import requests

BASE_URL = "http://127.0.0.1:5000"
FARMS_URL = f"{BASE_URL}/api/dashboard-farms"
READINGS_URL = f"{BASE_URL}/api/readings"

print("AgriGuard AI Multi-Farm Sensor Simulator")
print("Generating readings for registered farms.")
print("Press CTRL+C to stop.\n")

while True:
    try:
        # Retrieve registered farms
        response = requests.get(FARMS_URL, timeout=5)
        response.raise_for_status()

        farms = response.json()

        if not farms:
            print("No registered farms found. Waiting...")
            time.sleep(10)
            continue

        # Generate readings for every registered farm
        for farm in farms:
            farm_id = farm["id"]
            farm_name = farm["farm_name"]
            farm_location = farm["farm_location"]

            payload = {
                "device_id": f"simulated-sensor-{farm_id}",
                "temperature_c": round(random.uniform(24, 37), 1),
                "humidity_pct": round(random.uniform(40, 88), 1),
                "farm_location": farm_location
            }

            result = requests.post(
                READINGS_URL,
                json=payload,
                timeout=5
            )

            print(
                f"Farm: {farm_name} | "
                f"Location: {farm_location} | "
                f"Status: {result.status_code} | "
                f"Reading: {payload}"
            )

    except requests.RequestException as error:
        print("Connection error:", error)

    except (KeyError, ValueError) as error:
        print("Data error:", error)

    time.sleep(10)
