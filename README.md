# LLM-as-API-With-Langchain-And-FastAPI

A small demo project exposing language model endpoints via FastAPI. The API uses OpenRouter's GPT-OSS-20B model for essay generation and Ollama's `llama3.2` model for poem/rap generation. A small Streamlit `client.py` is provided to call the API.

## Project structure

- `app.py` — FastAPI application that exposes the routes used by the client.
- `client.py` — Simple Streamlit client that calls the API endpoints.
- `requirements.txt` — Python dependencies.

## Models

- Essay: OpenRouter `gpt-oss-20b` (configured through `ChatOpenAI` in `app.py`, using `OPENROUTER_API_KEY`).
- Poem/Rap: Ollama `llama3.2` (requires local Ollama server, default URL `http://localhost:11434`).

## Prerequisites

- Python 3.10+ (project was developed with a conda env available at `C:/Users/supra/anaconda3/envs/langchain` — adjust as needed).
- If you use Ollama locally, make sure the Ollama server is running and the `llama3.2` model is available.
- An OpenRouter API key (or `OPENAI_API_KEY` fallback) set in environment or a `.env` file.

## Environment variables

You can set environment variables in a `.env` file at the project root (the project uses `python-dotenv`):

```
OPENROUTER_API_KEY=sk-....
# optional
OLLAMA_URL=http://localhost:11434
```

Or in PowerShell temporarily for a session:

```powershell
$env:OPENROUTER_API_KEY = "your_key_here"
$env:OLLAMA_URL = "http://localhost:11434"
```

## Install dependencies

Use the project's Python environment. Example using the configured environment from this workspace (adjust if you're using a different interpreter):

```powershell
# If you want to use the conda env shown in this workspace
C:/Users/supra/anaconda3/envs/langchain/python.exe -m pip install -r "d:\Practice Codes\Gen Ai\API\requirements.txt"
```

Or if your environment is already active:

```powershell
pip install -r requirements.txt
```

If you see `ModuleNotFoundError` for `langchain.prompts`, installing the `requirements.txt` as shown above should resolve it.

## Run the API server

There are two equivalent ways to run the API depending on how you prefer to start it:

- Using `python` (the file uses `uvicorn.run` when executed directly):

```powershell
# From project folder
C:/Users/supra/anaconda3/envs/langchain/python.exe app.py
# or if your env is active
python app.py
```

- Or using `uvicorn` directly:

```powershell
uvicorn app:app --host 127.0.0.1 --port 8000
```

The API exposes the following routes (via `langserve`/`add_routes` wiring in `app.py`):

- `/essay/invoke` — generates a short note using OpenRouter GPT-OSS-20B.
- `/poem/invoke` — generates a rap/poem using `llama3.2` via Ollama.

(There is also an `/openai` route wired by default by `add_routes` depending on `app.py` configuration.)

## Run the Streamlit client

```powershell
streamlit run client.py
```

The client will call the local API endpoints at `http://localhost:8000`.

## Quick curl examples

Essay (OpenRouter):

```powershell
curl -X POST "http://localhost:8000/essay/invoke" -H "Content-Type: application/json" -d "{\"input\": {\"topic\": \"AI tools\"}}"
```

Poem (Ollama):

```powershell
curl -X POST "http://localhost:8000/poem/invoke" -H "Content-Type: application/json" -d "{\"input\": {\"topic\": \"space travel\"}}"
```

## Troubleshooting

- ModuleNotFoundError: `langchain.prompts` — run `pip install -r requirements.txt` in the correct environment.
- `OPENROUTER_API_KEY` missing — set it in `.env` or environment before starting the server.
- Ollama request errors — ensure local Ollama server is running and `ollama3.2` (or `llama3.2`) is installed/available. Confirm `OLLAMA_URL` if you run Ollama on a non-default host/port.

## Notes

- This repository intentionally uses `ChatOpenAI` configured to point to OpenRouter's API (model `gpt-oss-20b`). If you prefer a direct HTTP implementation (no LangChain), you can replace `langchain` usage with direct `requests` calls.
- Keep secrets (API keys) out of version control.
