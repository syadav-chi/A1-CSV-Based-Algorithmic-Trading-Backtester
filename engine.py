#engine.py

from data_generator import MarketDataPoint
from models import ExecutionError, Order
from strategies import moving_average_crossover, momentum, Strategy

ORDER_SIZE = 100
CASH_INITIAL = 1000000

class BackTestContainers:
    """
    This class is purely for the containers for task 4, we can later add execution
    """
    def __init__(self):
        # holds MarketDataPoint
        self._ticks: list[MarketDataPoint] = []
        # list of tuples (action, symbol, qty, price)
        self._signals: list[tuple] = []
        # dict of dicts: ticker mapped to {quantity : , price: }
        self._open_positions: dict[str, dict[str, float]] = {}

    def load_ticks(self, ticks: list[MarketDataPoint]) -> None:
        self._ticks = ticks

    def append_tick(self, tick):
        self._ticks.append(tick)

    def ticks(self):
        return self._ticks

    # ---- signal portion (it is a list of tuples) ----
    def clear_signals(self):
        self._signals = []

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

dir_dict = {
    "BUY": 1,
    "SELL": 0,
    "HOLD": -1
}

#TODO: Implement open_positions holdings

#TODO: Implement the actual execution engine to run through the lists
class ExecutionEngine(BackTestContainers):
    def __init__(self, strategy: Strategy) -> None:
        super().__init__()
        self._strategy = strategy

    def load_ticks(self, ticks: list[MarketDataPoint]) -> None:
        super().load_ticks(ticks)
        
    def get_signal(self) -> None:
        '''
        Populates self._signals
        '''
        self.clear_signals(self)
        super().get_signal()

    def run_backtest(self):
        cash = CASH_INITIAL
        for i, _ in enumerate(self._ticks):
            if self._signals[i][2] == "BUY" or self._signals[i][2] == "SELL":
                print(f"Bought or Sold {ORDER_SIZE} {self._signals[i][1]} at {self._ticks[i][2]}")
                order = Order(self._signals[i][1], ORDER_SIZE, self._ticks[i][2], self._signals[i][2])
                cash -= order.quantity * order.price * dir_dict[self._signals[i][2]]
                self.add_position(order)
        return cash
        