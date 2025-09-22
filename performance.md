# Performance Report
## Summary Metrics
| Metric            | Value |
|-------------------|-------|
| Total Return      | 99.22% |
| Average Timestamp Ret | 0.0015 |
| Volatility        | 0.0141 |
| Sharpe Ratio      | 1.66 |
| Max Drawdown      | -31.61% |

## Equity Curve
![Equity Curve](image\equity_curve.png)

## Interpretation
- **Final Equity:** $1,992,218.00 (vs. $1,000,000.00 starting balance)
- Over the backtest period, the portfolio achieved a **99.22%** return.
- The **Sharpe Ratio of 1.66** indicates strong risk-adjusted performance: the system generated meaningful excess returns relative to the volatility it experienced.
- The maximum drawdown of **-31.61%**  hows that, at its worst point, the portfolio lost almost one-third of its value from peak to trough — a significant stress event.

### Key Takeaways
- A **near-100% gain and Sharpe > 1** suggest the strategy delivered attractive performance compared to typical benchmarks.
- **Average timestamp returns of 0.15% coupled with ~1.4% daily volatility** imply swings, but overall the system rewarded risk fairly well.
- A **-31.61% drawdown** is substantial. For institutional or live deployment, additional risk management (e.g., stop-losses, position sizing, diversification) would be essential.
- For the next steps, we will look to tighten drawdown controls without sacrificing too much upside, explore diversification across assets or signals to smooth the equity curve, and test stability across different time periods and markets to confirm generalizability.
