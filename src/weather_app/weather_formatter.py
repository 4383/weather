# weather_app/src/weather_app/weather_formatter.py
from typing import TypedDict


class WeatherData(TypedDict):
    city: str
    temperature: float
    description: str
    humidity: int


def format_weather(data: WeatherData) -> str:
    """
    Formats the weather data into a user-friendly string.

    Args:
        data: A dictionary containing the weather data.

    Returns:
        A formatted string.
    """
    return f"Weather in {data['city']}: {data['temperature']}°C, {data['description']}, {data['humidity']}% humidity."
