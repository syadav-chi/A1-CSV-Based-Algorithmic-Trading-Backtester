# Performance Report
## Summary Metrics
| Metric            | Value |
|-------------------|-------|
| Total Return      | -1.50% |
| Average Daily Ret | 0.0000 |
| Volatility        | 0.0093 |
| Sharpe Ratio      | 0.02 |
| Max Drawdown      | -14.49% |

## Equity Curve
![Equity Curve](equity_curve.png)

## Interpretation
- **Final Equity:** $984,961.00 (vs. $1,000,000.00 starting balance)
- Over the backtest period, the portfolio achieved a **-1.50%** return.
- A **0.02 Sharpe ratio** means the strategies returned only a small amount for each unit of risk it has taken on, failing to provide sufficient "extra" return above the risk-free rate. 
- The maximum drawdown of **-14.49%**  highlights the worst peak-to-trough loss.

### Key Takeaways
- The system did **not compound capital effectively**, as nearly all gains were offset by losses.
- **Risk-adjusted performance is weak**: a Sharpe ratio near zero means volatility was present without compensating returns.
- The **drawdown profile** shows exposure to nearly 15% downside without sufficient upside recovery.
- In its current form, this strategy would not be attractive for deployment. Improvements in **signal quality**, **position sizing**, and **risk controls** are needed.
