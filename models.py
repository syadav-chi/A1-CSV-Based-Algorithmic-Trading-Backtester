# models.py

from dataclasses import dataclass
import datetime

# Immutable mkt data points
@dataclass(frozen=True)
class MarketDataPoint:
    timestamp: datetime.datetime
    symbol: str
    price: float

# Mutable order class1`
class Order:
    def __init__(self, symbol: str, quantity: int, price: float, status: str):
        if quantity <= 0:
            raise OrderError(f"Invalid quantity: {quantity}. Must be positive.")
        if price <= 0:
            raise OrderError(f"Invalid price: {quantity}. Must be positive.")
        self.symbol = symbol
        self.quantity = quantity
        self.price = price
        self.status = status
    
    def __repr__(self):
        return (f"Order(symbol={self.symbol}, quantity={self.quantity}, "
                f"price={self.price}, status={self.status})")


''' !!!!!!!!!!  Create a logger for the exceptions and errors'''

# Exceptions
class OrderError(Exception):
    """Raised when an invalid order is created or modified."""
    pass

class ExecutionError(Exception):
    """Raised when order execution fails in the engine."""
    pass