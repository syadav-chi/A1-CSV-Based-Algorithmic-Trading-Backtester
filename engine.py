#engine.py
from signal import Signals
from unittest import signals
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
        # holds MarketDataPoint
        self._ticks: list[MarketDataPoint] = []
        # list of tuples (action, symbol, qty, price)
        """!!!!!! Do we not tell what start is generated the singals? Cause we loose the info when creating the variable like this"""
        self._signals: list[tuple] = []
        # dict of dicts: ticker mapped to {quantity : , price: }
        self._open_positions: dict[str, dict[str, float]] = {}
        self._cash: list[float] = []

    def add_cash(self, balance: float) -> None:
        self._cash.append(balance)

    def get_cash(self) -> float:
        return self._cash[-1]


    def append_tick(self, tick):
        self._ticks.append(tick)

    def ticks(self):
        return self._ticks

    # ---- signal portion (it is a list of tuples) ----
    def clear_signals(self):
        self._signals = []

    """!!!!!!!!!!!!!!!!! Where are we using this?"""
    def add_signal(self, action, symbol, qty, price):
        # tuple: (action, symbol, qty, price)
        self._signals.append((action, symbol, qty, price))

    def extend_signals(self, signals):
        # list of tuples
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

        # Close position if quantity is 0.
        elif self._open_positions[order.symbol]["quantity"] == 0:
            del self._open_positions[order.symbol]

    def get_positions(self):
        return self._open_positions

#TODO: Implement open_positions holdings

#TODO: Implement the actual execution engine to run through the lists

''' Executing all the strat togethor by initializing them here and passing them as a list to the engine
mom = momentum(lookback=5)
ma = moving_average_crossover(short_term_window=5, long_term_window=20, threshold=0.01)
engine = ExecutionEngine([mom, ma], "market_data.csv")
'''

class ExecutionEngine(BackTestContainers):
    def __init__(self, strategy: list[Strategy], data_file: str) -> None:
        super().__init__()
        self._strategy = strategy
        # Loading the Data Set here
        self._ticks: list[MarketDataPoint] = load_market_data(data_file)
        self._ticks.sort(key=lambda x: x.timestamp)
        self.logger = logging.getLogger(self.__class__.__name__)
        
    def get_positions(self):
        return super().get_positions()

    def get_signal_exe(self) -> None:
        super().clear_signals()
        super().add_cash(Config.CASH_INITIAL)
        cash = super().get_cash()
        for tick in self._ticks:
            print(tick)
            for strategy in self._strategy:
                # try:
                signal = strategy.generate_signals(tick)
                super().extend_signals(signal)
                self.logger.info(f"Signal generated for tick {tick} with strategy {strategy} at time {tick.timestamp}")
                # except:
                #     self.logger.error(f"Error generating signals and filling in order for tick {tick} with strategy {strategy} at time {tick.timestamp}")
                try:
                    order = Order(signal[1], Config.ORDER_SIZE, tick.price, signal[2])
                    self.add_position(order)
                    cash -= order.quantity * order.price * Config.DIR_DICT[signal[2]]
                    self.logger.info(f"Order executed for tick {tick} with strategy {strategy} at time {tick.timestamp}")
                except:
                    raise ExecutionError(f"Failed to execute your {signal[1]} {signal[2]} order.")
            super().add_cash(cash)
            

    # !!!!!!!!! Do we need this run backtets function here or should we do it in the get singals function? Cause the assignment says ""Instantiate and validate Order objects , Execute orders by updating the portfolio dictionary.""
    # !!!!!!!!! Send the signal to Validate order and Execute order and update the portfolio dict can be done as soon as we get the signal and is generated 

    # def run_backtest(self):
    #     cash = Config.CASH_INITIAL
    #     for i, _ in enumerate(self._ticks):
    #         if self._signals[i][2] == "BUY" or self._signals[i][2] == "SELL":
    #             print(f"Bought or Sold {Config.ORDER_SIZE} {self._signals[i][1]} at {self._ticks[i][2]}")
    #             order = Order(self._signals[i][1], Config.ORDER_SIZE, self._ticks[i][2], self._signals[i][2])   # !!!!!!!!!!!!   Also we can use tick.price instead of self._ticks[i][2] ????? 
    #             cash -= order.quantity * order.price * dir_dict[self._signals[i][2]]
    #             self.add_position(order)
    #     return cash
        