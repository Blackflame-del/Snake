import requests

city = input("Enter city name: ")


geocoding_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=10&language=en&format=json"
response = requests.get(geocoding_url, timeout=10)
print(response.status_code)

location_data = response.json().get("results")

latitude = location_data[0]["latitude"]
longitude = location_data[0]["longitude"]

print(f"Coordinates for {city}: Latitude {latitude}, Longitude {longitude}")


# API endpoint and parameters
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": latitude,
    "longitude": longitude,
    "past_days": 10,
    "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}

# Fetch data
resp = requests.get(url, params=params, timeout=10)
resp.raise_for_status()  # raise error for bad responses
data = resp.json()

# Example: print current conditions
print("Current temperature (°C):", data["current"]["temperature_2m"])
print("Current relative humidity (%):", data["current"]["relative_humidity_2m"])
print("Current wind speed (m/s):", data["current"]["wind_speed_10m"])

# Example: print next 3 hours of hourly data
for i in range(min(3, len(data["hourly"]["time"]))):
    print(f"{data['hourly']['time'][i]}: {data['hourly']['temperature_2m'][i]}°C, "
          f"{data['hourly']['relative_humidity_2m'][i]}% humidity, "
          f"{data['hourly']['wind_speed_10m'][i]} m/s wind")

