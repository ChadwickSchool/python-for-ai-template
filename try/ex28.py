# ex28.py
import json

import requests

URL = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 34.05,
    "longitude": -118.24,
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
    "temperature_unit": "fahrenheit",
    "timezone": "America/Los_Angeles",
    "forecast_days": 3,
}

data = requests.get(URL, params=params, timeout=10).json()
print(json.dumps(data, indent=2)[:400])

# Level 1: the top dictionary.
print(list(data.keys()))
print(data["timezone"], data["elevation"])

# Level 2: a dictionary inside it.
daily = data["daily"]
print(type(daily), list(daily.keys()))
print(data["daily_units"]["temperature_2m_max"])

# Level 3: a list inside that.
print(type(daily["time"]), len(daily["time"]))
print(daily["time"][0], daily["temperature_2m_max"][0], daily["temperature_2m_min"][0])

for day, high, low in zip(daily["time"], daily["temperature_2m_max"], daily["temperature_2m_min"]):
    print(f"{day}: high {high}, low {low}")

warmest = max(zip(daily["temperature_2m_max"], daily["time"]))
print("Warmest day:", warmest[1])
