# CSV-Based Algorithmic Trading Backtester
## Team Members
1. Sparsh Agarwal
2. Chirsto Karahalios
3. Sankalp Yadav
4. Max Zhalilo

## Overview
Design and implement a modular Python backtester that reads pre-generated market data from a CSV file, applies trading strategies, executes simulated orders, and produces a performance report. You will practice mutable versus immutable types, object-oriented design with abstract classes and inheritance, container management using lists and dictionaries, and robust exception handling.
## Setup Instructions

1. Clone the repo
   ```bash
   git clone https://github.com/syadav-chi/A1-CSV-Based-Algorithmic-Trading-Backtester
   cd A1-CSV-Based-Algorithmic-Trading-Backtester
   ```
2. Create a conda environment with Python 3.9 (or your preferred version)
    ``` bash
    conda create --name venv python=3.9.6
    ```
3. Activate the conda environment
    ```bash
    conda activate venv
    ```
4. Install dependencies
    ```bash
    pip install -r requirements.txt
    ```
     ⁠

5. Prepare Input Data
    - Place your ⁠ `market_data.csv` ⁠ file in the project directory. Columns must be `⁠timestamp`, `symbol`, `price⁠`.

## How to Run

1. ⁠Run the Main Script

    ```bash
    python3 main.py
    ```
    This will:
    - Load and parse the market data
    - Initialize and execute trading strategies
    - Simulate order placement and update the portfolio
    - Compute performance metrics and generate a performance report (⁠ performance.md ⁠)
    - (Optionally) Produce plots and deeper analysis in ⁠ performance.ipynb ⁠

2. ⁠Review Results
    - ⁠ `performance.md` ⁠: Markdown report with a metrics table and commentary
    - ⁠ `performance.ipynb` ⁠: Optional, for further plots and analyses

3. Running Unit Tests
    ```bash   
    ⁠python3 -m unittest test_models.py
    ```
    Or review tests within ⁠`performance.ipynb`

## Module Descriptions

| Module              | Description                                                                                   |
|---------------------|----------------------------------------------------------------------------------------------|
| ⁠ `data_loader.py`⁠    | Loads the CSV file into immutable `⁠ MarketDataPoint ⁠` dataclasses. Checks and ensures integrity.|
| ⁠ `models.py` ⁠         | Contains model classes: immutable `⁠ MarketDataPoint ⁠`, mutable ⁠ Order ⁠, and custom exceptions.  |
| ⁠ `strategies.py` ⁠     | Abstract ⁠ Strategy ⁠ base class with at least two concrete implementations (e.g., MA, momentum).|
| ⁠ `engine.py` ⁠         | Backtest orchestrator: buffers data, calls strategies, manages portfolio and execution logic. |
| ⁠ `reporting.py` ⁠      | Computes and writes total/periodic returns, Sharpe, max drawdown; generates markdown report.  |
| ⁠ `main.py` ⁠           | Main orchestrator: loads data, runs strategy, creates report.                                 |
| ⁠ `test_models.py` ⁠    | Unit tests for models and exception handling (can use ⁠ performance.ipynb ⁠ for tests as well). |
| ⁠ `config.py` ⁠    | Contains hardcoded vars for the strategy implementation. |
| ⁠ `performance.ipynb` ⁠ | (Optional) Deeper metrics, tables, plots, narrative.                                         |
| ⁠ `README.md` ⁠         | Overview, setup, and usage instructions for the project.                                      |

## Output Files

1. `performance.md` ⁠: Table with summary statistics and narrative
2. `performance.ipynb` ⁠: Optional, for additional metrics and visualization
