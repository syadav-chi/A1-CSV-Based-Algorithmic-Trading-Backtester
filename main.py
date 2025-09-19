from data_generator import generate_market_csv
from engine import ExecutionEngine
from strategies import momentum

ORDER_SIZE = 100
CASH_INITIAL = 1000000

if __name__ == "__main__":
    # Generate sample market data
    generate_market_csv(
        symbol="AAPL",
        start_price=150.0,
        filename="market_data.csv", 
        num_ticks=500,
        volatility=0.02,
        interval=0.01
    )
    print("market_data.csv generated with 500 ticks.")

    # Initialize and run backtester with momentum strategy
    strategy = momentum()
    backtester = ExecutionEngine(strategy)
    print(backtester.run_backtest())
    

