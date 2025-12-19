import requests
import os
from dotenv import load_dotenv

load_dotenv()

def get_weather(city):
    api_key = os.getenv("OPEN_WEATHER_API_KEY")
    
    if not api_key:
        return
    
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        if response.status_code == 200:
            weather = data['weather'][0]['description']
            temp = data['main']['temp']
            return f"Weather in {city}: {weather}, Temperature: {temp}°C"
        else:
            return f"Could not find weather for '{city}'. Please check the city name."
    except:
        return "Error getting weather data. Please check your internet connection."