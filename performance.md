# Performance Report
## Summary Metrics
| Metric            | Value |
|-------------------|-------|
| Total Return      | 99.22% |
| Average Daily Ret | 0.0015 |
| Volatility        | 0.0141 |
| Sharpe Ratio      | 1.66 |
| Max Drawdown      | -31.61% |

## Equity Curve
![Equity Curve](equity_curve.png)

## Interpretation
- **Final Equity:** $1,992,218.00 (vs. $1,000,000.00 starting balance)
- Over the backtest period, the portfolio achieved a **99.22%** return.
- A **0.02 Sharpe ratio** means the strategies returned only a small amount for each unit of risk it has taken on, failing to provide sufficient "extra" return above the risk-free rate. 
- The maximum drawdown of **-31.61%**  highlights the worst peak-to-trough loss.

### Key Takeaways
- The system did **not compound capital effectively**, as nearly all gains were offset by losses.
- **Risk-adjusted performance is weak**: a Sharpe ratio near zero means volatility was present without compensating returns.
- The **drawdown profile** shows exposure to nearly 15% downside without sufficient upside recovery.
- In its current form, this strategy would not be attractive for deployment. Improvements in **signal quality**, **position sizing**, and **risk controls** are needed.
