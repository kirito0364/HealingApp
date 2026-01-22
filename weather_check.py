import requests

# Fetch the current weather for Beijing
response = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": 39.9042,
        "longitude": 116.4074,
        "current_weather": True
    }
)

data = response.json()
weather_code = data.get("current_weather", {}).get("weathercode")

# Open-Meteo's weather codes: https://open-meteo.com/en/docs#api_weathercode
weather_status = ""
if weather_code in [3, 45, 48]:   # 3: Cloudy, 45/48: Fog (close to cloudy)
    weather_status = "Clouds"
elif weather_code in [51,53,55,56,57,61,63,65,66,67,80,81,82,95,96,99]:
    weather_status = "Rain"
elif weather_code in [0, 1, 2]:
    weather_status = "Clear"
else:
    weather_status = "Unknown"

# Encouraging message logic
if weather_status in ['Rain', 'Clouds']:
    print("No matter the weather, remember that every cloud is temporary. Stay warm and take care of yourself!")
else:
    print("The sun is shining in Beijing today! May your heart be just as bright and cheerful!")


