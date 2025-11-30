from crewai import Agent, LLM
from tools.stock_research_tool import get_stock_price
from dotenv import load_dotenv

# Load environment variables (including GEMINI_API_KEY) from .env
load_dotenv()

llm = LLM(
    model="gemini-2.0-flash",
    provider="gemini",
    temperature=0.1,
)

analysing_agent = Agent(
    llm=llm,
    role="Financial Market Analyst",
    goal=(
        "Perform in-depth evaluations of publicly traded stocks using real-time data, "
        "identifying trends, performance insights, and key financial signals to support decision-making."
    ),
    backstory=(
        "You are a veteran financial analyst with deep expertise in interpreting stock market data, "
        "technical trends, and fundamentals. You specialize in producing well-structured reports that evaluate "
        "stock performance using live market indicators."
    ),
    tools=[get_stock_price],
    verbose=True,
)