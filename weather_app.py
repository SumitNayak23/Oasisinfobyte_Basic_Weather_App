"""Simple command-line weather app using OpenWeatherMap API."""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

API_URL = "http://api.openweathermap.org/data/2.5/weather"
ENV_API_KEY = "OPENWEATHER_API_KEY"


def get_api_key():
    api_key = os.getenv(ENV_API_KEY)
    if api_key:
        return api_key.strip()

    print("OpenWeatherMap API key not found in environment variables.")
    print(f"Set {ENV_API_KEY}=<your_api_key> or enter it now.")
    api_key = input("Enter your OpenWeatherMap API key: ").strip()
    if not api_key:
        print("API key is required to fetch weather data.")
        sys.exit(1)
    return api_key


def build_query(location, api_key, units="metric"):
    location = location.strip()
    if not location:
        raise ValueError("Location cannot be empty.")

    params = {
        "appid": api_key,
        "units": units,
    }

    # Allow ZIP codes, city names, or city,country codes.
    if location.replace(" ", "").isdigit():
        params["zip"] = location
    else:
        params["q"] = location

    return API_URL + "?" + urllib.parse.urlencode(params)


def fetch_weather(location, units="metric"):
    api_key = get_api_key()
    url = build_query(location, api_key, units)

    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = response.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        if error.code == 401:
            raise RuntimeError("Unauthorized: check your API key.")
        elif error.code == 404:
            raise RuntimeError("Location not found. Try a city name or ZIP code.")
        else:
            raise RuntimeError(f"HTTP error {error.code}: {error.reason}")
    except urllib.error.URLError as error:
        raise RuntimeError(f"Network error: {error.reason}")

    parsed = json.loads(data)
    if parsed.get("cod") not in (200, "200"):
        message = parsed.get("message", "Unknown error")
        raise RuntimeError(f"Weather API error: {message}")

    return parsed


def format_weather(data, units="metric"):
    weather = data["weather"][0]
    main = data["main"]
    wind = data.get("wind", {})
    sys_data = data.get("sys", {})

    temp_unit = "°C" if units == "metric" else "°F"

    lines = [
        f"Location: {data.get('name', 'Unknown')}, {sys_data.get('country', '')}".strip(", "),
        f"Condition: {weather.get('description', 'N/A').title()}",
        f"Temperature: {main.get('temp', 'N/A')} {temp_unit}",
        f"Feels like: {main.get('feels_like', 'N/A')} {temp_unit}",
        f"Humidity: {main.get('humidity', 'N/A')}%",
        f"Pressure: {main.get('pressure', 'N/A')} hPa",
        f"Wind speed: {wind.get('speed', 'N/A')} m/s",
    ]

    return "\n".join(lines)


def prompt_location():
    location = input("Enter a city name or ZIP code: ").strip()
    if not location:
        raise ValueError("Please enter a valid city name or ZIP code.")
    return location


def prompt_units():
    choice = input("Choose temperature units: 1) Celsius 2) Fahrenheit [1]: ").strip()
    if choice == "2":
        return "imperial"
    return "metric"


def main():
    print("Weather App")
    print("-----------")
    print("Fetch current weather by city name or ZIP code.")

    try:
        location = prompt_location()
        units = prompt_units()
        data = fetch_weather(location, units)
        print("\nCurrent weather:\n")
        print(format_weather(data, units))
    except ValueError as error:
        print(f"Input error: {error}")
        sys.exit(1)
    except RuntimeError as error:
        print(f"Error: {error}")
        sys.exit(1)
    except Exception as error:
        print(f"Unexpected error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
