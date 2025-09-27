# weather_gui.py
import requests
import tkinter as tk
from tkinter import messagebox

# Your API key
API_KEY = "cc09475961f0c43fb6d4071c6f7e101c"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    """Fetch weather data for a given city using OpenWeather API."""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        main = data['main']
        weather = data['weather'][0]['description']
        temp = main['temp']
        feels_like = main['feels_like']
        humidity = main['humidity']
        return f"Weather in {city}:\n{weather}\nTemp: {temp}°C (Feels like {feels_like}°C)\nHumidity: {humidity}%"
    else:
        return None

def show_weather():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return

    weather = get_weather(city)
    if weather:
        result_label.config(text=weather)
    else:
        messagebox.showerror("Error", f"Could not fetch weather for {city}")

# GUI Setup
root = tk.Tk()
root.title("Weather App")
root.geometry("400x300")

city_label = tk.Label(root, text="Enter City:", font=("Arial", 12))
city_label.pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 14))
city_entry.pack(pady=5)

get_btn = tk.Button(root, text="Get Weather", font=("Arial", 12), command=show_weather)
get_btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=20)

root.mainloop()
