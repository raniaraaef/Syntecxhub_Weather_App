# Weather App

A weather forecasting application that displays current weather conditions and 5-day forecast for various cities.

## Features

- ✅ Search weather by city name
- ✅ Display current temperature and conditions
- ✅ Show humidity, wind speed, pressure, and feels-like temperature
- ✅ 5-day weather forecast
- ✅ Error handling for invalid cities
- ✅ Responsive design with gradient background
- ✅ Weather icons for visual representation

## Technologies

### Python Flask Version
- Python 3.7+
- Flask framework
- Mock weather data (simulates API)

### React Version (HTML)
- React 18 with Hooks (useState, useEffect)
- Vanilla JavaScript
- Mock API simulation

## Running the App

### Python Flask Version
```bash
# Install dependencies
pip install flask

# Run the application
python app.py

# Open browser
http://127.0.0.1:5002
```

### React Version
Simply open `weather-app.html` in your web browser.

## Available Cities

- London
- New York
- Tokyo
- Paris
- Dubai

## Project Structure

```
weather-app/
├── app.py              # Python Flask backend
├── weather-app.html    # React standalone version
└── README.md           # This file
```

## API Endpoints (Python Version)

- `GET /` - Main application page
- `GET /api/weather?city=<city_name>` - Get weather data for a city

## Usage

1. Enter a city name in the search box
2. Click "Search" or press Enter
3. View current weather conditions
4. Scroll down to see 5-day forecast

## Note

This app uses mock data for demonstration purposes. To use real weather data, integrate with a weather API like:
- OpenWeatherMap API
- WeatherAPI
- AccuWeather API
