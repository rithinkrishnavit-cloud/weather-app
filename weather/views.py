from django.shortcuts import render
from django.shortcuts import render
from django.utils import timezone
from .models import City
from .services import get_weather, WeatherError


def home(request):
    weather = None
    error = None
    city_name = request.GET.get("city", "").strip()

    if city_name:
        try:
            weather = get_weather(city_name)
            city, created = City.objects.get_or_create(name=weather["city"])
            city.last_searched = timezone.now()
            city.save()
        except WeatherError as e:
            error = str(e)

    recent = City.objects.all()[:5]
    return render(
        request,
        "weather/home.html",
        {
            "weather": weather,
            "error": error,
            "recent": recent,
        },
    )
