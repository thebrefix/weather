import os
import requests
from dotenv import load_dotenv

load_dotenv()

URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    key = os.getenv("OPENWEATHER_API_KEY")
    if not key:
        return {"error": "API key missing in .env"}

    city = city.strip()
    if not city:
        return {"error": "Enter a city name"}

    try:
        res = requests.get(URL, params={"q": city, "appid": key, "units": "metric"}, timeout=10)
        data = res.json()
    except (requests.RequestException, ValueError):
        return {"error": "Network error"}

    if res.status_code != 200:
        return {"error": data.get("message", "Could not fetch weather")}

    return {
        "city": data["name"],
        "temp": round(data["main"]["temp"]),
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["description"].title(),
    }


if __name__ == "__main__":
    city = input("City name: ")
    w = get_weather(city)
    if "error" in w:
        print("Error:", w["error"])
    else:
        print(f"{w['city']} | {w['temp']}°C | Humidity: {w['humidity']}% | {w['condition']}")