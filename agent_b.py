"""
Agent B: Executor Agent
Responsible for:
- Executing specific tasks delegated by Agent A
- Fetching data from external APIs
- Performing calculations and data processing
- Returning structured results
"""

import requests
from datetime import datetime
from typing import Dict, Any
import json


class AgentB:
    """
    Executor Agent that performs specific tasks
    """
    
    def __init__(self, weather_api_key: str = None):
        """
        Initialize Agent B with necessary API keys
        
        Args:
            weather_api_key: OpenWeatherMap API key (optional)
        """
        self.weather_api_key = weather_api_key
        self.last_weather_data = None
    
    def execute_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a task based on task type
        
        Args:
            task: Task dictionary with type and parameters
            
        Returns:
            Result dictionary with status and data
        """
        print(f"  🔧 Agent B: Executing '{task['task_type']}'")
        
        task_type = task['task_type']
        params = task.get('params', {})
        
        # Route to appropriate handler
        handlers = {
            'fetch_weather': self.fetch_weather,
            'summarize_weather': self.summarize_weather,
            'fetch_time': self.fetch_time,
            'format_time': self.format_time,
            'calculate': self.calculate,
            'format_result': self.format_result,
            'general_query': self.general_query
        }
        
        handler = handlers.get(task_type, self.unknown_task)
        
        try:
            result = handler(params)
            return {
                'status': 'success',
                'task_type': task_type,
                'data': result
            }
        except Exception as e:
            print(f"  ❌ Agent B: Error - {str(e)}")
            return {
                'status': 'error',
                'task_type': task_type,
                'error': str(e)
            }
    
    def fetch_weather(self, params: Dict[str, Any]) -> str:
        """
        Fetch weather data from OpenWeatherMap API or mock data
        
        Args:
            params: Dictionary with 'city' key
            
        Returns:
            Formatted weather string
        """
        city = params.get('city', 'New York')
        
        print(f"  🔧 Agent B: Fetching weather for {city}...")
        
        # If API key is provided, use real API
        if self.weather_api_key:
            try:
                url = f"http://api.openweathermap.org/data/2.5/weather"
                response = requests.get(url, params={
                    'q': city,
                    'appid': self.weather_api_key,
                    'units': 'metric'
                }, timeout=5)
                
                if response.status_code == 200:
                    data = response.json()
                    self.last_weather_data = data
                    
                    temp = data['main']['temp']
                    feels_like = data['main']['feels_like']
                    description = data['weather'][0]['description']
                    humidity = data['main']['humidity']
                    wind_speed = data['wind']['speed']
                    
                    weather_info = (
                        f"Weather in {city}:\n"
                        f"🌡️ Temperature: {temp}°C (Feels like {feels_like}°C)\n"
                        f"☁️ Conditions: {description.capitalize()}\n"
                        f"💧 Humidity: {humidity}%\n"
                        f"💨 Wind Speed: {wind_speed} m/s"
                    )
                    
                    return weather_info
            except Exception as e:
                print(f"  ⚠️ Agent B: API call failed ({e}), using mock data")
        
        # Mock weather data (fallback or when no API key)
        mock_data = {
            'New York': {'temp': 15, 'feels_like': 13, 'desc': 'partly cloudy', 'humidity': 65, 'wind': 4.5},
            'London': {'temp': 12, 'feels_like': 10, 'desc': 'rainy', 'humidity': 80, 'wind': 6.2},
            'Paris': {'temp': 14, 'feels_like': 12, 'desc': 'clear sky', 'humidity': 55, 'wind': 3.8},
            'Tokyo': {'temp': 18, 'feels_like': 17, 'desc': 'sunny', 'humidity': 60, 'wind': 2.5},
        }
        
        data = mock_data.get(city, mock_data['New York'])
        
        self.last_weather_data = {
            'main': {'temp': data['temp'], 'feels_like': data['feels_like'], 'humidity': data['humidity']},
            'weather': [{'description': data['desc']}],
            'wind': {'speed': data['wind']}
        }
        
        weather_info = (
            f"Weather in {city}:\n"
            f"🌡️ Temperature: {data['temp']}°C (Feels like {data['feels_like']}°C)\n"
            f"☁️ Conditions: {data['desc'].capitalize()}\n"
            f"💧 Humidity: {data['humidity']}%\n"
            f"💨 Wind Speed: {data['wind']} m/s"
        )
        
        return weather_info
    
    def summarize_weather(self, params: Dict[str, Any]) -> str:
        """
        Create a natural language summary of weather data
        
        Args:
            params: Empty dict (uses last fetched weather data)
            
        Returns:
            Weather summary string
        """
        if not self.last_weather_data:
            return "No weather data available to summarize."
        
        data = self.last_weather_data
        temp = data['main']['temp']
        description = data['weather'][0]['description']
        humidity = data['main']['humidity']
        
        # Generate summary based on conditions
        if temp > 25:
            temp_desc = "warm"
        elif temp > 15:
            temp_desc = "mild"
        elif temp > 5:
            temp_desc = "cool"
        else:
            temp_desc = "cold"
        
        if humidity > 70:
            humidity_desc = "humid"
        elif humidity > 50:
            humidity_desc = "comfortable humidity"
        else:
            humidity_desc = "dry"
        
        summary = (
            f"📝 Summary: It's {temp_desc} today with {description}. "
            f"The conditions are {humidity_desc}. "
        )
        
        # Add recommendations
        if temp < 10:
            summary += "Dress warmly!"
        elif temp > 25:
            summary += "Stay hydrated!"
        elif 'rain' in description.lower():
            summary += "Don't forget your umbrella!"
        else:
            summary += "Enjoy your day!"
        
        return summary
    
    def fetch_time(self, params: Dict[str, Any]) -> str:
        """
        Fetch current time
        
        Args:
            params: Dictionary with optional 'location' key
            
        Returns:
            Current time string
        """
        location = params.get('location', 'Local')
        current_time = datetime.now()
        
        return f"{current_time.strftime('%H:%M:%S')}"
    
    def format_time(self, params: Dict[str, Any]) -> str:
        """
        Format time in a friendly way
        
        Args:
            params: Empty dict
            
        Returns:
            Formatted time string
        """
        current_time = datetime.now()
        formatted = current_time.strftime('%I:%M %p on %B %d, %Y')
        
        return f"The current time is {formatted}"
    
    def calculate(self, params: Dict[str, Any]) -> str:
        """
        Perform mathematical calculation
        
        Args:
            params: Dictionary with 'expression' key
            
        Returns:
            Calculation result
        """
        expression = params.get('expression', '0')
        
        # Safe evaluation (restricted to basic math)
        try:
            # Replace common math terms
            expression = expression.replace('×', '*').replace('÷', '/')
            
            # Only allow numbers, operators, and spaces
            allowed_chars = set('0123456789+-*/(). ')
            if not all(c in allowed_chars for c in expression):
                raise ValueError("Invalid characters in expression")
            
            result = eval(expression)
            self.last_calculation = {'expression': expression, 'result': result}
            
            return str(result)
        except Exception as e:
            return f"Calculation error: {str(e)}"
    
    def format_result(self, params: Dict[str, Any]) -> str:
        """
        Format calculation result nicely
        
        Args:
            params: Empty dict
            
        Returns:
            Formatted result string
        """
        if hasattr(self, 'last_calculation'):
            calc = self.last_calculation
            return f"{calc['expression']} = {calc['result']}"
        return "No calculation to format"
    
    def general_query(self, params: Dict[str, Any]) -> str:
        """
        Handle general queries (simple rule-based)
        
        Args:
            params: Dictionary with 'query' key
            
        Returns:
            Response string
        """
        query = params.get('query', '').lower()
        
        if 'hello' in query or 'hi' in query:
            return "Hello! How can I help you today?"
        elif 'help' in query:
            return "I can help you with weather, time, and calculations!"
        else:
            return "I'm a simple agent. I can help with weather, time, and calculations."
    
    def unknown_task(self, params: Dict[str, Any]) -> str:
        """
        Handle unknown task types
        
        Args:
            params: Task parameters
            
        Returns:
            Error message
        """
        return "Unknown task type. I can only handle weather, time, and calculations."
