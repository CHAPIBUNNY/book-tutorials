# Financial Modeling and Forecasting Tutorials in Excel, Python and SQL

Free, runnable tutorials for Charl van Zyl's three books on financial modeling and forecasting. Each tutorial teaches one practical method: checking the structure of a financial model built in Excel with Python, stress-testing a cash forecast with scenarios and a Monte Carlo simulation, and backtesting a time-series forecast with Python and SQL. All examples use synthetic data.

## What's free and what's paid

- **Free (in this repo):** the tutorials, their notebooks and the sample data.
- **Paid (on Gumroad):** the full books, the Excel workbooks and the complete notebook sets.

## Tutorials

| Track | Tutorial | Notebook | Open in Colab |
| --- | --- | --- | --- |
| Build It Right | [Five structural checks that catch broken financial models](build-it-right/) | [five-structural-checks.ipynb](build-it-right/notebooks/five-structural-checks.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/CHAPIBUNNY/book-tutorials/blob/main/build-it-right/notebooks/five-structural-checks.ipynb) |
| Stress-Test Your Financial Model | [Turning a point forecast into a stress-tested range](stress-test/) | [stress-tested-range.ipynb](stress-test/notebooks/stress-tested-range.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/CHAPIBUNNY/book-tutorials/blob/main/stress-test/notebooks/stress-tested-range.ipynb) |
| Forecast in Code | [Walk-forward backtesting: why the model that wins on paper comes 4th](forecast-in-code/) | [walk-forward-backtest.ipynb](forecast-in-code/notebooks/walk-forward-backtest.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/CHAPIBUNNY/book-tutorials/blob/main/forecast-in-code/notebooks/walk-forward-backtest.ipynb) |

The three tracks follow a learning order:

1. **[Build It Right: Your First Financial Model](build-it-right/)**: financial modeling in Excel. Build a sound first financial model, then check its structure automatically with Python.
2. **[Stress-Test Your Financial Model](stress-test/)**: test a model's assumptions with scenarios, sensitivity analysis and Monte Carlo simulation, using Excel workbooks plus SQL and Python companions.
3. **[Forecast in Code](forecast-in-code/)**: time-series forecasting with SQL and Python notebooks, runnable locally or in Google Colab, tested on PostgreSQL 17.

### The books

| Track | Full book | Free sample |
| --- | --- | --- |
| Build It Right: Your First Financial Model | [Full book](https://vanzylsoul.gumroad.com/l/pkpda) | [Free sample (Intro plus Chapter 1)](https://vanzylsoul.gumroad.com/l/wzikjm) |
| Stress-Test Your Financial Model | [Full book](https://vanzylsoul.gumroad.com/l/dxmbcc) | [Free sample (Chapter 7)](https://vanzylsoul.gumroad.com/l/tkksh) |
| Forecast in Code | [Full book](https://vanzylsoul.gumroad.com/l/msghno) | [Free sample (Chapter 7)](https://vanzylsoul.gumroad.com/l/tltuw) |

All three books are also available as the bundle [Model, Test, Forecast](https://vanzylsoul.gumroad.com/l/mbdgsw).

## Setup

Python 3.10 or newer is recommended. SQL examples target PostgreSQL 17.

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

To run a notebook in the browser instead, use its Open in Colab link above. In Colab the notebook downloads its sample data from this repository.

## Data

Sample data is either synthetic or comes from official agencies such as Eurostat and the ECB. No single-name stocks or tickers are used.

## License

This repository uses a split license:

- **MIT** ([LICENSE](LICENSE)): code cells in notebooks, `.py` files and `.sql` files.
- **CC BY 4.0** ([LICENSE-CONTENT](LICENSE-CONTENT)): prose, markdown cells in notebooks, figures and synthetic data files.

The paid books and their workbooks are not covered by these licenses and are not included here.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

Last updated: 2026-12-27
