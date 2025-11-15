"""
Enhanced Agent A with AI Integration (Bonus Feature)
This version can use GPT/Claude API for advanced natural language understanding
"""

import os
import json
from typing import List, Dict, Any
from agent_a import AgentA


class EnhancedAgentA(AgentA):
    """
    Enhanced Coordinator Agent with AI-powered natural language understanding
    
    This agent can optionally use OpenAI or Anthropic APIs for better
    task decomposition and natural language processing.
    """
    
    def __init__(self, agent_b, ai_api_key: str = None, ai_provider: str = "openai"):
        """
        Initialize Enhanced Agent A
        
        Args:
            agent_b: Instance of AgentB
            ai_api_key: API key for AI service (OpenAI or Anthropic)
            ai_provider: "openai" or "anthropic"
        """
        super().__init__(agent_b)
        self.ai_api_key = ai_api_key
        self.ai_provider = ai_provider
        self.use_ai = ai_api_key is not None
        
        if self.use_ai:
            print(f"✨ AI Enhancement enabled with {ai_provider.upper()} API")
    
    def break_down_request_with_ai(self, request: str) -> List[Dict[str, Any]]:
        """
        Use AI to break down complex requests into tasks
        
        Args:
            request: User's natural language request
            
        Returns:
            List of task dictionaries
        """
        if not self.use_ai:
            return super().break_down_request(request)
        
        try:
            # Prepare prompt for AI
            prompt = f"""Analyze this user request and break it into specific tasks.
            
User Request: "{request}"

Available task types:
1. fetch_weather - Get weather for a city (params: city)
2. summarize_weather - Create weather summary (no params)
3. fetch_time - Get current time (params: location)
4. format_time - Format time nicely (no params)
5. calculate - Perform math calculation (params: expression)
6. format_result - Format calculation result (no params)
7. general_query - Handle general questions (params: query)

Return a JSON array of tasks. Example:
[
  {{"task_type": "fetch_weather", "params": {{"city": "New York"}}, "description": "Get weather"}},
  {{"task_type": "summarize_weather", "params": {{}}, "description": "Summarize weather"}}
]

Return ONLY the JSON array, no other text."""

            if self.ai_provider == "openai":
                tasks = self._call_openai_api(prompt)
            elif self.ai_provider == "anthropic":
                tasks = self._call_anthropic_api(prompt)
            else:
                raise ValueError(f"Unknown AI provider: {self.ai_provider}")
            
            if tasks:
                print(f"✨ AI parsed {len(tasks)} tasks from request")
                return tasks
            
        except Exception as e:
            print(f"⚠️  AI parsing failed ({e}), using rule-based fallback")
        
        # Fallback to rule-based approach
        return super().break_down_request(request)
    
    def _call_openai_api(self, prompt: str) -> List[Dict[str, Any]]:
        """
        Call OpenAI API for task decomposition
        
        Args:
            prompt: Prompt for the AI
            
        Returns:
            List of tasks
        """
        import requests
        
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {self.ai_api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-3.5-turbo",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.3,
                "max_tokens": 500
            },
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            content = result['choices'][0]['message']['content'].strip()
            
            # Extract JSON from response
            if content.startswith('['):
                return json.loads(content)
            
        return None
    
    def _call_anthropic_api(self, prompt: str) -> List[Dict[str, Any]]:
        """
        Call Anthropic API for task decomposition
        
        Args:
            prompt: Prompt for the AI
            
        Returns:
            List of tasks
        """
        import requests
        
        response = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": self.ai_api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json"
            },
            json={
                "model": "claude-3-5-sonnet-20241022",
                "max_tokens": 1000,
                "messages": [{"role": "user", "content": prompt}]
            },
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            content = result['content'][0]['text'].strip()
            
            # Extract JSON from response
            if content.startswith('['):
                return json.loads(content)
            
        return None
    
    def generate_smart_summary(self, data: Dict[str, Any]) -> str:
        """
        Use AI to generate intelligent summaries
        
        Args:
            data: Data to summarize
            
        Returns:
            AI-generated summary
        """
        if not self.use_ai:
            return super().format_weather_response([str(data)])
        
        try:
            prompt = f"""Create a brief, friendly summary of this data:

{json.dumps(data, indent=2)}

Keep it concise (2-3 sentences) and user-friendly."""

            if self.ai_provider == "openai":
                summary = self._get_openai_text(prompt)
            else:
                summary = self._get_anthropic_text(prompt)
            
            if summary:
                return summary
                
        except Exception as e:
            print(f"⚠️  AI summary failed ({e})")
        
        return str(data)
    
    def _get_openai_text(self, prompt: str) -> str:
        """Get text response from OpenAI"""
        import requests
        
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {self.ai_api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-3.5-turbo",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
                "max_tokens": 200
            },
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content'].strip()
        
        return None
    
    def _get_anthropic_text(self, prompt: str) -> str:
        """Get text response from Anthropic"""
        import requests
        
        response = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": self.ai_api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json"
            },
            json={
                "model": "claude-3-5-sonnet-20241022",
                "max_tokens": 500,
                "messages": [{"role": "user", "content": prompt}]
            },
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            return result['content'][0]['text'].strip()
        
        return None


# Example usage
if __name__ == "__main__":
    from agent_b import AgentB
    
    # Check for AI API key
    openai_key = os.environ.get('OPENAI_API_KEY')
    anthropic_key = os.environ.get('ANTHROPIC_API_KEY')
    
    agent_b = AgentB()
    
    if openai_key:
        agent_a = EnhancedAgentA(agent_b, ai_api_key=openai_key, ai_provider="openai")
    elif anthropic_key:
        agent_a = EnhancedAgentA(agent_b, ai_api_key=anthropic_key, ai_provider="anthropic")
    else:
        print("No AI API key found. Using rule-based agent.")
        from agent_a import AgentA
        agent_a = AgentA(agent_b)
    
    # Test
    result = agent_a.process_request("Get weather in Paris and tell me if I need an umbrella")
    print(result)
