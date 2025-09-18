# test_models.py

import unittest
import datetime
from models import MarketDataPoint, Order


class TestModels(unittest.TestCase):
    def test_market_data_point_immutable(self):
        tick = MarketDataPoint(datetime.datetime.now(), "AAPL", 150.0)
        # Attempting to change an attribute should raise an error
        with self.assertRaises((AttributeError, TypeError)):
            tick.price = 200.0

    def test_order_mutable(self):
        order = Order("AAPL", 10, 150.0, "BUY")
        # Status is initially NEW
        self.assertEqual(order.status, "BUY")
        # Mutating status works
        order.status = "SELL"
        self.assertEqual(order.status, "SELL")

if __name__ == "__main__":
    unittest.main()