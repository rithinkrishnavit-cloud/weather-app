import requests
from django.conf import settings

API_URL = "https://api.openweathermap.org/data/2.5/weather"
TIMEOUT = 5  # seconds

ERROR_MESSAGES = {
    401: "Invalid or inactive API key.",
    404: "City not found. Check the spelling.",
}


class WeatherError(Exception):
    """Raised when weather data cannot be fetched."""


def get_weather(city_name: str) -> dict:
    """Return the current weather of a city as a simple dictionary."""
    return _parse(_fetch(city_name))


def _fetch(city_name: str) -> dict:
    params = {
        "q": city_name,
        "appid": settings.OWM_API_KEY,
        "units": "metric",
    }
    try:
        response = requests.get(API_URL, params=params, timeout=TIMEOUT)
    except requests.RequestException as exc:
        raise WeatherError("Cannot reach the weather service.") from exc

    if response.status_code != 200:
        message = ERROR_MESSAGES.get(
            response.status_code, "Weather service error. Try again later."
        )
        raise WeatherError(message)

    return response.json()


def _parse(data: dict) -> dict:
    main = data["main"]
    weather = data["weather"][0]
    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temp": round(main["temp"]),
        "feels_like": round(main["feels_like"]),
        "humidity": main["humidity"],
        "wind": data["wind"]["speed"],
        "description": weather["description"].title(),
        "icon": weather["icon"],
        "condition": weather["main"].lower(),
        "humidity": main["humidity"],
        "clouds": data.get("clouds", {}).get("all", 0),
        "wind": data["wind"]["speed"],
        "condition": weather["main"].lower(),
        "timezone": data["timezone"],
    }
