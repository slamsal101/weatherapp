# weather_cli.py
import requests
import argparse

# Your API key from OpenWeather
API_KEY = "cc09475961f0c43fb6d4071c6f7e101c"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    """Fetch weather data for a given city using OpenWeather API."""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"  # Celsius
    }
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        main = data['main']
        weather = data['weather'][0]['description']
        temp = main['temp']
        feels_like = main['feels_like']
        humidity = main['humidity']
        return f"Weather in {city}:\n- {weather}\n- Temp: {temp}°C (Feels like {feels_like}°C)\n- Humidity: {humidity}%"
    else:
        return f"Error: Could not fetch weather for {city} (Status: {response.status_code})"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Weather App CLI")
    parser.add_argument("city", help="City name to get weather info")
    args = parser.parse_args()

    print(get_weather(args.city))
