"""
Agent A: Coordinator Agent
Responsible for:
- Understanding user requests
- Breaking down requests into smaller tasks
- Delegating tasks to Agent B
- Compiling final results
"""

import json
from typing import List, Dict, Any
import re


class AgentA:
    """
    Coordinator Agent that manages task delegation and orchestration
    """
    
    def __init__(self, agent_b):
        """
        Initialize Agent A with a reference to Agent B
        
        Args:
            agent_b: Instance of AgentB for task delegation
        """
        self.agent_b = agent_b
        self.task_templates = {
            'weather': ['fetch_weather', 'summarize_weather'],
            'time': ['fetch_time', 'format_time'],
            'calculation': ['calculate', 'format_result']
        }
    
    def process_request(self, user_request: str) -> str:
        """
        Main entry point for processing user requests
        
        Args:
            user_request: Natural language user input
            
        Returns:
            Final formatted response
        """
        print(f"\n🤖 Agent A: Processing request: '{user_request}'")
        
        # Step 1: Analyze and break down the request
        tasks = self.break_down_request(user_request)
        print(f"🤖 Agent A: Identified {len(tasks)} tasks")
        
        # Step 2: Execute tasks through Agent B
        results = self.delegate_tasks(tasks)
        
        # Step 3: Compile and format final response
        final_response = self.compile_response(user_request, results)
        
        return final_response
    
    def break_down_request(self, request: str) -> List[Dict[str, Any]]:
        """
        Analyze user request and break it into executable tasks
        
        Args:
            request: User's natural language request
            
        Returns:
            List of task dictionaries
        """
        request_lower = request.lower()
        tasks = []
        
        # Weather-related requests
        if any(word in request_lower for word in ['weather', 'temperature', 'forecast']):
            # Extract city name
            city = self.extract_city(request)
            
            tasks.append({
                'task_type': 'fetch_weather',
                'params': {'city': city},
                'description': f'Fetch weather data for {city}'
            })
            
            if 'summary' in request_lower or 'summarize' in request_lower:
                tasks.append({
                    'task_type': 'summarize_weather',
                    'params': {},
                    'description': 'Create weather summary'
                })
        
        # Time-related requests
        elif any(word in request_lower for word in ['time', 'clock', 'hour']):
            city = self.extract_city(request)
            
            tasks.append({
                'task_type': 'fetch_time',
                'params': {'location': city},
                'description': f'Fetch current time for {city}'
            })
            
            tasks.append({
                'task_type': 'format_time',
                'params': {},
                'description': 'Format time nicely'
            })
        
        # Calculation requests
        elif any(word in request_lower for word in ['calculate', 'compute', 'add', 'subtract', 'multiply', 'divide']):
            expression = self.extract_calculation(request)
            
            tasks.append({
                'task_type': 'calculate',
                'params': {'expression': expression},
                'description': f'Calculate: {expression}'
            })
            
            tasks.append({
                'task_type': 'format_result',
                'params': {},
                'description': 'Format calculation result'
            })
        
        else:
            # Default: treat as information request
            tasks.append({
                'task_type': 'general_query',
                'params': {'query': request},
                'description': 'Process general query'
            })
        
        return tasks
    
    def extract_city(self, request: str) -> str:
        """
        Extract city name from user request
        
        Args:
            request: User request string
            
        Returns:
            City name (default: New York)
        """
        # Simple pattern matching for common cities
        cities = ['new york', 'london', 'paris', 'tokyo', 'sydney', 
                 'berlin', 'mumbai', 'dubai', 'singapore', 'toronto',
                 'los angeles', 'chicago', 'san francisco', 'boston']
        
        request_lower = request.lower()
        for city in cities:
            if city in request_lower:
                return city.title()
        
        # Check for "in [City]" pattern
        match = re.search(r'\bin\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)', request)
        if match:
            return match.group(1)
        
        return "New York"  # Default city
    
    def extract_calculation(self, request: str) -> str:
        """
        Extract mathematical expression from request
        
        Args:
            request: User request string
            
        Returns:
            Mathematical expression
        """
        # Look for numbers and operators
        pattern = r'(\d+\.?\d*)\s*([\+\-\*\/])\s*(\d+\.?\d*)'
        match = re.search(pattern, request)
        
        if match:
            return f"{match.group(1)} {match.group(2)} {match.group(3)}"
        
        return "2 + 2"  # Default calculation
    
    def delegate_tasks(self, tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Delegate tasks to Agent B and collect results
        
        Args:
            tasks: List of task dictionaries
            
        Returns:
            List of result dictionaries
        """
        results = []
        
        for i, task in enumerate(tasks, 1):
            print(f"🤖 Agent A: Delegating task {i}/{len(tasks)}: {task['description']}")
            
            # Send task to Agent B
            result = self.agent_b.execute_task(task)
            results.append(result)
            
            print(f"✅ Agent A: Task {i} completed")
        
        return results
    
    def compile_response(self, original_request: str, results: List[Dict[str, Any]]) -> str:
        """
        Compile task results into final user-facing response
        
        Args:
            original_request: Original user request
            results: List of task results
            
        Returns:
            Formatted final response
        """
        print("🤖 Agent A: Compiling final response...")
        
        response_parts = []
        
        for result in results:
            if result['status'] == 'success':
                response_parts.append(result['data'])
            else:
                response_parts.append(f"Error: {result.get('error', 'Unknown error')}")
        
        # Format the final response
        if 'weather' in original_request.lower():
            final_response = self.format_weather_response(response_parts)
        elif 'time' in original_request.lower():
            final_response = self.format_time_response(response_parts)
        elif 'calculate' in original_request.lower():
            final_response = self.format_calculation_response(response_parts)
        else:
            final_response = "\n".join(response_parts)
        
        return final_response
    
    def format_weather_response(self, parts: List[str]) -> str:
        """Format weather-specific response"""
        return "\n\n".join(parts)
    
    def format_time_response(self, parts: List[str]) -> str:
        """Format time-specific response"""
        return " - ".join(parts)
    
    def format_calculation_response(self, parts: List[str]) -> str:
        """Format calculation-specific response"""
        return f"Calculation Result: {parts[0]}" if parts else "No result available"
