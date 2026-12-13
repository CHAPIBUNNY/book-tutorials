# Contributing

Thanks for helping with the tutorials. Every file in this repository must follow these rules:

1. No paid book content: no full book text, workbooks or complete notebook sets from Gumroad.
2. No single-name stocks or tickers.
3. Use synthetic data or official-agency data only (Eurostat, ECB and similar), never FRED.
4. Plain ASCII only, with no em dashes or en dashes anywhere.

Data folders: each track keeps its sample data in `<track>/data/` and its notebooks in `<track>/notebooks/`. SQL examples target PostgreSQL 17.

Use the header in [templates/notebook-header.md](templates/notebook-header.md) for every notebook.

A GitHub Actions check rejects non-ASCII characters, tracked `.pdf` or `.xlsx` files and references to FRED.
