
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
REQUEST_TIMEOUT = 15


class WeatherError(Exception):
    """Base exception for WeatherWise errors."""


class InvalidCityError(WeatherError):
    """Raised when a city cannot be found."""


class WeatherConnectionError(WeatherError):
    """Raised when Open-Meteo cannot be reached."""


class WeatherDataError(WeatherError):
    """Raised when returned weather data is incomplete."""


@dataclass(frozen=True)
class Location:
    name: str
    country: str
    latitude: float
    longitude: float


def _get_json(url: str, params: dict[str, Any]) -> dict[str, Any]:
    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise WeatherConnectionError(
            "I could not connect to the weather service."
        ) from exc

    try:
        data = response.json()
    except ValueError as exc:
        raise WeatherDataError(
            "The weather service returned an unreadable response."
        ) from exc

    if not isinstance(data, dict):
        raise WeatherDataError("Unexpected response from the weather service.")

    return data


def get_coordinates(city: str) -> Location:
    clean_city = city.strip()
    if not clean_city:
        raise InvalidCityError("Please enter a city name.")

    data = _get_json(
        GEOCODING_URL,
        {
            "name": clean_city,
            "count": 1,
            "language": "en",
            "format": "json",
        },
    )

    results = data.get("results")
    if not results:
        raise InvalidCityError(f"I could not find a city called '{clean_city}'.")

    result = results[0]
    try:
        return Location(
            name=str(result["name"]),
            country=str(result.get("country", "")),
            latitude=float(result["latitude"]),
            longitude=float(result["longitude"]),
        )
    except (KeyError, TypeError, ValueError) as exc:
        raise WeatherDataError("Incomplete location information was returned.") from exc


def interpret_weather_code(code: int) -> str:
    descriptions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Foggy",
        48: "Foggy with frost",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Heavy drizzle",
        56: "Light freezing drizzle",
        57: "Heavy freezing drizzle",
        61: "Light rain",
        63: "Moderate rain",
        65: "Heavy rain",
        66: "Light freezing rain",
        67: "Heavy freezing rain",
        71: "Light snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",
        77: "Snow grains",
        80: "Light rain showers",
        81: "Moderate rain showers",
        82: "Heavy rain showers",
        85: "Light snow showers",
        86: "Heavy snow showers",
        95: "Thunderstorm",
        96: "Thunderstorm with light hail",
        99: "Thunderstorm with heavy hail",
    }
    return descriptions.get(code, "Unknown weather condition")


def get_weather(city: str) -> dict[str, Any]:
    location = get_coordinates(city)

    data = _get_json(
        FORECAST_URL,
        {
            "latitude": location.latitude,
            "longitude": location.longitude,
            "current": (
                "temperature_2m,apparent_temperature,relative_humidity_2m,"
                "precipitation,rain,weather_code,wind_speed_10m"
            ),
            "timezone": "auto",
        },
    )

    current = data.get("current")
    if not isinstance(current, dict):
        raise WeatherDataError("Current weather information is unavailable.")

    required = {
        "temperature_2m",
        "apparent_temperature",
        "relative_humidity_2m",
        "precipitation",
        "rain",
        "weather_code",
        "wind_speed_10m",
    }
    if not required.issubset(current):
        raise WeatherDataError("Incomplete weather information was returned.")

    return {
        "city": location.name,
        "country": location.country,
        "temperature": current["temperature_2m"],
        "feels_like": current["apparent_temperature"],
        "humidity": current["relative_humidity_2m"],
        "precipitation": current["precipitation"],
        "rainfall": current["rain"],
        "wind_speed": current["wind_speed_10m"],
        "weather_code": current["weather_code"],
        "condition": interpret_weather_code(int(current["weather_code"])),
        "time": current.get("time", ""),
    }