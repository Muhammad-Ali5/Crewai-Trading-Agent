from dotenv import load_dotenv
from crew import stock_crew

load_dotenv()

def run(stock: str):
    results = stock_crew.kickoff(
        inputs={
            "stock": stock
        }
    )
    print(results)

if __name__ == "__main__":
    run("TSLA")
