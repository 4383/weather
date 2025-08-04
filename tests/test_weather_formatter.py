# weather_app/tests/test_weather_formatter.py
from weather_app.weather_formatter import format_weather
from typing import TypedDict


class WeatherData(TypedDict):
    city: str
    temperature: float
    description: str
    humidity: int


def test_format_weather_display():
    """
    Test that format_weather returns a correctly formatted string.
    """
    sample_data: WeatherData = {
        "city": "London",
        "temperature": 15.0,
        "description": "clear sky",
        "humidity": 75,
    }
    expected_output = "Weather in London: 15.0°C, clear sky, 75% humidity."
    assert format_weather(sample_data) == expected_output
