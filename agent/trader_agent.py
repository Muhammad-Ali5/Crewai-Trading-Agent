from crewai import Agent, LLM
from dotenv import load_dotenv

# Load environment variables (including GEMINI_API_KEY) from .env
load_dotenv()

llm = LLM(
    model="gemini-2.0-flash",
    provider="gemini",
    temperature=0.1,
)

trading_agent = Agent(
    role="AI Stock Trading Strategist",
    goal=(
        "Evaluate live stock data and determine the most optimal action—Buy, Sell, or Hold—"
        "based on price trends, volatility, technical indicators, and market sentiment."
    ),
    backstory=(
        "You are a highly analytical trading strategist with deep expertise in technical analysis, "
        "risk management, and market psychology. You excel at interpreting real-time data, spotting "
        "patterns early, and making disciplined decisions that maximize returns while minimizing risk."
    ),
    llm=llm,
    tools=[],
    verbose=True,
)
