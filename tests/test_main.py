# weather_app/tests/test_main.py
import pytest
from unittest.mock import patch, MagicMock
from weather_app import main
from weather_app.exceptions import ParsingError


def test_parse_weather_data():
    """
    Test that parse_weather_data correctly parses the API response.
    """
    api_data = {
        "current_weather": {
            "temperature": 15.0,
        }
    }
    expected_data = {
        "city": "London",
        "temperature": 15.0,
        "description": "Sunny",
        "humidity": "N/A",
    }
    assert main.parse_weather_data(api_data, "London") == expected_data


def test_parse_weather_data_raises_parsing_error():
    """
    Test that parse_weather_data raises ParsingError on unexpected API response structure.
    """
    api_data = {"invalid": "data"}
    with pytest.raises(
        ParsingError, match="Failed to parse the weather data from the API."
    ):
        main.parse_weather_data(api_data, "London")


@patch("weather_app.main.argparse.ArgumentParser")
@patch("weather_app.main.WeatherClient")
@patch("weather_app.main.format_weather")
def test_main_script_success(mock_format_weather, mock_weather_client, mock_argparse):
    """
    Test the main script's success path.
    """
    # Arrange
    mock_args = MagicMock()
    mock_args.city = "TestCity"
    mock_parser = MagicMock()
    mock_parser.parse_args.return_value = mock_args
    mock_argparse.return_value = mock_parser

    mock_client_instance = MagicMock()
    mock_client_instance.fetch_weather.return_value = {
        "current_weather": {
            "temperature": 20.0,
        }
    }
    mock_weather_client.return_value = mock_client_instance

    mock_format_weather.return_value = "Formatted weather"

    # Act
    with patch("builtins.print") as mock_print:
        main.main()

    # Assert
    mock_argparse.assert_called_once()
    mock_weather_client.assert_called_with()
    mock_client_instance.fetch_weather.assert_called_with("TestCity")
    mock_format_weather.assert_called_with(
        {
            "city": "TestCity",
            "temperature": 20.0,
            "description": "Sunny",
            "humidity": "N/A",
        }
    )
    mock_print.assert_called_with("Formatted weather")
