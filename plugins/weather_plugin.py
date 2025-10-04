"""
C.O.R.T.E.X. Weather Plugin
Weather information and forecasts
"""

import requests
import os
from typing import Dict, Any
from dotenv import load_dotenv

def register_intents():
    """Register weather-related intents"""
    return {
        'weather_current': {
            'patterns': [
                r'\\b(current weather|weather now|what\'s the weather)\\b',
                r'\\b(temperature|how hot|cold)\\b'
            ],
            'handler': _handle_current_weather,
            'description': 'Get current weather information'
        },
        'weather_forecast': {
            'patterns': [
                r'\\b(weather forecast|forecast|tomorrow weather)\\b',
                r'\\b(rain|sunny|cloudy|snow)\\b'
            ],
            'handler': _handle_weather_forecast,
            'description': 'Get weather forecast'
        }
    }

def _handle_current_weather(command: str) -> str:
    """Handle current weather requests"""
    try:
        # Load API key
        load_dotenv('config/config.env')
        api_key = os.getenv('WEATHER_API_KEY')
        
        if not api_key or api_key == 'your_weather_api_key_here':
            return "Weather API key not configured. Please add your OpenWeatherMap API key to config/config.env"
        
        # Get weather data (using London as default for demo)
        url = f"http://api.openweathermap.org/data/2.5/weather?q=London&appid={api_key}&units=metric"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            temp = data['main']['temp']
            description = data['weather'][0]['description']
            humidity = data['main']['humidity']
            
            return f"Current weather in London: {temp}°C, {description}, humidity {humidity}%"
        else:
            return "Unable to fetch weather data. Please check your API key."
            
    except Exception as e:
        return f"Weather service unavailable: {str(e)}"

def _handle_weather_forecast(command: str) -> str:
    """Handle weather forecast requests"""
    try:
        load_dotenv('config/config.env')
        api_key = os.getenv('WEATHER_API_KEY')
        
        if not api_key or api_key == 'your_weather_api_key_here':
            return "Weather API key not configured. Please add your OpenWeatherMap API key to config/config.env"
        
        # Get forecast data
        url = f"http://api.openweathermap.org/data/2.5/forecast?q=London&appid={api_key}&units=metric"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            forecasts = data['list'][:3]  # Next 3 forecasts
            
            forecast_text = "Weather forecast for London:"
            for forecast in forecasts:
                time = forecast['dt_txt']
                temp = forecast['main']['temp']
                desc = forecast['weather'][0]['description']
                forecast_text += f"\\n{time}: {temp}°C, {desc}"
            
            return forecast_text
        else:
            return "Unable to fetch forecast data. Please check your API key."
            
    except Exception as e:
        return f"Weather forecast unavailable: {str(e)}"
