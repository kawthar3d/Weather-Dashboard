import requests
from datetime import datetime
from config import API_KEY


def get_weather(city):

    print("Searching weather...")

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={API_KEY}"
        f"&units=metric"
    )

    response = requests.get(url)

    data = response.json()
    print(data)

    if response.status_code == 200:

        city_name = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]

        weather = data["weather"][0]["description"]

        wind = data["wind"]["speed"]

        visibility = data["visibility"] / 1000

        sunrise = datetime.fromtimestamp(
            data["sys"]["sunrise"]
        ).strftime("%H:%M")

        sunset = datetime.fromtimestamp(
            data["sys"]["sunset"]
        ).strftime("%H:%M")

        print(f"\n📍 City: {city_name}, {country}")
        print(f"🌡 Temperature: {temperature}°C")
        print(f"💧 Humidity: {humidity}%")
        print(f"🌡 Pressure: {pressure} hPa")
        print(f"👁 Visibility: {visibility} km")
        print(f"🌥 Weather: {weather}")
        print(f"💨 Wind: {wind} m/s")
        print(f"🌅 Sunrise: {sunrise}")
        print(f"🌇 Sunset: {sunset}")

    else:
        print("City not found.")