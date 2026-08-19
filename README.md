# WeatherWise - Local Python Version

WeatherWise is a simple command-line weather chatbot written in Python. It runs locally in a terminal and uses the free **Open-Meteo** APIs to retrieve current weather information for a city.

No API key is required.

## Features

- Runs as normal Python code in a terminal (no Streamlit required)
- Accepts city names and simple natural-language weather questions
- Shows current temperature and feels-like temperature
- Shows weather condition, wind speed, humidity, rainfall, and total precipitation
- Handles invalid city names and connection/data errors
- Includes greetings, help, goodbye messages, and light weather-related humour
- Limits each session to 10 user interactions

## Project files

```text
weather_chatbot/
├── app.py
├── weather.py
├── requirements.txt
└── README.md
```

- `app.py` - command-line chatbot and conversation logic
- `weather.py` - Open-Meteo API communication and weather-data processing
- `requirements.txt` - required third-party Python package
- `README.md` - setup and run instructions

## Requirements

- Python 3.10 or newer
- Internet connection (weather data is retrieved from Open-Meteo)

## Installation

### 1. Open a terminal in the project folder

Windows PowerShell example:

```powershell
cd C:\path\to\weather_chatbot
```

macOS/Linux example:

```bash
cd /path/to/weather_chatbot
```

### 2. Optional: create a virtual environment

Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

On some macOS/Linux systems, use:

```bash
python3 -m pip install -r requirements.txt
```

## Run the chatbot

Windows:

```powershell
python app.py
```

macOS/Linux (if `python` points to Python 2 or is unavailable):

```bash
python3 app.py
```

## Example conversation

```text
You (10 left): hello
WeatherWise:
Hello! Which city's weather should I investigate?

You (9 left): weather in Berlin
WeatherWise:
Current weather in Berlin, Germany
Temperature: ... °C
Feels like: ... °C
Condition: ...
Wind speed: ... km/h
Humidity: ...%
Rainfall: ... mm
Total precipitation: ... mm
```

You can also try:

```text
Berlin
Weather in Paris
Temperature in Madrid
Is it raining in London?
Humidity in Rome
Wind speed in Warsaw
Who are you?
help
bye
```

## APIs used

WeatherWise uses these Open-Meteo endpoints:

- Geocoding: `https://geocoding-api.open-meteo.com/v1/search`
- Current weather/forecast: `https://api.open-meteo.com/v1/forecast`

Official documentation: https://open-meteo.com/en/docs

## Notes

The program needs an active internet connection. If Open-Meteo is temporarily unavailable, WeatherWise will show a connection or weather-data error instead of crashing.
