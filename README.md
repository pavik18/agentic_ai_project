# Multi-Agent AI System - Assessment Submission
A multi-agent AI system where two agents (Coordinator and Executor) work together to complete user requests.
## :dart: Project Overview
This project implements a simple multi-agent AI system with:
- **Agent A (Coordinator)**: Analyzes requests, breaks them into tasks, delegates to Agent B
- **Agent B (Executor)**: Performs specific tasks (weather queries, calculations, time operations)
## :clipboard: Requirements Met
:white_check_mark: Two distinct agents with clear roles
:white_check_mark: Programmatic communication between agents
:white_check_mark: End-to-end working demo
:white_check_mark: Modular, readable, documented code
:white_check_mark: Multiple task types (weather, calculations, time)
:white_check_mark: Error handling with graceful fallbacks
:white_check_mark: Comprehensive testing (18 unit tests)
## :rocket: How to Run
### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
### Installation
1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/agentic-ai-project.git
cd agentic-ai-project
```
2. **Install dependencies**
```bash
pip install -r requirements.txt
```
### Running the Application
#### Option 1: Demo Mode (Recommended)
Runs predefined example queries:
```bash
python main.py --demo
```
#### Option 2: Interactive Mode
Type your own queries:
```bash
python main.py
```
Example queries to try:
- `Get the current weather in New York and give me a short summary`
- `Calculate 25 * 4 + 10`
- `What time is it?`
Type `exit` to quit.
#### Option 3: Single Query
Run one query and exit:
```bash
python main.py "Get weather in London"
```
### Running Tests
```bash
cd tests
python test_agent_a.py -v
python test_agent_b.py -v
```
All 18 tests should pass.
## :file_folder: Project Structure
```
agentic_ai_project/
├── main.py              # Main application entry point
├── agent_a.py           # Coordinator Agent (breaks down tasks)
├── agent_b.py           # Executor Agent (performs tasks)
├── requirements.txt     # Python dependencies
├── README.md           # This file
│
├── tests/              # Unit tests
│   ├── test_agent_a.py
│   └── test_agent_b.py
│
└── examples/           # Sample outputs
    └── sample_outputs.txt
```
## :robot_face: Agent Roles
### Agent A - Coordinator
**Responsibilities:**
- Parse natural language requests
- Identify intent and extract entities
- Break requests into smaller tasks
- Delegate tasks to Agent B
- Compile and format final results
### Agent B - Executor
**Responsibilities:**
- Execute specific tasks
- Fetch weather data (from API or mock data)
- Perform calculations
- Get current time
- Return structured results
## :bulb: Design Decisions
1. **Coordinator-Executor Pattern**: Clear separation of concerns allows independent scaling
2. **Task-Based Communication**: Structured data flow makes debugging easy
3. **Mock Data Fallback**: Works without API keys for easy testing
4. **Multiple Interaction Modes**: Demo, interactive, and single-query modes for flexibility
## :bar_chart: Sample Inputs and Outputs
### Example 1: Weather Query
**Input:** `Get the current weather in New York and give me a short summary`
**Output:**
```
Weather in New York:
:thermometer: Temperature: 15°C (Feels like 13°C)
:cloud: Conditions: Partly cloudy
:droplet: Humidity: 65%
:dash: Wind Speed: 4.5 m/s
:memo: Summary: It's cool today with partly cloudy.
The conditions are comfortable humidity. Enjoy your day!
```
### Example 2: Calculation
**Input:** `Calculate 25 * 4 + 10`
**Output:**
```
Calculation Result: 25 * 4 + 10 = 110
```
### Example 3: Time Query
**Input:** `What time is it?`
**Output:**
```
14:30:45 - The current time is 02:30 PM on November 15, 2025
```
## :wrench: How It Works
1. User submits a natural language request
2. **Agent A** analyzes the request and identifies tasks
3. **Agent A** breaks the request into subtasks
4. **Agent A** delegates each task to **Agent B**
5. **Agent B** executes the tasks and returns results
6. **Agent A** compiles the results into a final response
7. User receives the formatted answer
## :test_tube: Testing
The project includes comprehensive unit tests:
- **8 tests for Agent A**: Task decomposition, delegation, response compilation
- **10 tests for Agent B**: Task execution, calculations, weather fetching, error handling
Run tests with:
```bash
cd tests
python test_agent_a.py -v    # 8 tests
python test_agent_b.py -v    # 10 tests
```
## :memo: Dependencies
- **requests** (2.31.0+): For HTTP requests to weather API
All dependencies are listed in `requirements.txt`
## :star2: Features
- :white_check_mark: Multi-agent architecture
- :white_check_mark: Natural language understanding
- :white_check_mark: Task decomposition and delegation
- :white_check_mark: Weather queries with API integration
- :white_check_mark: Mathematical calculations
- :white_check_mark: Time queries
- :white_check_mark: Graceful error handling
- :white_check_mark: Mock data fallback (works without API keys)
- :white_check_mark: Comprehensive testing
- :white_check_mark: Multiple interaction modes
- :white_check_mark: Clean, documented code
## :gear: Configuration (Optional)
To use real weather data, set an OpenWeatherMap API key:
```bash
# Windows
set OPENWEATHER_API_KEY=your_api_key_here
# Mac/Linux
export OPENWEATHER_API_KEY=your_api_key_here
```
Get a free API key at: https://openweathermap.org/api
**Note:** The system works perfectly without an API key using mock weather data!
## :bug: Troubleshooting
**"ModuleNotFoundError: No module named 'requests'"**
```bash
pip install requests
```
**"python: command not found"**
```bash
# Try python3 instead
python3 main.py --demo
```
## :bust_in_silhouette: Author
Created for the Agentic AI Mini-Project assessment.
## :page_facing_up: License
This project is for educational/assessment purposes.
openweathermap.orgopenweathermap.org
Weather API - OpenWeatherMap
Explore OpenWeather's vast range of weather APIs including the versatile One Call API 3.0. Ideal for both
beginners and professionals, our APIs offer current weather, minute-by-minute forecasts, historical data archives, and
future predictions. Access weather data starting from 01-01-1979, global weather maps, solar irradiance predictions, air
pollution data, and more. Our APIs support various formats like JSON, XML, and are ideal for middle-sized projects to
enterprise-level solutions.