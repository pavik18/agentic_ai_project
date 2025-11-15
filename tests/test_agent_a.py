"""
Unit tests for Agent A (Coordinator Agent)
"""

import unittest
from unittest.mock import Mock, MagicMock
import sys
sys.path.insert(0, '..')

from agent_a import AgentA


class TestAgentA(unittest.TestCase):
    """Test cases for Agent A functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.mock_agent_b = Mock()
        self.agent_a = AgentA(self.mock_agent_b)
    
    def test_extract_city_explicit(self):
        """Test city extraction with explicit city name"""
        request = "Get the weather in London"
        city = self.agent_a.extract_city(request)
        self.assertEqual(city, "London")
    
    def test_extract_city_default(self):
        """Test city extraction with no city mentioned"""
        request = "What's the weather?"
        city = self.agent_a.extract_city(request)
        self.assertEqual(city, "New York")  # Default
    
    def test_extract_calculation(self):
        """Test mathematical expression extraction"""
        request = "Calculate 25 * 4"
        expression = self.agent_a.extract_calculation(request)
        self.assertIn("25", expression)
        self.assertIn("*", expression)
        self.assertIn("4", expression)
    
    def test_break_down_weather_request(self):
        """Test breaking down a weather request into tasks"""
        request = "Get the weather in Paris and summarize it"
        tasks = self.agent_a.break_down_request(request)
        
        # Should have 2 tasks: fetch and summarize
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0]['task_type'], 'fetch_weather')
        self.assertEqual(tasks[1]['task_type'], 'summarize_weather')
    
    def test_break_down_calculation_request(self):
        """Test breaking down a calculation request"""
        request = "Calculate 10 + 5"
        tasks = self.agent_a.break_down_request(request)
        
        # Should have 2 tasks: calculate and format
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0]['task_type'], 'calculate')
        self.assertEqual(tasks[1]['task_type'], 'format_result')
    
    def test_delegate_tasks(self):
        """Test task delegation to Agent B"""
        # Mock Agent B response
        self.mock_agent_b.execute_task.return_value = {
            'status': 'success',
            'task_type': 'fetch_weather',
            'data': 'Weather data'
        }
        
        tasks = [
            {'task_type': 'fetch_weather', 'params': {'city': 'Paris'}, 'description': 'Test'}
        ]
        
        results = self.agent_a.delegate_tasks(tasks)
        
        # Verify Agent B was called
        self.mock_agent_b.execute_task.assert_called_once()
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['status'], 'success')
    
    def test_compile_response_success(self):
        """Test compiling successful results"""
        results = [
            {'status': 'success', 'data': 'Result 1'},
            {'status': 'success', 'data': 'Result 2'}
        ]
        
        response = self.agent_a.compile_response("test request", results)
        
        self.assertIsInstance(response, str)
        self.assertIn('Result 1', response)
        self.assertIn('Result 2', response)
    
    def test_compile_response_with_error(self):
        """Test compiling results with errors"""
        results = [
            {'status': 'success', 'data': 'Success data'},
            {'status': 'error', 'error': 'Something went wrong'}
        ]
        
        response = self.agent_a.compile_response("test request", results)
        
        self.assertIn('Error', response)


if __name__ == '__main__':
    unittest.main()
