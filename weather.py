import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.openweathermap.org/data/2.5/weather"


def _fetch_weather(params):
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return {"error": "API key missing in .env"}

    params["appid"] = api_key
    params["units"] = "metric"

    try:
        response = requests.get(API_URL, params=params, timeout=10)
        data = response.json()
    except (requests.RequestException, ValueError):
        return {"error": "Network error. Please try again."}

    if response.status_code != 200:
        return {"error": data.get("message", "Could not fetch weather.").capitalize()}

    return {
        "city": data["name"],
        "temp": round(data["main"]["temp"]),
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["description"].title(),
    }


def get_weather(city):
    city = city.strip()
    if not city:
        return {"error": "Please enter a city name."}
    return _fetch_weather({"q": city})


def get_weather_by_coords(lat, lon):
    try:
        lat_val = float(lat)
        lon_val = float(lon)
    except (TypeError, ValueError):
        return {"error": "Invalid location coordinates."}
    return _fetch_weather({"lat": lat_val, "lon": lon_val})


if __name__ == "__main__":
    city = input("City name: ")
    result = get_weather(city)
    if "error" in result:
        print(result["error"])
    else:
        print(
            f"{result['city']} | {result['temp']}°C | "
            f"Humidity: {result['humidity']}% | {result['condition']}"
        )