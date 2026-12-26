# ex27.py
import requests

URL = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 34.05,       # Los Angeles
    "longitude": -118.24,
    "current": "temperature_2m,wind_speed_10m",
    "temperature_unit": "fahrenheit",
}

response = requests.get(URL, params=params, timeout=10)
print(response.status_code, response.ok)
print(response.url)
print(response.headers["content-type"])
print(response.text[:60])

data = response.json()
print(type(data), list(data.keys()))
print(data["current"])
print(data["current"]["temperature_2m"], data["current_units"]["temperature_2m"])

missing = requests.get(URL + "x", timeout=10)
print(missing.status_code, missing.ok)

bad = requests.get(URL, params={"latitude": 999, "longitude": 0}, timeout=10)
print(bad.status_code, bad.json())
