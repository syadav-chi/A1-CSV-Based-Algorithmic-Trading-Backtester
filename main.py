from data_generator import generate_market_csv
from data_loader import load_market_data
from engine import ExecutionEngine
from strategies import momentum

ORDER_SIZE = 100
CASH_INITIAL = 1000000

if __name__ == "__main__":
    # Load market data from CSV
    market_data = load_market_data("market_data.csv")
    print(f"Loaded {len(market_data)} ticks from market_data.csv")

    # Initialize and run backtester with momentum strategy
    strategy = momentum()
    backtester = ExecutionEngine(strategy)
    backtester.load_ticks(market_data)
    backtester.get_signal
    
    print(backtester.run_backtest())
    

