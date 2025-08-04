# weather_app/src/weather_app/main.py
import argparse
import sys
from typing import Dict, Any
from weather_app import config
from weather_app.exceptions import (
    ConfigurationError,
    ApiError,
    NetworkError,
    ParsingError,
)
from weather_app.weather_client import WeatherClient
from weather_app.weather_formatter import format_weather, WeatherData


def parse_weather_data(api_data: Dict[str, Any], city: str) -> WeatherData:
    """
    Parses the raw API data and returns a WeatherData object.
    """
    try:
        current_weather = api_data["current_weather"]
        return {
            "city": city,
            "temperature": current_weather["temperature"],
            "description": "Sunny",  # Open-Meteo does not provide a description
            "humidity": "N/A",  # Open-Meteo does not provide humidity
        }
    except (KeyError, IndexError) as e:
        raise ParsingError("Failed to parse the weather data from the API.") from e


def main():
    """
    The main entry point of the application.
    """
    parser = argparse.ArgumentParser(description="Get the current weather for a city.")
    parser.add_argument("city", type=str, help="The name of the city.")
    args = parser.parse_args()

    try:
        client = WeatherClient()
        weather_data = client.fetch_weather(args.city)
        parsed_data = parse_weather_data(weather_data, args.city)
        formatted_weather = format_weather(parsed_data)
        print(formatted_weather)
    except (ConfigurationError, ApiError, NetworkError, ParsingError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
