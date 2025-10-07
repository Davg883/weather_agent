# file: tools.py

import requests
import os

def get_current_weather(city: str) -> str:
    """
    Fetches the current weather for a specified city. 
    Use this when a user asks about the weather.
    """
    api_key = os.getenv("WEATHER_API_KEY") # You'd get a free key from a weather service
    if not api_key:
        return "Error: Weather API key is not configured."
    
    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
    try:
        response = requests.get(url)
        response.raise_for_status() # This will raise an error for bad responses
        data = response.json()
        condition = data["current"]["condition"]["text"]
        temp_c = data["current"]["temp_c"]
        return f"The weather in {city} is currently {condition} with a temperature of {temp_c}°C."
    except Exception as e:
        return f"Sorry, I couldn't get the weather for {city}. Error: {e}"