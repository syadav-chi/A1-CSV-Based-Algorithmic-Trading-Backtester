#engine.py

from config import Config
from data_generator import MarketDataPoint
from data_loader import load_market_data, MarketDataPoint
from models import ExecutionError, Order
from strategies import moving_average_crossover, momentum, Strategy
import logging
from models import ExecutionError


# saving the logging info to a file
logging.basicConfig(filename='logger.log',level=logging.INFO,format='%(asctime)s %(name)s %(levelname)s: %(message)s')
class BackTestContainers:
    """
    This class is purely for the containers for task 4, we can later add execution
    """
    def __init__(self):
        self._ticks: list[MarketDataPoint] = []
        self._signals: list[tuple] = []
        # dict of dicts: ticker mapped to {quantity : , price: }
        self._open_positions: dict[str, dict[str, float]] = {}
        self._cash: list[float] = []

        # Time series for portfolio tracking
        #note we will use _cash above as the cash series
        self._equity_series: list[float] = []
        self._pnl_series: list[float] = []
        self._timestamps: list = []



    def add_cash(self, balance: float) -> None:
        self._cash.append(balance)

    def get_cash(self) -> float:
        return self._cash[-1]

    def append_tick(self, tick):
        self._ticks.append(tick)

    def ticks(self):
        return self._ticks

    def clear_signals(self):
        self._signals = []

    def extend_signals(self, signals):
        self._signals.extend(signals)

    def signals(self):
        return self._signals

    def add_position(self, order: Order):
        # Add new position if not in dict
        if order.symbol not in self._open_positions:
            self._open_positions[order.symbol] = {"quantity": 0, "price": 0.0}

        if order.status == "BUY":
            # Check if short to long
            if -order.quantity <= self._open_positions[order.symbol]["quantity"]:
                remainder = order.quantity + self._open_positions[order.symbol]["quantity"]
                #Update quantity & avg. Price
                self._open_positions[order.symbol]["quantity"] = remainder
                self._open_positions[order.symbol]["price"] = order.price 
            else:
                #Update quantity & Avg. Price
                total_cost = self._open_positions[order.symbol]["price"] * self._open_positions[order.symbol]["quantity"] + order.price * order.quantity
                self._open_positions[order.symbol]["quantity"] += order.quantity
                self._open_positions[order.symbol]["price"] = total_cost / self._open_positions[order.symbol]["quantity"]

        elif order.status == "SELL":
            #Check if long to short
            if order.quantity >= self._open_positions[order.symbol]["quantity"]:
                remainder = self._open_positions[order.symbol]["quantity"] - order.quantity
                #Update quantity & Avg. Price
                self._open_positions[order.symbol]["quantity"] = remainder
                self._open_positions[order.symbol]["price"] = order.price
            else:
                #Update quantity & Avg. Price
                total_cost = self._open_positions[order.symbol]["price"] * self._open_positions[order.symbol]["quantity"] - order.price * order.quantity
                self._open_positions[order.symbol]["quantity"] -= order.quantity
                self._open_positions[order.symbol]["price"] = total_cost / self._open_positions[order.symbol]["quantity"]

        # Close position if quantity is 0
        if self._open_positions[order.symbol]["quantity"] == 0:
            del self._open_positions[order.symbol]

    def get_positions(self):
        return self._open_positions

    def record_mark_to_market(self, tick) -> None:
        """
        Equity = Σ(qty * current_price)  - just positions value
        PnL = (Cash + Equity) - initial_capital
        """
        cash = self._cash[-1] if self._cash else 0.0

        positions_value = 0.0
        for sym, pos in self._open_positions.items():
            qty = pos["quantity"]
            if qty == 0:
                continue

            # Use the tick price for the current symbol, otherwise use the position's avg price
            if sym == tick.symbol:
                positions_value += qty * tick.price
            else:
                positions_value += qty * pos["price"]

        # Equity is just positions value
        equity = positions_value

        # PnL is total portfolio value minus initial capital
        total_value = cash + positions_value
        initial_capital = self._cash[0] if self._cash else 0.0
        pnl = total_value - initial_capital

        self._timestamps.append(tick.timestamp)
        self._equity_series.append(equity)
        self._pnl_series.append(pnl)
    # --- Getters ---
    def get_cash_series(self) -> list[float]:
        return self._cash

    def get_equity_series(self) -> list[float]:
        return self._equity_series

    def get_pnl_series(self) -> list[float]:
        return self._pnl_series

    def get_timestamps(self) -> list:
        return self._timestamps



''' Executing all the strat togethor by initializing them here and passing them as a list to the engine
mom = momentum(lookback=5)
ma = moving_average_crossover(short_term_window=5, long_term_window=20, threshold=0.01)
engine = ExecutionEngine([mom, ma], "market_data.csv")
'''

class ExecutionEngine(BackTestContainers):
    def __init__(self, strategies: list[Strategy], data_file: str) -> None:
        super().__init__()
        self._strategies = strategies
        # Loading the Data Set here
        self._ticks: list[MarketDataPoint] = load_market_data(data_file)
        self._ticks.sort(key=lambda x: x.timestamp)
        self._pos_list = []
        self.logger = logging.getLogger(self.__class__.__name__)
        
    def get_positions(self):
        return super().get_positions()

    def add_pos_list(self, pos_list):
        self._pos_list.append(pos_list)

    def get_signal_exe(self) -> None:
        super().clear_signals()
        super().add_cash(Config.CASH_INITIAL)
        cash = super().get_cash()
        for tick in self._ticks:
            for strategy in self._strategies:
                try:
                    signal = strategy.generate_signals(tick)
                    super().extend_signals(signal)
                    self.logger.info(f"Signal generated for tick {tick} with strategy {strategy} at time {tick.timestamp}")
                except:
                    self.logger.error(f"Error generating signals and filling in order for tick {tick} with strategy {strategy} at time {tick.timestamp}")
                try:
                    order = Order(signal[1], Config.ORDER_SIZE, tick.price, signal[2])
                    self.add_position(order)
                    current_pos = self.get_positions()
                    self.add_pos_list(current_pos)
                    cash -= order.quantity * order.price * Config.DIR_DICT[signal[2]]
                    self.logger.info(f"Order executed for tick {tick} with strategy {strategy} at time {tick.timestamp}")
                except:
                    raise ExecutionError(f"Failed to execute your {signal[1]} {signal[2]} order.")
            super().add_cash(cash)

            # Record portfolio state for this tick
            self.record_mark_to_market(tick)

            


