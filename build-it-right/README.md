# Build It Right: Financial Modeling in Excel, with Python Model Checks

The beginner prequel. The book walks through building a sound first financial model in Excel, step by step. The tutorials in this track show how to check a model's structure automatically, so they suit readers who already have a model to test.

- Full book: [https://vanzylsoul.gumroad.com/l/pkpda](https://vanzylsoul.gumroad.com/l/pkpda)
- Free sample (Intro plus Chapter 1): [https://vanzylsoul.gumroad.com/l/wzikjm](https://vanzylsoul.gumroad.com/l/wzikjm)

## Tutorial: Five structural checks that catch broken financial models

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/CHAPIBUNNY/book-tutorials/blob/main/build-it-right/notebooks/five-structural-checks.ipynb)

Notebook: [`notebooks/five-structural-checks.ipynb`](notebooks/five-structural-checks.ipynb)

Most broken models are broken by structure, not by assumptions, and most structural mistakes do not trip the balance check. This tutorial runs five automated checks in Python over a synthetic three-sheet monthly model exported to CSV, one row per cell with its formula and value: the balance check recomputed from the line items, signs and units consistency, hard-coded values in calculations, circularity, and time-axis integrity. The model has eight planted mistakes. All five checks fail, together they find all eight, and the model's own balance check finds only one.

What you will learn:

- Why you recompute a balance check instead of trusting the model's check row, and how to read a failing one
- How to catch sign-convention breaks and mixed units from the formulas
- How to find typed-over cells and numbers buried inside formulas
- How to detect circular references with a dependency graph, and spot formulas that read a later month

## How to run it

Locally, from the repository root:

```
pip install -r requirements.txt
cd build-it-right/notebooks
jupyter lab five-structural-checks.ipynb
```

Run the cells top to bottom. The notebook reads its data from `../data/`, or from the raw GitHub URL when the file is not there (for example in Colab).

Going further: *Build It Right* builds these safeguards into the workbook as you go: Chapter 2 covers layout, labels, units, signs and hard-coding, Chapter 7 the balance check and how to read a failing one, and Chapter 9 sanity checks and review.

## Contents

- `notebooks/five-structural-checks.ipynb`: the tutorial notebook, with outputs
- `data/model_export.csv`: the synthetic model, exported cell by cell (587 cells plus month headers)
- `data/generate_model_export.py`: the deterministic generator for that file, with the planted mistakes marked

All data in this track is synthetic.

[Back to the main README](../README.md)

Last updated: 2026-12-27
