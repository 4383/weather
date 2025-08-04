# weather_app/tests/test_weather_client.py
import pytest
import requests
import requests_mock
from weather_app.exceptions import ApiError, NetworkError
from weather_app.weather_client import WeatherClient


def test_get_coordinates_success():
    """
    Test that get_coordinates returns the expected data on a successful API call.
    """
    city = "TestCity"
    expected_data = {"results": [{"latitude": 12.34, "longitude": 56.78}]}

    client = WeatherClient()

    with requests_mock.Mocker() as m:
        m.get(
            f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json",
            json=expected_data,
            status_code=200,
        )
        coordinates = client.get_coordinates(city)
        assert coordinates == expected_data["results"][0]


def test_get_coordinates_handles_404_error():
    """
    Test that get_coordinates raises ApiError on a 404 response.
    """
    city = "UnknownCity"

    client = WeatherClient()

    with requests_mock.Mocker() as m:
        m.get(
            f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json",
            json={"results": []},
            status_code=200,
        )
        with pytest.raises(ApiError, match=f"City not found: {city}"):
            client.get_coordinates(city)


def test_fetch_weather_success():
    """
    Test that fetch_weather returns the expected data on a successful API call.
    """
    city = "TestCity"
    coordinates = {"latitude": 12.34, "longitude": 56.78}
    expected_data = {"current_weather": {"temperature": 25.0}}

    client = WeatherClient()

    with requests_mock.Mocker() as m:
        m.get(
            f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json",
            json={"results": [coordinates]},
            status_code=200,
        )
        m.get(
            f"https://api.open-meteo.com/v1/forecast?latitude={coordinates['latitude']}&longitude={coordinates['longitude']}&current_weather=True",
            json=expected_data,
            status_code=200,
        )
        weather_data = client.fetch_weather(city)
        assert weather_data == expected_data


def test_fetch_weather_handles_500_error():
    """
    Test that fetch_weather raises ApiError on a 500 response.
    """
    city = "TestCity"
    coordinates = {"latitude": 12.34, "longitude": 56.78}

    client = WeatherClient()

    with requests_mock.Mocker() as m:
        m.get(
            f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json",
            json={"results": [coordinates]},
            status_code=200,
        )
        m.get(
            f"https://api.open-meteo.com/v1/forecast?latitude={coordinates['latitude']}&longitude={coordinates['longitude']}&current_weather=True",
            status_code=500,
        )
        with pytest.raises(ApiError, match="API server error"):
            client.fetch_weather(city)


def test_fetch_weather_handles_network_error():
    """
    Test that fetch_weather raises NetworkError on a network error.
    """
    city = "TestCity"
    coordinates = {"latitude": 12.34, "longitude": 56.78}

    client = WeatherClient()

    with requests_mock.Mocker() as m:
        m.get(
            f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json",
            json={"results": [coordinates]},
            status_code=200,
        )
        m.get(
            f"https://api.open-meteo.com/v1/forecast?latitude={coordinates['latitude']}&longitude={coordinates['longitude']}&current_weather=True",
            exc=requests.exceptions.ConnectionError,
        )
        with pytest.raises(NetworkError, match="A network error occurred."):
            client.fetch_weather(city)
