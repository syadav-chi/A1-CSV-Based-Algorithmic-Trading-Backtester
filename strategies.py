from abc import ABC, abstractmethod
from datetime import datetime
import pandas as pd
from data_loader import load_market_data, MarketDataPoint


class Strategy(ABC):
    @abstractmethod
    def generate_signals(self, tick: MarketDataPoint) -> list:
        pass

class moving_average_crossover(Strategy):
    def __init__(self,long_term_window = 50, short_term_window = 20, threshold = 0.01):
        self.__long_term_window = long_term_window
        self.__short_term_window = short_term_window
        self.__threshold = threshold

    def generate_signals(self) -> list[tuple[datetime, str, str]]:
        data = load_market_data('market_data.csv')
        df = pd.DataFrame([{"timestamp": d.timestamp, "symbol": d.symbol, "price": d.price} for d in data])
        df.set_index("timestamp", inplace=True)
        df["short_ma"] = df["price"].rolling(window=self.__short_term_window).mean()
        df["long_ma"] = df["price"].rolling(window=self.__long_term_window).mean()
        signals = []
        for ts, row in df.iterrows():
            if row["short_ma"] > row["long_ma"] *(1 + self.__threshold):
                signals.append((ts, row["symbol"], "BUY"))
            elif row["short_ma"]*(1 + self.__threshold) < row["long_ma"]:
                signals.append((ts, row["symbol"], "SELL"))
            else:
                signals.append((ts, row["symbol"], "HOLD"))
        return signals



class momentum(Strategy):
    def __init__(self,lookback = 10):
        self.__lookback = lookback

    def generate_signals(self) -> list:
        data = load_market_data('market_data.csv')

        signals = []
        for i in range(self.__lookback, len(data)):
            current = data[i]
            past = data[i - self.__lookback]

            if current.price > past.price:
                signals.append((current.timestamp, current.symbol, "BUY"))
            elif current.price < past.price:
                signals.append((current.timestamp, current.symbol, "SELL"))
            else:
                signals.append((current.timestamp, current.symbol, "HOLD"))
        return signals

         
