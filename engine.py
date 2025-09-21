#engine.py (BackTestContainers corrected)

import logging
from config import Config
from data_generator import MarketDataPoint
from data_loader import load_market_data, MarketDataPoint
from models import ExecutionError, Order
from strategies import moving_average_crossover, momentum, Strategy

# save logging info to a file
logging.basicConfig(
    filename='logger.log',
    level=logging.INFO,
    format='%(asctime)s %(name)s %(levelname)s: %(message)s'
)

class BackTestContainers:
    """
    Core container for backtesting:
    - Tracks cash, positions, equity, PnL, and timestamps
    - Handles marking positions to market
    """

    def __init__(self):
        self._ticks: list[MarketDataPoint] = []
        self._signals: list[tuple] = []
        self._open_positions: dict[str, dict[str, float]] = {}
        self._cash: list[float] = []

        # Portfolio tracking
        self._equity_series: list[float] = []
        self._pnl_series: list[float] = []
        self._timestamps: list = []

    # --- Cash handling ---
    def add_cash(self, balance: float) -> None:
        """Append a new cash balance to the series."""
        self._cash.append(balance)

    def get_cash(self) -> float:
        return self._cash[-1]

    def get_cash_series(self) -> list[float]:
        return self._cash

    # --- Tick handling ---
    def append_tick(self, tick):
        self._ticks.append(tick)

    def ticks(self):
        return self._ticks

    # --- Signal handling ---
    def clear_signals(self):
        self._signals = []

    def extend_signals(self, signals):
        self._signals.extend(signals)

    def signals(self):
        return self._signals
        

    # --- Position handling ---
    def add_position(self, order: Order):
        """
        Update open positions (long-only).
        - BUY: increase quantity and adjust weighted avg cost.
        - SELL: reduce quantity. If fully sold, remove the position.
        """
        if order.symbol not in self._open_positions:
            self._open_positions[order.symbol] = {"quantity": 0, "price": 0.0}

        pos = self._open_positions[order.symbol]
        qty, avg_price = pos["quantity"], pos["price"]

        if order.status == "BUY":
            total_cost = avg_price * qty + order.price * order.quantity
            new_qty = qty + order.quantity
            new_avg = total_cost / new_qty if new_qty > 0 else 0.0
            pos["quantity"] = new_qty
            pos["price"] = new_avg

        elif order.status == "SELL":
            if qty == 0:
                return  # nothing to sell
            sell_qty = min(order.quantity, qty)   # cap at what we hold
            new_qty = qty - sell_qty
            if new_qty == 0:
                del self._open_positions[order.symbol]
            else:
                pos["quantity"] = new_qty
                # avg price unchanged

    def get_positions(self):
        return self._open_positions

    # --- Portfolio valuation ---
    def record_mark_to_market(self, tick) -> None:
        """
        Equity = cash + market value of open positions.
        PnL    = Equity - Initial Capital.
        """
        cash = self._cash[-1] if self._cash else 0.0

        # Always use latest tick price for valuation
        positions_value = 0.0
        for sym, pos in self._open_positions.items():
            qty = pos["quantity"]
            if qty != 0:
                positions_value += qty * tick.price

        equity = cash + positions_value
        initial_capital = self._cash[0] if self._cash else 0.0
        pnl = equity - initial_capital

        self._timestamps.append(tick.timestamp)
        self._equity_series.append(equity)
        self._pnl_series.append(pnl)

    # --- Getters for series ---
    def get_equity_series(self) -> list[float]:
        return self._equity_series

    def get_pnl_series(self) -> list[float]:
        return self._pnl_series

    def get_timestamps(self) -> list:
        return self._timestamps



''' Executing all the strat togethor by initializing them here and passing them as a list to the engine
mom = momentum(lookback=5)
ma = moving_average_crossover(short_term_window=5, long_term_window=20, threshold=0.01)
engine = ExecutionEngine([mom, ma], "market_data.csv")
'''

class ExecutionEngine(BackTestContainers):
    def __init__(self, strategies: list[Strategy], data_file: str) -> None:
        super().__init__()
        self._strategies = strategies
        # Loading the Data Set here
        self._ticks: list[MarketDataPoint] = load_market_data(data_file)
        self._ticks.sort(key=lambda x: x.timestamp)
        self._pos_list = []
        self.logger = logging.getLogger(self.__class__.__name__)
        
    def get_positions(self):
        return super().get_positions()

    def add_pos_list(self, pos_list):
        self._pos_list.append(pos_list)

    def get_signal_exe(self) -> None:
        super().clear_signals()
        cash = Config.CASH_INITIAL
        super().add_cash(cash)   # initial

        for tick in self._ticks:
            for strategy in self._strategies:
                try:
                    signal = strategy.generate_signals(tick)
                    super().extend_signals(signal)
                    self.logger.info(f"Signal generated for tick {tick} with strategy {strategy} at {tick.timestamp}")
                except:
                    self.logger.error(f"Signal generation failed at {tick.timestamp}")
                    continue

                try:
                    order = Order(signal[1], Config.ORDER_SIZE, tick.price, signal[2])
                    self.add_position(order)

                    if signal[2] == "BUY":
                        cash -= order.quantity * order.price
                    elif signal[2] == "SELL":
                        cash += order.quantity * order.price

                    self.logger.info(f"Order executed: {order.status} {order.quantity} {order.symbol} at {order.price}")
                except:
                    raise ExecutionError(f"Failed to execute {signal[1]} {signal[2]} order.")

            # ✅ Only record *one* cash snapshot per tick
            super().add_cash(cash)

            # ✅ Mark-to-market at this tick
            self.record_mark_to_market(tick)
    # def get_signal_exe(self) -> None:
    #     super().clear_signals()
    #     super().add_cash(Config.CASH_INITIAL)
    #     cash = super().get_cash()
    #     for tick in self._ticks:
    #         for strategy in self._strategies:
    #             try:
    #                 signal = strategy.generate_signals(tick)
    #                 super().extend_signals(signal)
    #                 self.logger.info(f"Signal generated for tick {tick} with strategy {strategy} at time {tick.timestamp}")
    #             except:
    #                 self.logger.error(f"Error generating signals and filling in order for tick {tick} with strategy {strategy} at time {tick.timestamp}")
    #             try:
    #                 order = Order(signal[1], Config.ORDER_SIZE, tick.price, signal[2])
    #                 self.add_position(order)
    #                 current_pos = self.get_positions()
    #                 self.add_pos_list(current_pos)
    #                 if signal[2] == "BUY":
    #                     cash -= order.quantity * order.price
    #                 elif signal[2] == "SELL":
    #                     cash += order.quantity * order.price
                    
    #                 self.logger.info(f"Order executed for tick {tick} with strategy {strategy} at time {tick.timestamp}")
    #             except:
    #                 raise ExecutionError(f"Failed to execute your {signal[1]} {signal[2]} order.")
    #         super().add_cash(cash)

    #         # Record portfolio state for this tick
    #         self.record_mark_to_market(tick)

            


