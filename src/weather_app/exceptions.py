# weather_app/src/weather_app/exceptions.py


class ConfigurationError(Exception):
    """Custom exception for configuration errors."""

    pass


class ApiError(Exception):
    """Custom exception for API errors."""

    pass


class NetworkError(Exception):
    """Custom exception for network errors."""

    pass


class ParsingError(Exception):
    """Custom exception for parsing errors."""

    pass
