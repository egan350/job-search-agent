# Job Search Agent

A local AI-powered job search assistant built with Python and [llama.cpp](https://github.com/ggml-org/llama.cpp).

The goal of this project is to build an intelligent agent that can search for job opportunities based on user-defined criteria, analyse job descriptions, and identify opportunities that best match a candidate's skills and preferences.

The project uses a locally hosted Large Language Model (LLM), allowing AI-powered processing without relying on paid external LLM APIs.

## Current Features

- Local LLM integration through llama.cpp.
- AI-powered search query generation.
- Structured search plans using Pydantic.
- Web search through the `ddgs` Python package.
- Configurable search backend through environment variables.

## Planned Features

- Extract job descriptions from company websites and job boards.
- Identify relevant skills, technologies, and experience requirements.
- Compare job opportunities against a candidate's CV.
- Rank opportunities based on relevance.
- Store discovered jobs in a local SQLite database.
- Provide a terminal-based interface for managing job searches.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main application language |
| llama.cpp | Local LLM inference |
| Qwen 2.5 Coder 7B | Language model |
| OpenAI Python SDK | Communication with the local LLM server |
| Pydantic | Data validation and structured output |
| DDGS | Web search |
| python-dotenv | Environment configuration |

## Project Structure

```text
job-search-agent/
│
├── app/
│   ├── tools/
│   │   └── web_search.py
│   ├── llm.py
│   ├── planner.py
│   └── schemas.py
│
├── main.py
├── requirements.txt
├── .env
└── .gitignore
```

## Requirements

- Python 3.10+
- llama.cpp
- A compatible GGUF language model
- Git

## Installation

Clone the repository:

```bash
git clone https://github.com/egan350/job-search-agent.git
cd job-search-agent
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```env
# Local LLM
LLM_BASE_URL=http://127.0.0.1:8080/v1
LLM_API_KEY=local
LLM_MODEL=qwen2.5-coder-7b

# Search configuration
SEARCH_BACKEND=auto

# Job search preferences
JOB_POSITION=Software Test Engineer
JOB_LOCATION=Dublin, Ireland
JOB_KEYWORDS=Python,QA,Selenium,Automation
JOB_REMOTE_PREFERENCE=Hybrid or Remote
```

The search backend can be changed depending on availability. For example, `auto` allows DDGS to select an available backend, while `bing` explicitly selects Bing.

## Running the Application

First, start your local llama.cpp server with your chosen GGUF model.

For example:

```bash
llama-server \
    -m /path/to/your/model.gguf \
    --host 127.0.0.1 \
    --port 8080 \
    -c 8192
```

Then, in another terminal, activate your virtual environment and run:

```bash
python main.py
```

The application will generate search queries based on the configured job-search criteria and retrieve matching web search results.

## Development Status

This project is under active development.

The current focus is building the core search functionality before implementing job-page extraction, CV matching, and automated job ranking.

## License

Not yet specified.
