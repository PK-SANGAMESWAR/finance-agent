# financial_agent.py
"""
Finance Agent definitions and multi-agent setup.

This module defines:
- A Web Search Agent (DuckDuckGo + Gemini)
- A Finance Agent (YFinance + Gemini)
- A Multi-Agent System combining both

It can also be executed directly to query finance-related data.
"""

# --- Imports ---
from phi.agent import Agent
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools
from phi.model.openai import OpenAIChat
# Import config to automatically:
# - Load environment variables from .env
# - Validate required API keys (PHI_API_KEY, GOOGLE_API_KEY)

import config


# --- Agent: Web Search ---
web_search_agent = Agent(
    name="Web Search Agent",
    description="Searches the web and returns cited answers.",
    model=OpenAIChat(id="gpt-4"),  # OpenAI model for web search
    tools=[DuckDuckGo()],                    # DuckDuckGo search integration
    instructions=[
        "Always include sources when citing web results.",
        "Format responses in Markdown; use tables for structured data.",
    ],
    show_tool_calls=True,  # Show which tools were used
    markdown=True,         # Render responses in Markdown
)


# --- Agent: Finance ---
finance_agent = Agent(
    name="Finance AI Agent",
    description="Analyzes stocks, fundamentals, analyst recommendations, and company news.",
    model=OpenAIChat(id="gpt-4"),
    tools=[
        YFinanceTools(
            stock_price=True,
            analyst_recommendations=True,
            stock_fundamentals=True,
            company_news=True,
        )
    ],  # Yahoo Finance tools enabled
    instructions=[
        "Always provide accurate financial information.",
        "Use tables wherever possible for structured data.",
    ],
    show_tool_calls=True,
    markdown=True,
)


# --- Multi-Agent System ---
# Combines both the Web Search and Finance agents into a single team
multi_ai_agent = Agent(
    name="Multi-Agent System",
    team=[web_search_agent, finance_agent],
    instructions=[
        "Use Web Search for general info and sources; use Finance Agent for market data.",
        "Always include sources in your response.",
        "Format responses in Markdown.",
    ],
    show_tool_calls=True,
    markdown=True,
)


# --- Entry point ---
# When you run this file directly (python financial_agent.py),
# it will query NVDA stock recommendations & news using the multi-agent system.
if __name__ == "__main__":
    multi_ai_agent.print_response(
        "Summarize analyst recommendations and share the latest news for NVDA",
        stream=True,
    )
