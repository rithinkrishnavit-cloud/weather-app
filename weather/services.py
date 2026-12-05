import requests
from django.conf import settings

API_URL = "https://api.openweathermap.org/data/2.5/weather"


class WeatherError(Exception):
    pass


def get_weather(city_name):
    params = {
        "q": city_name,
        "appid": settings.OWM_API_KEY,
        "units": "metric",
    }

    try:
        response = requests.get(API_URL, params=params, timeout=5)
    except requests.RequestException:
        raise WeatherError("Cannot reach the weather service.")

    if response.status_code == 404:
        raise WeatherError("City not found. Check the spelling.")
    if response.status_code == 401:
        raise WeatherError("API key not active yet. Wait and try again.")
    if response.status_code != 200:
        raise WeatherError("Weather service error. Try again later.")

    data = response.json()
    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temp": round(data["main"]["temp"]),
        "feels_like": round(data["main"]["feels_like"]),
        "humidity": data["main"]["humidity"],
        "wind": data["wind"]["speed"],
        "description": data["weather"][0]["description"].title(),
        "icon": data["weather"][0]["icon"],
    }
