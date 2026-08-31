# Travel Planning AI Agent System
This is a simple AI-powered travel planning system built with CrewAI framework that helps plan your travel based on your preferences and budget.
## Features
The system consists of 4 specialized AI agents:
1. **Location Expert** - Finds suitable destinations based on climate preferences
2. **Transport Expert** - Finds optimal flight options with routes, airlines, and costs
3. **Hotel Expert** - Finds cost-effective hotels within your budget
4. **Manager** - Coordinates all agents and consolidates recommendations

## Requirements
- Python 3.8+
- OpenAI API Key
- UV package manager
- Internet connection
## Installation
### Quick Setup (Recommended)
1. Clone or download this project to your local machine
2. Run the `uv sync`
3. Create the .env file and add your OpenAI API key: `OPENAI_API_KEY=your_actual_api_key_here`

## Usage
### Custom Input
You can modify the user_input variable in the main() function in 'main.py to customize your travel request.
#### Example input format:
"Hey plan my travel this August, where climate is bit cold so I can enjoy the winter.
I prefer to travel during nights i.e after 6PM, I can stay for maximum of 4 nights and my budget is 6000 SGD"
## Input Parameters
When making a travel request, include these preferences:
- **Travel Month**: When you want to travel (e.g., "August")
- **CLimate Preference**: What weather you prefer (e.g., "cold climate", "winter")
-**Flight Timing**: Preferred
departure time (e.g., "after 6PM", "night flights")
- **Duration**: Maximum number of nights (e.g., "4 nights")
- **Budget**: Total budget in SGD (e.g., "6000 SGD"')
## Execution
- In shell execute`uv run main.py`
## Expected Output
The system will provide you with 2 complete travel options, each including:
- Destination (City and Country)
- Flight details (Airline, Flight number, Route, Cost, Timing)
- Hotel details (Name, Address, Per night cost)
- Total estimated cost
## Example Output
Based on the inputs provided:
Below are the 2 destinations that might suit you:
1. Melbourne - Australia,
Book Jetstar - Flight number JQ7, from Changi to Melbourne on Date 15-Aug-2026,
Hotel - Crown Towers Melbourne, Southbank Address, per night cost 400
2. Cape Town - South Africa, Book Singapore Airlines - Flight number SQ474, from Changi to Cape Town on Date 16-Aug-2026, Hotel - The Table Bay Hotel, V&A Waterfront Address, per night cost 350 SGD
## Cost Optimization
- Uses GPT-3.5-turbo model for cost-effectiveness
Simple architecture to minimize API calls
- Each agent interacts with the manager exactly once to reduce
costs

## Project structure
```
multi_agent_ai/ 
|-- README.md
|-- agents.py
|-- logs.txt
|-- main.py
|-- pyproject.toml
|-- tasks.py
`-- uv.lock
```




##### Un related
- `git clone https://github.com/infiniflow/ragflow.git`
- `update docker/.env  set DOC_ENGINE to opensearch`
- `cd ragflow/ragflow_deps`
- `uv run python3 download_deps.py`
- `docker build -f Dockerfile -t infiniflow/ragflow_deps .`
- `cd ..`
- `docker build -f Dockerfile_base -t infiniflow/ragflow-base:v2.1 .`
- `docker build -f Dockerfile -t infiniflow/ragflow:nightly .`
- `cd ragflow/docker`
- `docker-compose-macos.yml change >> platform: linux/amd64 to platform: linux/arm64`

- `check if docker/nginx/ragflow.conf has become a folder , if yes make it as docker/nginx/ragflow.conf , like defined in docker-compose-macos.yml line 21`

- `python3 -c "import nltk; nltk.download('punkt_tab')" && python -m nltk.downloader wordnet`

- `docker compose -f docker-compose-macos.yml up -d`

- `docker compose -f docker-compose-macos.yml down `
