"""
Unit tests for Agent B (Executor Agent)
"""

import unittest
from unittest.mock import Mock, patch
import sys
sys.path.insert(0, '..')

from agent_b import AgentB


class TestAgentB(unittest.TestCase):
    """Test cases for Agent B functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.agent_b = AgentB()
    
    def test_calculate_addition(self):
        """Test basic addition calculation"""
        task = {
            'task_type': 'calculate',
            'params': {'expression': '5 + 3'}
        }
        
        result = self.agent_b.execute_task(task)
        
        self.assertEqual(result['status'], 'success')
        self.assertEqual(result['data'], '8')
    
    def test_calculate_multiplication(self):
        """Test multiplication calculation"""
        task = {
            'task_type': 'calculate',
            'params': {'expression': '7 * 6'}
        }
        
        result = self.agent_b.execute_task(task)
        
        self.assertEqual(result['status'], 'success')
        self.assertEqual(result['data'], '42')
    
    def test_fetch_weather_mock_data(self):
        """Test weather fetching with mock data (no API key)"""
        task = {
            'task_type': 'fetch_weather',
            'params': {'city': 'New York'}
        }
        
        result = self.agent_b.execute_task(task)
        
        self.assertEqual(result['status'], 'success')
        self.assertIn('New York', result['data'])
        self.assertIn('Temperature', result['data'])
    
    def test_summarize_weather_with_data(self):
        """Test weather summarization"""
        # First fetch weather to populate data
        fetch_task = {
            'task_type': 'fetch_weather',
            'params': {'city': 'London'}
        }
        self.agent_b.execute_task(fetch_task)
        
        # Now summarize
        summary_task = {
            'task_type': 'summarize_weather',
            'params': {}
        }
        
        result = self.agent_b.execute_task(summary_task)
        
        self.assertEqual(result['status'], 'success')
        self.assertIn('Summary', result['data'])
    
    def test_summarize_weather_without_data(self):
        """Test weather summarization without prior data"""
        task = {
            'task_type': 'summarize_weather',
            'params': {}
        }
        
        result = self.agent_b.execute_task(task)
        
        self.assertEqual(result['status'], 'success')
        self.assertIn('No weather data', result['data'])
    
    def test_fetch_time(self):
        """Test time fetching"""
        task = {
            'task_type': 'fetch_time',
            'params': {'location': 'Local'}
        }
        
        result = self.agent_b.execute_task(task)
        
        self.assertEqual(result['status'], 'success')
        self.assertRegex(result['data'], r'\d{2}:\d{2}:\d{2}')
    
    def test_format_time(self):
        """Test time formatting"""
        task = {
            'task_type': 'format_time',
            'params': {}
        }
        
        result = self.agent_b.execute_task(task)
        
        self.assertEqual(result['status'], 'success')
        self.assertIn('current time', result['data'].lower())
    
    def test_unknown_task(self):
        """Test handling of unknown task type"""
        task = {
            'task_type': 'unknown_task',
            'params': {}
        }
        
        result = self.agent_b.execute_task(task)
        
        self.assertEqual(result['status'], 'success')
        self.assertIn('Unknown task', result['data'])
    
    def test_general_query_hello(self):
        """Test general query with greeting"""
        task = {
            'task_type': 'general_query',
            'params': {'query': 'Hello there'}
        }
        
        result = self.agent_b.execute_task(task)
        
        self.assertEqual(result['status'], 'success')
        self.assertIn('Hello', result['data'])
    
    def test_calculate_with_invalid_expression(self):
        """Test calculation with invalid characters"""
        task = {
            'task_type': 'calculate',
            'params': {'expression': '5 + abc'}
        }
        
        result = self.agent_b.execute_task(task)
        
        # Should handle error gracefully
        self.assertEqual(result['status'], 'success')
        self.assertIn('error', result['data'].lower())


if __name__ == '__main__':
    unittest.main()
