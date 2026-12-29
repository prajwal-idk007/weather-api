# Weather Scripts

## Description

This project has two small Python scripts that show weather information using online weather APIs. `weather.py` shows the current weather in Mangaluru and does not need any API key. `weather_bonus.py` asks you to enter a city name and shows its weather using the OpenWeatherMap API.

## APIs and Endpoints Used

- Open-Meteo Forecast API (used in `weather.py`, no API key needed): `https://api.open-meteo.com/v1/forecast`
- OpenWeatherMap Current Weather API (used in `weather_bonus.py`, API key required): `https://api.openweathermap.org/data/2.5/weather`

## Features

- `weather.py` gets live weather for Mangaluru from Open-Meteo and prints the time, temperature, humidity and wind speed.
- `weather_bonus.py` asks for a city name, gets the current weather from OpenWeatherMap and prints the city, temperature and weather description.
- Both scripts use the `requests` library to call the APIs.
- `weather_bonus.py` reads its API key from a `.env` file using `python-dotenv`, so the key is not written in the code.

## Setup Steps

These are the commands I used on my laptop which has Fedora KDE Plasma. On other operating systems they may be different.

1. Check that Python 3 is installed:

   ```bash
   python3 --version
   ```

   If it is not installed, run `sudo dnf install python3` on Fedora, or download it from [python.org](https://www.python.org/downloads/).

2. Clone the repo and go inside (if you already have the folder, just run `cd weather-api`):

   ```bash
   git clone https://github.com/prajwal-idk007/weather-api.git
   cd weather-api
   ```

3. Create a virtual environment and activate it:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Only for `weather_bonus.py`, create a `.env` file from `.env.example`:

   ```bash
   cp .env.example .env
   ```

   Open `.env` and replace `your_key` with your OpenWeatherMap API key. You can get a free key from [openweathermap.org](https://openweathermap.org/api). Do not upload `.env` to GitHub, it is already in `.gitignore`.

6. Run the first script:

   ```bash
   python3 weather.py
   ```

   It prints the current weather for Mangaluru.

7. Run the bonus script:

   ```bash
   python3 weather_bonus.py
   ```

   Type a city name when it asks, for example `Mangaluru`, and press Enter.

## Settings

| Setting | Default value | What it does |
|---|---|---|
| `OPENWEATHER_API_KEY` | `your_key` | API key used by `weather_bonus.py` to get weather data from OpenWeatherMap. Put it in `.env`. `weather.py` does not need any setting. |

## Project Structure

```text
weather-api/
  weather.py         shows current weather in Mangaluru (no API key needed)
  weather_bonus.py   asks for a city and shows its weather (needs API key)
  requirements.txt   Python packages needed by both scripts
  .env.example       example .env file
  .gitignore         ignores .env, .venv and __pycache__
  README.md          this file
```

`.env` is created on your machine for `weather_bonus.py` and is not uploaded to Git.
