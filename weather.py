import requests


url = "https://api.open-meteo.com/v1/forecast?latitude=12.9141&longitude=74.8560&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

response = requests.get(url)


if response.status_code == 200:
    data = response.json()
    current = data["current"]
    print("=== Live Weather (Mangaluru) ===")
    print(f"Time:        {current['time']}")
    print(f"Temperature: {current['temperature_2m']} °C")
    print(f"Humidity:    {current['relative_humidity_2m']} %")
    print(f"Wind Speed:  {current['wind_speed_10m']} km/h")
else:
    print(f"Error fetching data. Status code: {response.status_code}")
