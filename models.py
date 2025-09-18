# models.py

from dataclasses import dataclass
import datetime

# Immutable mkt data points
@dataclass(frozen=True)
class MarketDataPoint:
    timestamp: datetime.datetime
    symbol: str
    price: float

# Exceptions
class OrderError(Exception): pass
class ExecutionError(Exception): pass

# Mutable order class
class Order:
    def __init__(self, symbol: str, quantity: int, price: float):
        if quantity <= 0:
            raise OrderError("Quantity must be greater than 0")
        self.symbol = symbol
        self.quantity = quantity
        self.price = price
        self.status = "NEW"