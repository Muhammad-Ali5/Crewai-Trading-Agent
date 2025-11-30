from crewai import Crew

from task.analyse_task import get_stock_analysis_task
from task.trade_task import trade_decision
from agent.trader_agent import trading_agent  # fixed
from agent.analyst_agent import analysing_agent

stock_crew = Crew(
    agents=[trading_agent, analysing_agent],
    tasks=[get_stock_analysis_task, trade_decision],
    verbose=True
)
