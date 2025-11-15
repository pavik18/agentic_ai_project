"""
Multi-Agent AI System
Main application entry point
"""

import os
import sys
from agent_a import AgentA
from agent_b import AgentB


class MultiAgentSystem:
    """
    Main orchestrator for the multi-agent AI system
    """
    
    def __init__(self, weather_api_key: str = None):
        """
        Initialize the multi-agent system
        
        Args:
            weather_api_key: Optional OpenWeatherMap API key
        """
        print("🚀 Initializing Multi-Agent AI System...")
        
        # Initialize Agent B first (executor)
        self.agent_b = AgentB(weather_api_key=weather_api_key)
        print("✅ Agent B (Executor) initialized")
        
        # Initialize Agent A with reference to Agent B
        self.agent_a = AgentA(agent_b=self.agent_b)
        print("✅ Agent A (Coordinator) initialized")
        
        print("✅ System ready!\n")
    
    def process_request(self, user_request: str) -> str:
        """
        Process a user request through the agent system
        
        Args:
            user_request: Natural language user input
            
        Returns:
            Final response from the agent system
        """
        print("=" * 70)
        print(f"USER REQUEST: {user_request}")
        print("=" * 70)
        
        # Send request to Agent A (coordinator)
        response = self.agent_a.process_request(user_request)
        
        print("=" * 70)
        print("FINAL RESPONSE:")
        print("=" * 70)
        print(response)
        print("=" * 70 + "\n")
        
        return response
    
    def run_interactive_mode(self):
        """
        Run the system in interactive mode for user input
        """
        print("\n" + "="*70)
        print("🤖 MULTI-AGENT AI SYSTEM - INTERACTIVE MODE")
        print("="*70)
        print("\nExamples of what you can ask:")
        print("  • Get the current weather in New York and give me a short summary")
        print("  • What's the weather like in London?")
        print("  • Calculate 25 * 4 + 10")
        print("  • What time is it?")
        print("\nType 'exit' or 'quit' to stop\n")
        
        while True:
            try:
                user_input = input("👤 You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['exit', 'quit', 'q']:
                    print("\n👋 Goodbye!")
                    break
                
                self.process_request(user_input)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}\n")
    
    def run_demo(self):
        """
        Run predefined demo queries to showcase functionality
        """
        print("\n" + "="*70)
        print("🎬 RUNNING DEMO QUERIES")
        print("="*70 + "\n")
        
        demo_queries = [
            "Get the current weather in New York and give me a short summary",
            "What's the weather like in London?",
            "Calculate 15 * 3 + 7",
            "What time is it in Tokyo?",
        ]
        
        for query in demo_queries:
            self.process_request(query)
            input("\nPress Enter to continue to next demo...\n")


def main():
    """
    Main entry point for the application
    """
    # Check for API key in environment variables
    weather_api_key = os.environ.get('OPENWEATHER_API_KEY')
    
    if not weather_api_key:
        print("ℹ️  No OpenWeatherMap API key found. Using mock weather data.")
        print("   To use real weather data, set OPENWEATHER_API_KEY environment variable.\n")
    
    # Initialize the multi-agent system
    system = MultiAgentSystem(weather_api_key=weather_api_key)
    
    # Check command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == '--demo':
            # Run demo mode
            system.run_demo()
        else:
            # Process single query from command line
            query = ' '.join(sys.argv[1:])
            system.process_request(query)
    else:
        # Run interactive mode
        system.run_interactive_mode()


if __name__ == "__main__":
    main()
