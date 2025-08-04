# weather_app/src/weather_app/weather_client.py
import requests
from weather_app.exceptions import ApiError, NetworkError


class WeatherClient:
    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"

    def get_coordinates(self, city: str) -> dict:
        """
        Gets the latitude and longitude for a given city.

        Args:
            city: The name of the city.

        Raises:
            ApiError: If the API returns an error.
            NetworkError: If a network error occurs.

        Returns:
            A dictionary containing the latitude and longitude.
        """
        params = {"name": city, "count": 1, "language": "en", "format": "json"}
        try:
            response = requests.get(self.geocoding_url, params=params)
            response.raise_for_status()
            data = response.json()
            if not data.get("results"):
                raise ApiError(f"City not found: {city}")
            return data["results"][0]
        except requests.exceptions.HTTPError as http_err:
            raise ApiError("API server error") from http_err
        except requests.exceptions.RequestException as req_err:
            raise NetworkError("A network error occurred.") from req_err

    def fetch_weather(self, city: str) -> dict:
        """
        Fetches weather data for a given city from the Open-Meteo API.

        Args:
            city: The name of the city.

        Raises:
            ApiError: If the API returns an error.
            NetworkError: If a network error occurs.

        Returns:
            A dictionary containing the weather data.
        """
        coordinates = self.get_coordinates(city)
        params = {
            "latitude": coordinates["latitude"],
            "longitude": coordinates["longitude"],
            "current_weather": True,
        }
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as http_err:
            raise ApiError("API server error") from http_err
        except requests.exceptions.RequestException as req_err:
            raise NetworkError("A network error occurred.") from req_err
