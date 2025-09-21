from data_generator import generate_market_csv
from data_loader import load_market_data
from engine import ExecutionEngine
from strategies import momentum
import matplotlib.pyplot as plt
from matplotlib.dates import AutoDateLocator, AutoDateFormatter

ORDER_SIZE = 100
CASH_INITIAL = 1000000

if __name__ == "__main__":
    '''
    # Load market data from CSV
    market_data = load_market_data("market_data.csv")
    print(f"Loaded {len(market_data)} ticks from market_data.csv")

    # Initialize and run backtester with momentum strategy
    strategy = momentum()
    backtester = ExecutionEngine(strategy)
    backtester.load_ticks(market_data)
    backtester.get_signal
    
    print(backtester.run_backtest())
    

    '''

    market_data = load_market_data("market_data.csv")
    eng = ExecutionEngine([momentum()], "market_data.csv")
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