#engine.py

from data_generator import MarketDataPoint
from strategies import moving_average_crossover, momentum, Strategy

"""
This class is purely for the containers for task 4, we can later add execution
"""
class BackTestContainers:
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


#TODO: Implement open_positions holdings

#TODO: Implement the actual execution engine to run through the lists
class ExecutionEngine(BackTestContainers):
    def __init__(strategy: Strategy) -> None:
        super().__init__()
        self._strategy = strategy
        
    def get_signal(self) -> None:
        '''
        Populates self._signals
        '''
        self.clear_signals(self)
        super.
        
