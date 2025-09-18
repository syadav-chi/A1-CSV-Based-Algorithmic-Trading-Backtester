# models.py

from dataclasses import dataclass
import datetime

# Immutable mkt data points
@dataclass(frozen=True)
class MarketDataPoint:
    timestamp: datetime.datetime
    symbol: str
    price: float

# Mutable order class
class Order:
    def __init__(self, symbol: str, quantity: int, price: float, status: str):
        self.symbol = symbol
        self.quantity = quantity
        self.price = price
        self.status = status

    