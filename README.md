# Weather App

This is a simple command-line application that displays the current weather for a given city.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/weather-app.git
   ```
2. Navigate to the project directory:
   ```bash
   cd weather-app
   ```
3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
4. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```
5. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

To get the current weather for a city, run the following command:

```bash
weather <city_name>
```

Example:
```bash
weather London
```

## Running the tests

To run the tests, run the following command:

```bash
pytest
```

## API

This application uses the [Open-Meteo API](https://open-meteo.com/) to fetch weather data. No API key is required.
