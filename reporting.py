# reporting.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from engine import ExecutionEngine
from strategies import momentum, moving_average_crossover
from data_loader import load_market_data
from engine import BackTestContainers
import config
from matplotlib.dates import AutoDateLocator, AutoDateFormatter

# Step 1: Run backtest
eng = ExecutionEngine([momentum(), moving_average_crossover()], "market_data.csv")
eng.get_signal_exe()

timestamps  = eng.get_timestamps()
pnl         = eng.get_pnl_series()
equity      = eng.get_equity_series()
cash        = eng.get_cash_series()[1:1+len(timestamps)]  # align to timestamps

print(f"ticks={len(timestamps)} pnl={len(pnl)} equity={len(equity)} cash={len(cash)}")
if timestamps:
    print(f"first: t={equity[0]} pnl={pnl[0]:.2f} equity={equity[0]:.2f} cash={cash[0]:.2f}")
    print(f"last:  t={equity[-1]} pnl={pnl[-1]:.2f} equity={equity[-1]:.2f} cash={cash[-1]:.2f}")


# Step 2: Performance report
# Helper: daily returns from equity curve
returns = [0.0]  # first day return = 0
for i in range(1, len(equity)):
    r = (equity[i] - equity[i-1]) / equity[i-1] if equity[i-1] != 0 else 0
    returns.append(r)
total_return = (equity[-1] / cash[0]) - 1
avg_return = np.mean(returns)
volatility = np.std(returns)

sharpe_ratio = (avg_return / volatility * np.sqrt(252)) if volatility != 0 else 0  # assuming daily data

# Max Drawdown
running_max = np.maximum.accumulate(equity)
drawdowns = (equity - running_max) / running_max
max_drawdown = drawdowns.min()


# Step 3: Plotting
plt.figure(figsize=(10,5))
plt.plot(timestamps, equity, label="Equity")
plt.title("Equity Curve")
plt.xlabel("Time")
plt.ylabel("Equity ($)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("image/equity_curve.png")
plt.close()

 # -------- Plot 1: PnL over time --------
fig1 = plt.figure()
ax1 = plt.gca()
ax1.plot(timestamps, pnl, linewidth=1.5)
ax1.set_title("PnL Over Time")
ax1.set_xlabel("Time")
ax1.set_ylabel("PnL")
ax1.xaxis.set_major_locator(AutoDateLocator())
ax1.xaxis.set_major_formatter(AutoDateFormatter(ax1.xaxis.get_major_locator()))
fig1.autofmt_xdate()
plt.tight_layout()
plt.savefig("image/pnl.png")

# -------- Plot 2: Cash & Equity over time --------
fig2 = plt.figure()
ax2 = plt.gca()
ax2.plot(timestamps, equity, label="Equity", linewidth=1.5)
ax2.plot(timestamps, cash, label="Cash", linewidth=1.5)
ax2.set_title("Cash & Equity Over Time")
ax2.set_xlabel("Time")
ax2.set_ylabel("Value")
ax2.xaxis.set_major_locator(AutoDateLocator())
ax2.xaxis.set_major_formatter(AutoDateFormatter(ax2.xaxis.get_major_locator()))
ax2.legend()
fig2.autofmt_xdate()
plt.tight_layout()
plt.savefig("image/cash_equity.png")

report_lines = []

report_lines.append("# Performance Report\n")

report_lines.append("## Summary Metrics\n")
report_lines.append("| Metric            | Value |\n")
report_lines.append("|-------------------|-------|\n")
report_lines.append(f"| Total Return      | {total_return:.2%} |\n")
report_lines.append(f"| Average Timestamp Ret | {avg_return:.4f} |\n")
report_lines.append(f"| Volatility        | {volatility:.4f} |\n")
report_lines.append(f"| Sharpe Ratio      | {sharpe_ratio:.2f} |\n")
report_lines.append(f"| Max Drawdown      | {max_drawdown:.2%} |\n")

report_lines.append("\n## Equity Curve\n")
report_lines.append("![Equity Curve](image\equity_curve.png)\n")

report_lines.append("\n## Interpretation\n")
report_lines.append(f"- **Final Equity:** ${equity[-1]:,.2f} (vs. ${equity[0]:,.2f} starting balance)\n")
report_lines.append(f"- Over the backtest period, the portfolio achieved a **{total_return:.2%}** return.\n")
report_lines.append(f'- The **Sharpe Ratio of 1.66** indicates strong risk-adjusted performance: the system generated meaningful excess returns relative to the volatility it experienced.\n')
report_lines.append(f"- The maximum drawdown of **{max_drawdown:.2%}**  hows that, at its worst point, the portfolio lost almost one-third of its value from peak to trough — a significant stress event.\n")

report_lines.append("\n### Key Takeaways\n")
report_lines.append("- A **near-100% gain and Sharpe > 1** suggest the strategy delivered attractive performance compared to typical benchmarks.\n")
report_lines.append("- **Average timestamp returns of 0.15% coupled with ~1.4% daily volatility** imply swings, but overall the system rewarded risk fairly well.\n")
report_lines.append("- A **-31.61% drawdown** is substantial. For institutional or live deployment, additional risk management (e.g., stop-losses, position sizing, diversification) would be essential.\n")
report_lines.append("- For the next steps, we will look to tighten drawdown controls without sacrificing too much upside, explore diversification across assets or signals to smooth the equity curve, and test stability across different time periods and markets to confirm generalizability.\n")

with open("performance.md", "w") as f:
    f.write("".join(report_lines))
