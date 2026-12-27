# Stress-Test Your Financial Model: Scenario, Sensitivity and Monte Carlo Stress-Testing

This track covers testing a financial model's assumptions with scenarios and sensitivity analysis, using Excel workbooks plus SQL and Python companions.

- Full book: [https://vanzylsoul.gumroad.com/l/dxmbcc](https://vanzylsoul.gumroad.com/l/dxmbcc)
- Free sample (Chapter 7): [https://vanzylsoul.gumroad.com/l/tkksh](https://vanzylsoul.gumroad.com/l/tkksh)

## Tutorial: Turning a point forecast into a stress-tested range

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/CHAPIBUNNY/book-tutorials/blob/main/stress-test/notebooks/stress-tested-range.ipynb)

Notebook: [`notebooks/stress-tested-range.ipynb`](notebooks/stress-tested-range.ipynb)

A small driver-based cash model for a fictional subscription business says the lowest cash over the next 18 months clears a EUR 75,000 safety line by about EUR 24,000. This tutorial turns that point forecast into a range: a tornado chart built on realistic, lopsided P10 to P90 ranges (and why a flat plus or minus 10% ranks the inputs wrongly), scenarios where linked inputs move together, and a 10,000-trial Monte Carlo with lopsided draws and correlated inputs. The result: the median lowest cash sits below the point forecast, with about a 43% chance of crossing the line and about 15% of running out of cash. It ends with a generated one-sentence summary for the decision maker.

What you will learn:

- How to frame a stress test: decision, deciding number and the line
- Why realistic ranges beat a flat plus or minus 10%, and how to read a tornado chart
- How to draw from a lopsided P10 / likely / P90 range and link inputs that move together
- How to check the draws before trusting the simulation, and report percentiles and probabilities instead of one number

## How to run it

Locally, from the repository root:

```
pip install -r requirements.txt
cd stress-test/notebooks
jupyter lab stress-tested-range.ipynb
```

Run the cells top to bottom. The notebook reads its data from `../data/`, or from the raw GitHub URL when the file is not there (for example in Colab).

Going further: Chapters 4 to 6 of *Stress-Test Your Financial Model* cover setting and calibrating realistic ranges, two-way tables and early-warning signals for scenarios, and how many Monte Carlo trials you need, with Excel workbooks plus SQL and Python companions.

## Contents

- `notebooks/stress-tested-range.ipynb`: the tutorial notebook, with outputs
- `data/drivers.csv`: the model inputs with low (P10), likely and high (P90) values

All data in this track is synthetic. The simulation is seeded (seed 2027), so the results are reproducible.

[Back to the main README](../README.md)

Last updated: 2026-12-27
