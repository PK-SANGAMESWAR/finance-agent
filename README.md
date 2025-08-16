# Finance Agent (Multi-Agent with Gemini + YFinance + DuckDuckGo)

## 🚀 Introduction
Finance Agent automates common finance research tasks using a multi-agent setup:
- **Finance AI Agent** for prices, fundamentals, analyst recommendations, and company news.
- **Web Search Agent** for cited web lookups.

Built with [`phi`](https://pypi.org/project/phi/) agents and a simple Playground (FastAPI) UI.



## ✨ Features
- Multi-agent orchestration (Finance + Web Search)
- Markdown-formatted outputs with tables
- Live Playground UI (FastAPI) and CLI usage
- Env-based configuration
- Ready for Docker/CI (optional)



## 🧱 Project Structure
finance-agent/
├─ agents.py # All agent definitions
├─ config.py # Env var loading & validation
├─ requirements.txt # Pinned deps (or use pyproject.toml)
├─ .env.example # Copy to .env and fill keys
├─ .gitignore




## 🔐 Requirements
- Python 3.10+
- API Keys:
  - `PHI_API_KEY`
  - `GOOGLE_API_KEY` (for Gemini)

## ⚙️ Installation



### Option A: pip + venv
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip
pip install -r requirements.txt
cp .env.example .env  # then put your keys in .env

uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
cp .env.example .env




🗺️ Roadmap / Future Improvements

Caching for price/news requests

Async I/O for faster multi-tool calls

Dockerfile + GH Actions CI

Pluggable LLM backends (OpenAI/Claude, etc.)

Prompt templates per task (summaries, valuation, alerts)