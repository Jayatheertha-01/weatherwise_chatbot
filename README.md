# WeatherWise - Weather Chatbot

WeatherWise is a simple weather chatbot developed using **Python** and **Streamlit**. It runs locally as a web application and uses the free **Open-Meteo API** to retrieve current weather information for a user-specified city.

No API key is required.

## Features

- Interactive Streamlit chatbot interface
- Retrieves current weather for cities
- Displays temperature and feels-like temperature
- Displays weather condition
- Displays wind speed, humidity, rainfall, and precipitation
- Handles invalid city names and API connection errors
- Responds to greetings, help, identity questions, and farewells
- Includes light weather-related humour
- Limits each conversation to 10 user interactions

## Project Structure

```text
weather_chatbot/
├── app.py
├── weather.py
├── requirements.txt
└── README.md
```

### Files

- `app.py` - Streamlit interface and chatbot conversation logic
- `weather.py` - Open-Meteo API communication and weather-data processing
- `requirements.txt` - Python dependencies required to run the project
- `README.md` - Project information and setup instructions

## Requirements

- Python 3.10 or newer
- Internet connection

## Installation

### 1. Open a terminal in the project folder

Windows PowerShell:

```powershell
cd path\to\weather_chatbot
```

macOS/Linux:

```bash
cd /path/to/weather_chatbot
```

### 2. Install the required packages

```bash
python -m pip install -r requirements.txt
```

## Run WeatherWise

Start the Streamlit application with:

```bash
python -m streamlit run app.py
```

Streamlit should automatically open WeatherWise in your default web browser.

If the browser does not open automatically, visit:

```text
http://localhost:8501
```

## Example Questions

You can try messages such as:

```text
Hello
Who are you?
What can you do?
Weather in Berlin
Temperature in Madrid
Is it raining in London?
Humidity in Rome
Wind speed in Paris
Bye
```

## APIs Used

WeatherWise uses the free Open-Meteo services:

- Geocoding API: `https://geocoding-api.open-meteo.com/v1/search`
- Forecast API: `https://api.open-meteo.com/v1/forecast`
- Documentation: `https://open-meteo.com/en/docs`

## Troubleshooting

If Streamlit is not recognized as a command, run the application using:

```bash
python -m streamlit run app.py
```

Make sure the dependencies have first been installed using:

```bash
python -m pip install -r requirements.txt
```

The application requires an active internet connection to retrieve weather information from Open-Meteo.

## Technology Stack

- Python
- Streamlit
- Requests
- Open-Meteo API
