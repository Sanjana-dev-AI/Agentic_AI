from dotenv import load_dotenv

# Load API keys from .env
load_dotenv()

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools


def build_agent():
    return Agent(
        model=Groq(id="qwen/qwen3.6-27b"),
        markdown=True,
        add_datetime_to_context=True,
        tools=[DuckDuckGoTools(), YFinanceTools()],
description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
instructions=["Format your response using markdown and use tables to display data where possible."],
)


# Create agent
groq_agent = build_agent()

# Ask the agent a question
groq_agent.print_response(
    "Share the NVDA stock price and analyst recommendations"
)