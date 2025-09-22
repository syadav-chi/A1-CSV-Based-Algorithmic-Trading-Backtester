from matplotlib.dates import AutoDateFormatter, AutoDateLocator
from data_generator import generate_market_csv
from data_loader import load_market_data
from engine import ExecutionEngine
from strategies import momentum, moving_average_crossover
import matplotlib.pyplot as plt
from data_generator import generate_market_csv
import logging


logging.basicConfig(
    filename='logger.log',
    level=logging.INFO,
    format='%(asctime)s %(name)s %(levelname)s: %(message)s',
    filemode="w"
)


if __name__ == "__main__":
    # Generate sample market data
    # generate_market_csv(
    #     symbol="AAPL",
    #     start_price=150.0,
    #     filename="market_data.csv",
    #     num_ticks=500,
    #     volatility=0.02,
    #     interval=0.01)
    logger = logging.getLogger("Main")
    logger.info("market_data.csv generated with 500 ticks.")
    eng = ExecutionEngine([momentum(),moving_average_crossover()], "market_data.csv")
    eng.get_signal_exe()

    ts   = eng.get_timestamps()
    pnl  = eng.get_pnl_series()
    equ  = eng.get_equity_series()
    cash = eng.get_cash_series()[1:1+len(ts)]  # align to timestamps

    print(f"ticks={len(ts)} pnl={len(pnl)} equity={len(equ)} cash={len(cash)}")
    if ts:
        print(f"first: t={ts[0]} pnl={pnl[0]:.2f} equity={equ[0]:.2f} cash={cash[0]:.2f}")
        print(f"last:  t={ts[-1]} pnl={pnl[-1]:.2f} equity={equ[-1]:.2f} cash={cash[-1]:.2f}")

     # -------- Plot 1: PnL over time --------
    fig1 = plt.figure()
    ax1 = plt.gca()
    ax1.plot(ts, pnl, linewidth=1.5)
    ax1.set_title("PnL Over Time")
    ax1.set_xlabel("Time")
    ax1.set_ylabel("PnL")
    ax1.xaxis.set_major_locator(AutoDateLocator())
    ax1.xaxis.set_major_formatter(AutoDateFormatter(ax1.xaxis.get_major_locator()))
    fig1.autofmt_xdate()
    plt.tight_layout()
    plt.show()

    # -------- Plot 2: Cash & Equity over time --------
    fig2 = plt.figure()
    ax2 = plt.gca()
    ax2.plot(ts, equ, label="Equity", linewidth=1.5)
    ax2.plot(ts, cash, label="Cash", linewidth=1.5)
    ax2.set_title("Cash & Equity Over Time")
    ax2.set_xlabel("Time")
    ax2.set_ylabel("Value")
    ax2.xaxis.set_major_locator(AutoDateLocator())
    ax2.xaxis.set_major_formatter(AutoDateFormatter(ax2.xaxis.get_major_locator()))
    ax2.legend()
    fig2.autofmt_xdate()
    plt.tight_layout()
    plt.show()

    exec(open("reporting.py").read())

    