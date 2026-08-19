"""WeatherWise - local command-line chatbot."""

from __future__ import annotations

import random
import re

from weather import (
    InvalidCityError,
    WeatherConnectionError,
    WeatherDataError,
    get_weather,
)

MAX_USER_INTERACTIONS = 10

GREETINGS = {
    "hi",
    "hello",
    "hey",
    "hiya",
    "good morning",
    "good afternoon",
    "good evening",
}

FAREWELLS = {
    "bye",
    "goodbye",
    "see you",
    "see you later",
    "good night",
    "thanks",
    "thank you",
}

IDENTITY_QUESTIONS = {
    "who are you",
    "what are you",
    "what is your name",
    "whats your name",
    "are you a chatbot",
}

HELP_QUESTIONS = {
    "help",
    "what can you do",
    "how can you help",
    "what do you do",
}

WEATHER_WORDS = {
    "weather",
    "temperature",
    "rain",
    "rainfall",
    "humidity",
    "wind",
    "windy",
    "sunny",
    "cloudy",
    "cold",
    "hot",
    "forecast",
}

FUNNY_COMMENTS = {
    "clear": [
        "The sky has apparently remembered how to be blue. ☀️",
        "The sun is showing off again.",
        "Excellent weather for pretending you enjoy outdoor activities.",
    ],
    "cloud": [
        "The clouds are working overtime today. ☁️",
        "The sky has selected its grey outfit.",
        "The sun is hiding behind a very large curtain.",
    ],
    "rain": [
        "The clouds have chosen violence. Bring an umbrella. 🌧️",
        "Free car wash weather, whether you asked for it or not.",
        "The sky is leaking again.",
    ],
    "snow": [
        "The weather has activated winter decoration mode. ❄️",
        "Tiny frozen confetti is falling from the sky.",
        "Good news for snowmen. Less good news for your shoes.",
    ],
    "fog": [
        "Visibility is playing hide-and-seek today. 🌫️",
        "The city has enabled mystery mode.",
        "The clouds have come down for a closer look.",
    ],
    "storm": [
        "The sky is being unnecessarily dramatic. ⛈️",
        "Nature has turned the volume up.",
        "Probably not the best time for a metal umbrella.",
    ],
    "default": [
        "Weather: because the sky always needs an opinion.",
        "Mother Nature has submitted today's update.",
        "The atmosphere is doing atmospheric things.",
    ],
}


def normalize_text(text: str) -> str:
    """Normalize input for simple intent matching."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s,'-]", "", text)
    return re.sub(r"\s+", " ", text)


def extract_city(message: str) -> str | None:
    """Extract a city from common weather-question patterns."""
    patterns = [
        r"\bweather\s+(?:in|for|at)\s+(.+)",
        r"\btemperature\s+(?:in|for|at)\s+(.+)",
        r"\brain(?:ing|fall)?\s+(?:in|for|at)\s+(.+)",
        r"\bhumidity\s+(?:in|for|at)\s+(.+)",
        r"\bwind(?:\s+speed)?\s+(?:in|for|at)\s+(.+)",
        r"\b(?:in|for|at)\s+([a-zA-ZÀ-ÿ\s,.'-]+)",
    ]

    for pattern in patterns:
        match = re.search(pattern, message, re.IGNORECASE)
        if not match:
            continue

        city = re.sub(
            r"\b(today|now|currently|please|right now)\b",
            "",
            match.group(1),
            flags=re.IGNORECASE,
        )
        city = re.sub(r"\s+", " ", city).strip(" ?!.,")
        if city:
            return city.title()

    return None


def looks_like_weather_question(message: str) -> bool:
    """Return True when the message contains a weather-related keyword."""
    words = set(normalize_text(message).split())
    return bool(words.intersection(WEATHER_WORDS))


def weather_emoji(condition: str) -> str:
    """Return an emoji matching the weather condition."""
    condition = condition.lower()
    if "thunder" in condition:
        return "⛈️"
    if "snow" in condition:
        return "❄️"
    if "rain" in condition or "drizzle" in condition:
        return "🌧️"
    if "fog" in condition:
        return "🌫️"
    if "cloud" in condition or "overcast" in condition:
        return "☁️"
    if "clear" in condition:
        return "☀️"
    return "🌤️"


def funny_weather_comment(condition: str) -> str:
    """Pick a small weather-related joke."""
    condition = condition.lower()
    if "thunder" in condition:
        category = "storm"
    elif "snow" in condition:
        category = "snow"
    elif "rain" in condition or "drizzle" in condition:
        category = "rain"
    elif "fog" in condition:
        category = "fog"
    elif "cloud" in condition or "overcast" in condition:
        category = "cloud"
    elif "clear" in condition:
        category = "clear"
    else:
        category = "default"
    return random.choice(FUNNY_COMMENTS[category])


def format_number(value: object, decimals: int = 1) -> str:
    """Format numeric API values safely."""
    try:
        return f"{float(value):.{decimals}f}"
    except (TypeError, ValueError):
        return "N/A"


def create_weather_response(city: str) -> str:
    """Fetch weather data and build a console-friendly response."""
    weather = get_weather(city)
    location = weather["city"]
    if weather["country"]:
        location += f", {weather['country']}"

    condition = weather["condition"]
    emoji = weather_emoji(condition)

    return (
        f"{emoji} Current weather in {location}\n"
        f"Temperature: {format_number(weather['temperature'])} °C\n"
        f"Feels like: {format_number(weather['feels_like'])} °C\n"
        f"Condition: {condition}\n"
        f"Wind speed: {format_number(weather['wind_speed'])} km/h\n"
        f"Humidity: {format_number(weather['humidity'], 0)}%\n"
        f"Rainfall: {format_number(weather['rainfall'])} mm\n"
        f"Total precipitation: {format_number(weather['precipitation'])} mm\n"
        f"{funny_weather_comment(condition)}"
    )


def process_message(message: str) -> tuple[str, bool]:
    """Process a user message and return (response, should_exit)."""
    normalized = normalize_text(message)

    if not normalized:
        return "Please type a message. Even the clouds gave me something.", False

    if normalized in GREETINGS:
        return random.choice(
            [
                "Hello! 👋 Which city's weather should I investigate?",
                "Hi! 🌤️ Name a city and I will question the atmosphere.",
                "Hey there! Tell me a city and I will consult the clouds.",
            ]
        ), False

    if any(
        normalized == phrase or normalized.startswith(f"{phrase} ")
        for phrase in FAREWELLS
    ):
        return random.choice(
            [
                "Goodbye! 👋 May your skies be clear and your Wi-Fi stable.",
                "See you later! Remember: umbrellas are cheaper than regret.",
                "Bye! 🌈 Come back when the sky starts acting suspicious.",
            ]
        ), True

    if normalized in IDENTITY_QUESTIONS:
        return (
            "I am WeatherWise, a friendly weather chatbot built with Python "
            "and Open-Meteo. I read the sky so you do not have to. 🌤️",
            False,
        )

    if normalized in HELP_QUESTIONS:
        return (
            "Ask me for the current weather in a city.\n"
            "Examples:\n"
            "  - Weather in Berlin\n"
            "  - Temperature in Madrid\n"
            "  - Is it raining in London?\n"
            "  - Humidity in Rome\n"
            "  - Wind speed in Paris",
            False,
        )

    city = extract_city(message)

    if city is None and not looks_like_weather_question(message):
        if 1 <= len(normalized.split()) <= 4:
            city = message.strip().title()
        else:
            return (
                "I specialize in current weather information. "
                "Ask something like 'Weather in Berlin'.",
                False,
            )

    if city is None:
        return (
            "Which city should I check? My crystal ball only accepts geographical input. 🔮",
            False,
        )

    try:
        return create_weather_response(city), False
    except InvalidCityError:
        return (
            f"I could not find {city}. Please check the spelling. "
            "Even my clouds need a valid address.",
            False,
        )
    except WeatherConnectionError:
        return (
            "I could not reach the weather service. "
            "Please check your internet connection and try again.",
            False,
        )
    except WeatherDataError:
        return (
            "Weather data is temporarily unavailable. "
            "The atmosphere is refusing to comment.",
            False,
        )


def print_welcome() -> None:
    """Display the local application's welcome message."""
    print("=" * 62)
    print("🌤️  WeatherWise - Local Python Chatbot")
    print("Current weather with a small chance of jokes")
    print("=" * 62)
    print("Type 'help' for examples or 'bye' to exit.\n")


def main() -> None:
    """Run the command-line chatbot."""
    print_welcome()

    interactions = 0
    while interactions < MAX_USER_INTERACTIONS:
        remaining = MAX_USER_INTERACTIONS - interactions
        try:
            message = input(f"You ({remaining} left): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nWeatherWise: Goodbye! 👋")
            return

        if not message:
            print("WeatherWise: Please enter a message.\n")
            continue

        interactions += 1
        response, should_exit = process_message(message)
        print(f"\nWeatherWise:\n{response}\n")

        if should_exit:
            return

    print("You have reached the 10-interaction limit.")
    print("Restart the program to begin a new conversation.")


if __name__ == "__main__":
    main()
