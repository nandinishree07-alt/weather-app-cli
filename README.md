# Weather App CLI

A Python command-line weather application using OpenWeatherMap API.

## Features

- Input city name
- Fetch real-time weather data
- Display:
  - Temperature
  - Humidity
  - Weather condition

## Technologies Used

- Python
- requests library
- OpenWeatherMap API

## Project Structure

```text
weather-app-cli
│
├── weather_app.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

### Create Virtual Environment

```bash id="8jlwmw"
python -m venv venv
```

### Activate Virtual Environment

```bash id="4jlwm6"
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash id="9jlwmj"
pip install -r requirements.txt
```

## Run Application

```bash id="4jlwmx"
python weather_app.py
```

## Sample Output

```text id="5jlwm7"
Enter city name: Chennai

🌤 Weather Information
----------------------
📍 City: Chennai
🌡 Temperature: 32°C
💧 Humidity: 70%
☁ Condition: clear sky
```

## Author

Nandini