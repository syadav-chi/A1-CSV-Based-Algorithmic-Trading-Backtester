from abc import ABC, abstractmethod
from datetime import datetime
import pandas as pd
from data_loader import MarketDataPoint
from config import Config

class Strategy(ABC):
    @abstractmethod
    def generate_signals(self, tick: MarketDataPoint) -> list:
        pass

class moving_average_crossover(Strategy):
    def __init__(self, short_term_window: int = Config.MA_SHORT_TERM_WINDOW, long_term_window: int = Config.MA_LONG_TERM_WINDOW, threshold: float = Config.MA_THRESHOLD):
        self._short_term_window = short_term_window
        self._long_term_window = long_term_window
        self._threshold = threshold
        self._history: dict[str, list[float]] = {}  # store prices per symbol

    def generate_signals(self, tick: MarketDataPoint) -> tuple[datetime, str, str]:
        print("I'm here")
        if tick.symbol not in self._history:
            self._history[tick.symbol] = []
        self._history[tick.symbol].append(tick.price)
        prices = self._history[tick.symbol]

        short_ma = sum(prices[-self._short_term_window:]) / min(len(prices), self._short_term_window)
        long_ma = sum(prices[-self._long_term_window:]) / min(len(prices), self._long_term_window)

        if short_ma > long_ma * (1 + self._threshold):
            signal = "BUY"
        elif short_ma * (1 + self._threshold) < long_ma:
            signal = "SELL"
        else:
            signal = "HOLD"
    
        return (tick.timestamp, tick.symbol, signal)

class momentum(Strategy):
    def __init__(self, lookback: int = Config.MOMENTUM_LOOKBACK):
        self._lookback = lookback
        self._history: dict[str, list[MarketDataPoint]] = {}

    def generate_signals(self, tick: MarketDataPoint) -> tuple[datetime, str, str]:
        if tick.symbol not in self._history:
            self._history[tick.symbol] = []
        self._history[tick.symbol].append(tick)
        symbol_history = self._history[tick.symbol]

        if len(symbol_history) <= self._lookback:
            return (tick.timestamp, tick.symbol, "HOLD")

        past = symbol_history[-self._lookback - 1]
        current = tick

        if current.price > past.price:
            signal = "BUY"
        elif current.price < past.price:
            signal = "SELL"
        else:
            signal = "HOLD"

        return (current.timestamp, current.symbol, signal)





