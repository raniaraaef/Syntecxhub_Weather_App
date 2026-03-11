from flask import Flask, render_template_string, request, jsonify
import json
from datetime import datetime

app = Flask(__name__)

# Mock weather database
WEATHER_DATA = {
    'london': {'name': 'London', 'temp': 15, 'description': 'partly cloudy', 'humidity': 65, 'windSpeed': 12, 'feelsLike': 13, 'pressure': 1013, 'icon': '⛅'},
    'new york': {'name': 'New York', 'temp': 22, 'description': 'sunny', 'humidity': 55, 'windSpeed': 8, 'feelsLike': 21, 'pressure': 1015, 'icon': '☀️'},
    'tokyo': {'name': 'Tokyo', 'temp': 18, 'description': 'rainy', 'humidity': 80, 'windSpeed': 15, 'feelsLike': 16, 'pressure': 1010, 'icon': '🌧️'},
    'paris': {'name': 'Paris', 'temp': 17, 'description': 'cloudy', 'humidity': 70, 'windSpeed': 10, 'feelsLike': 15, 'pressure': 1012, 'icon': '☁️'},
    'dubai': {'name': 'Dubai', 'temp': 35, 'description': 'hot and sunny', 'humidity': 45, 'windSpeed': 5, 'feelsLike': 38, 'pressure': 1008, 'icon': '🌞'},
}

FORECAST_DATA = [
    {'day': 'Mon', 'temp': 16, 'icon': '⛅'},
    {'day': 'Tue', 'temp': 18, 'icon': '☀️'},
    {'day': 'Wed', 'temp': 14, 'icon': '🌧️'},
    {'day': 'Thu', 'temp': 17, 'icon': '⛅'},
    {'day': 'Fri', 'temp': 19, 'icon': '☀️'}
]

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Weather App - Python Flask</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: linear-gradient(135deg, #2193b0 0%, #6dd5ed 100%); min-height: 100vh; padding: 20px; }
        .container { max-width: 500px; margin: 0 auto; background: rgba(255, 255, 255, 0.95); border-radius: 20px; padding: 30px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); }
        h1 { color: #2193b0; text-align: center; margin-bottom: 25px; }
        .search-box { display: flex; gap: 10px; margin-bottom: 30px; }
        .search-box input { flex: 1; padding: 12px 15px; border: 2px solid #ddd; border-radius: 10px; font-size: 16px; }
        .search-box input:focus { outline: none; border-color: #2193b0; }
        .search-box button { padding: 12px 25px; background: #2193b0; color: white; border: none; border-radius: 10px; cursor: pointer; font-size: 16px; font-weight: bold; }
        .search-box button:hover { background: #1a7a8f; }
        .loading { text-align: center; color: #666; font-size: 18px; padding: 20px; }
        .error { background: #f8d7da; color: #721c24; padding: 15px; border-radius: 10px; text-align: center; margin: 20px 0; }
        .weather-info { text-align: center; }
        .weather-icon { font-size: 80px; margin: 20px 0; }
        .temperature { font-size: 48px; font-weight: bold; color: #333; margin: 10px 0; }
        .description { font-size: 24px; color: #666; text-transform: capitalize; margin: 10px 0; }
        .city-name { font-size: 28px; color: #2193b0; font-weight: bold; margin-bottom: 10px; }
        .details { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 30px; }
        .detail-box { background: #f0f8ff; padding: 15px; border-radius: 10px; }
        .detail-box h3 { color: #666; font-size: 14px; margin-bottom: 5px; }
        .detail-box p { color: #333; font-size: 20px; font-weight: bold; }
        .forecast { margin-top: 30px; }
        .forecast h2 { color: #2193b0; margin-bottom: 15px; font-size: 22px; }
        .forecast-items { display: flex; gap: 10px; overflow-x: auto; }
        .forecast-item { background: #f0f8ff; padding: 15px; border-radius: 10px; min-width: 100px; text-align: center; }
        .forecast-item .day { color: #666; font-size: 14px; margin-bottom: 5px; }
        .forecast-item .icon { font-size: 32px; margin: 5px 0; }
        .forecast-item .temp { color: #333; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🌤️ Weather App (Python Flask)</h1>
        <form id="searchForm" class="search-box">
            <input type="text" id="cityInput" placeholder="Enter city name..." value="London">
            <button type="submit">Search</button>
        </form>
        <div id="loading" class="loading" style="display:none;">Loading weather data...</div>
        <div id="error" class="error" style="display:none;"></div>
        <div id="weatherInfo" style="display:none;">
            <div class="weather-info">
                <div class="city-name" id="cityName"></div>
                <div class="weather-icon" id="weatherIcon"></div>
                <div class="temperature" id="temperature"></div>
                <div class="description" id="description"></div>
                <div class="details">
                    <div class="detail-box"><h3>Feels Like</h3><p id="feelsLike"></p></div>
                    <div class="detail-box"><h3>Humidity</h3><p id="humidity"></p></div>
                    <div class="detail-box"><h3>Wind Speed</h3><p id="windSpeed"></p></div>
                    <div class="detail-box"><h3>Pressure</h3><p id="pressure"></p></div>
                </div>
            </div>
            <div class="forecast">
                <h2>5-Day Forecast</h2>
                <div class="forecast-items" id="forecastItems"></div>
            </div>
        </div>
    </div>
    <script>
        async function searchWeather(city) {
            document.getElementById('loading').style.display = 'block';
            document.getElementById('error').style.display = 'none';
            document.getElementById('weatherInfo').style.display = 'none';
            try {
                const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
                const data = await response.json();
                if (data.error) {
                    document.getElementById('error').textContent = data.error;
                    document.getElementById('error').style.display = 'block';
                } else {
                    displayWeather(data);
                }
            } catch (error) {
                document.getElementById('error').textContent = 'Failed to fetch weather data';
                document.getElementById('error').style.display = 'block';
            }
            document.getElementById('loading').style.display = 'none';
        }
        function displayWeather(data) {
            document.getElementById('cityName').textContent = data.weather.name;
            document.getElementById('weatherIcon').textContent = data.weather.icon;
            document.getElementById('temperature').textContent = data.weather.temp + '°C';
            document.getElementById('description').textContent = data.weather.description;
            document.getElementById('feelsLike').textContent = data.weather.feelsLike + '°C';
            document.getElementById('humidity').textContent = data.weather.humidity + '%';
            document.getElementById('windSpeed').textContent = data.weather.windSpeed + ' km/h';
            document.getElementById('pressure').textContent = data.weather.pressure + ' hPa';
            document.getElementById('forecastItems').innerHTML = data.forecast.map(f => 
                `<div class="forecast-item"><div class="day">${f.day}</div><div class="icon">${f.icon}</div><div class="temp">${f.temp}°C</div></div>`
            ).join('');
            document.getElementById('weatherInfo').style.display = 'block';
        }
        document.getElementById('searchForm').addEventListener('submit', (e) => {
            e.preventDefault();
            searchWeather(document.getElementById('cityInput').value);
        });
        searchWeather('London');
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/weather')
def get_weather():
    city = request.args.get('city', '').lower()
    if city in WEATHER_DATA:
        return jsonify({'weather': WEATHER_DATA[city], 'forecast': FORECAST_DATA})
    return jsonify({'error': f'City not found. Try: {", ".join([c.title() for c in WEATHER_DATA.keys()])}'}), 404

if __name__ == '__main__':
    print("Weather App running on http://127.0.0.1:5002")
    app.run(debug=True, port=5002)
