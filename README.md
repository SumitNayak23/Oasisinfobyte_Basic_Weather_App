# Weather App

A beginner-friendly Python command-line weather app that fetches current weather data for a user-specified location using the OpenWeatherMap API.

## Features

- Accepts city names or ZIP codes as input
- Displays current temperature, humidity, pressure, wind speed, and weather conditions
- Supports Celsius and Fahrenheit units
- Handles invalid input and network/API errors gracefully
- Uses only Python standard library modules (`urllib`, `json`, `os`, `sys`)

## Requirements

- Python 3.8 or later
- An OpenWeatherMap API key

## Setup

1. Sign up at https://openweathermap.org/ and create a free API key.
2. Set the API key in your environment:

```powershell
setx OPENWEATHER_API_KEY "your_api_key_here"
```

3. Restart your terminal or shell so the environment variable is available.

## Usage

1. Open a terminal in the project folder.
2. Run the weather app:

```powershell
python weather_app.py
```

3. When prompted, enter a location such as:

- `London`
- `New York`
- `90210`

4. Choose the temperature unit:

- `1` for Celsius
- `2` for Fahrenheit

## Example

```text
Weather App
-----------
Fetch current weather by city name or ZIP code.
Enter a city name or ZIP code: London
Choose temperature units: 1) Celsius 2) Fahrenheit [1]: 1

Current weather:

Location: London, GB
Condition: Light Rain
Temperature: 13.2 °C
Feels like: 12.8 °C
Humidity: 82%
Pressure: 1012 hPa
Wind speed: 4.1 m/s
```

## Notes

- If you do not want to set the environment variable, the app will ask for the API key at runtime.
- This project is ideal for beginners learning API calls, JSON parsing, and input validation in Python.
