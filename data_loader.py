# data_loader.py

import csv
import datetime
from dataclasses import dataclass

@dataclass(frozen=True)
class MarketDataPoint:
    timestamp: datetime.datetime
    symbol: str
    price: float

def load_market_data(filename: str) -> list[MarketDataPoint]:
    """Load CSV into a list of MarketDataPoint objects."""
    data: list[MarketDataPoint] = []

    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Parsing the timestamp string into datetime
            ts = datetime.datetime.fromisoformat(row["timestamp"])
            symbol = row["symbol"]
            price = float(row["price"])

            data += [MarketDataPoint(timestamp=ts, symbol=symbol, price=price)]

    return data

