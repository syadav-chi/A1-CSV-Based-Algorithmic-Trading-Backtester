class Config:
    """Centralized constants and default parameters for backtesting and strategies."""

    ORDER_SIZE = 100
    CASH_INITIAL = 1_000_000

    # Direction mapping
    DIR_DICT = {
        "BUY": 1,
        "SELL": -1,
        "HOLD": 0
    }

    # Moving Average Crossover Defaults
    MA_SHORT_TERM_WINDOW = 20
    MA_LONG_TERM_WINDOW = 50
    MA_THRESHOLD = 0.01

    # Momentum Strategy Defaults
    MOMENTUM_LOOKBACK = 10

    # Data
    MARKET_DATA_FILE = "market_data.csv"
