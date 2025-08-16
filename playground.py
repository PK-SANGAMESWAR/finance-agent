# playground.py
"""
Playground app entrypoint for Finance Agent project.

This file:
- Defines the Web Search Agent and Finance Agent
- Starts a Playground (FastAPI-based UI) where you can chat with agents
- Can be run directly for local development
"""

# --- Imports ---
from phi.agent import Agent
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
from phi.playground import Playground,serve_playground_app
from phi.model.openai import OpenAIChat



# Import config to:
# - Load environment variables from .env
# - Validate required API keys (PHI_API_KEY, GOOGLE_API_KEY, etc.)
import config  


# --- Web Search Agent ---
web_search_agent = Agent(
    name="Web Search Agent",
    description="A web search agent that can search the web for information.",  # changed role -> description
    model=OpenAIChat(id="gpt-4"),  # Gemini model from Google
    tools=[DuckDuckGo()],                  # DuckDuckGo search integration
    instructions=[
        "You are a web search engine that can search the web for information.",
        "Answer questions, include sources, find facts, and provide information based on web searches.",
    ],
    show_tool_calls=True,   # Show which tools were used
    markdown=True,          # Format responses in Markdown
)


# --- Finance Agent ---
finance_agent = Agent(
    name="Finance AI Agent",
    description="An investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
    model=OpenAIChat(id="gpt-4"),
    tools=[
        YFinanceTools(
            stock_price=True,
            analyst_recommendations=True,
            stock_fundamentals=True,
            company_news=True,
        )
    ],  # Yahoo Finance data integration
    instructions=[
        "Format your response using Markdown.",
        "Use tables to display data where possible.",
    ],
    show_tool_calls=True,
    markdown=True,
)


# --- Playground App ---
# Combines both agents into a FastAPI app (chat interface)
app = Playground(agents=[finance_agent, web_search_agent]).get_app()


# --- Entrypoint ---
# Run with: python playground.py
# Then open: http://localhost:8000
if __name__ == "__main__":
    serve_playground_app("playground:app", reload=True)
