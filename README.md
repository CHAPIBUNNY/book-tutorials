# Book Tutorials

This repository is the code home for free, runnable tutorials, each paired with one of Charl van Zyl's three books on financial modeling and forecasting. A static tutorial site will follow and will link to this repository.

## What's free and what's paid

- **Free (in this repo):** the tutorials, their notebooks and the sample data.
- **Paid (on Gumroad):** the full books, the Excel workbooks and the complete notebook sets.

## Start here

The three tracks follow a learning order:

1. **[Build It Right: Your First Financial Model](build-it-right/)**: the beginner prequel. Build a sound first financial model in Excel.
2. **[Stress-Test Your Financial Model](stress-test/)**: test a model's assumptions with scenarios and sensitivity analysis, using Excel workbooks plus SQL and Python companions.
3. **[Forecast in Code](forecast-in-code/)**: forecasting with SQL and Python notebooks, runnable locally or in Google Colab, tested on PostgreSQL 17.

### The books

| Track | Full book | Free sample |
| --- | --- | --- |
| Build It Right: Your First Financial Model | [Full book](https://vanzylsoul.gumroad.com/l/pkpda) | [Free sample (Intro plus Chapter 1)](https://vanzylsoul.gumroad.com/l/wzikjm) |
| Stress-Test Your Financial Model | [Full book](https://vanzylsoul.gumroad.com/l/dxmbcc) | [Free sample](https://vanzylsoul.gumroad.com/l/tkksh) |
| Forecast in Code | [Full book](https://vanzylsoul.gumroad.com/l/msghno) | [Free sample](https://vanzylsoul.gumroad.com/l/tltuw) |

All three books are also available as the bundle [Model, Test, Forecast](https://vanzylsoul.gumroad.com/l/mbdgsw).

## Setup

Python 3.10 or newer is recommended. SQL examples target PostgreSQL 17.

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

## Data

Sample data is either synthetic or comes from official agencies such as Eurostat and the ECB. No single-name stocks or tickers are used.

## License

This repository uses a split license:

- **MIT** ([LICENSE](LICENSE)): code cells in notebooks, `.py` files and `.sql` files.
- **CC BY 4.0** ([LICENSE-CONTENT](LICENSE-CONTENT)): prose, markdown cells in notebooks, figures and synthetic data files.

The paid books and their workbooks are not covered by these licenses and are not included here.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

Last updated: 2026-12-13
