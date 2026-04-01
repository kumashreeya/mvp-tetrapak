# Industrial Data Assistant

Natural Language to GraphQL Industrial Data Assistant with Chat UI.

Ask questions about production data in plain English. The system interprets your question, generates a GraphQL query, executes it against the data layer, and returns a clear explanation.

## Architecture

```
User Question → LLM (Ollama) → GraphQL Query → Execute → LLM Interpretation → Response
```

- **Backend**: Python FastAPI + Strawberry GraphQL
- **Frontend**: Next.js + React + Tailwind CSS
- **LLM**: Ollama (local, open-source models)
- **Data Layer**: Abstracted via `DataService` interface (mock data for MVP, swappable for real DB)

## Prerequisites

- Python 3.11+
- Node.js 18+
- [Ollama](https://ollama.ai) installed and running

## Quick Start

### 1. Install Ollama and pull a model

```bash
# Install Ollama (see https://ollama.ai)
ollama pull llama3
```

### 2. Start the backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Optional: copy and edit .env
cp ../.env.example .env

uvicorn main:app --reload --port 8000
```

The GraphQL playground is available at http://localhost:8000/graphql

### 3. Start the frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:3000 in your browser.

### Docker (alternative)

```bash
docker-compose up
# Then pull the model inside the Ollama container:
docker exec -it <ollama-container> ollama pull llama3
```

## Example Questions

- "Show me all machines"
- "What downtime did Filler A3 have?"
- "Show production logs for March 2026"
- "Which machines are currently in maintenance?"
- "What is the efficiency for Machine B1?"

## Project Structure

```
backend/
  main.py              # FastAPI app + /chat endpoint
  config.py            # Settings (Ollama URL, model, etc.)
  data/
    models.py          # Data models (Machine, DowntimeLog, ProductionLog)
    mock_data.py       # Realistic mock industrial data
    data_service.py    # DataService ABC + MockDataService
  schema/
    types.py           # Strawberry GraphQL types
    query.py           # GraphQL resolvers
    schema.py          # Schema assembly + SDL introspection
  llm/
    ollama_client.py   # Ollama HTTP client
    prompt_templates.py # LLM prompts
    graphql_generator.py # NL → GraphQL generation
    result_interpreter.py # Result → explanation

frontend/
  src/
    app/               # Next.js app router pages
    components/        # React components (ChatWindow, Sidebar, etc.)
    hooks/             # useChat hook for state management
    lib/               # API client + TypeScript types
```

## Swapping to a Real Data Source

The `DataService` abstract class in `backend/data/data_service.py` defines the interface:

```python
class DataService(ABC):
    def get_machines(self, status=None) -> list[Machine]: ...
    def get_machine_by_id(self, machine_id) -> Machine | None: ...
    def get_downtime_logs(self, machine_id=None, start_date=None, end_date=None) -> list[DowntimeLog]: ...
    def get_production_logs(self, machine_id=None, start_date=None, end_date=None) -> list[ProductionLog]: ...
```

To connect to a real database or API:
1. Create a new class (e.g., `PostgresDataService`) implementing `DataService`
2. Replace `MockDataService()` with your new service in `backend/main.py`
3. No changes needed to GraphQL resolvers, LLM code, or frontend

## Configuration

Environment variables (set in `.env` or system environment):

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server URL |
| `OLLAMA_MODEL` | `llama3` | Model to use for LLM |
| `BACKEND_PORT` | `8000` | Backend server port |
| `CORS_ORIGINS` | `http://localhost:3000` | Allowed CORS origins |
