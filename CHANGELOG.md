# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- 2026-12-13: First tutorial in each track.
  - Forecast in Code: "Why the model that wins on paper comes 4th" (`forecast-in-code/notebooks/walk-forward-backtest.ipynb`). Single holdout versus expanding-window walk-forward backtest, five methods scored with MASE by horizon, plus `forecast-in-code/sql/mase_by_horizon.sql` for PostgreSQL 17. Synthetic data and seeded generator in `forecast-in-code/data/`.
  - Stress-Test: "Turning a point forecast into a stress-tested range" (`stress-test/notebooks/stress-tested-range.ipynb`). Tornado on realistic ranges, linked scenarios and a 10,000-trial correlated Monte Carlo on a synthetic driver-based cash model. Inputs in `stress-test/data/drivers.csv`.
  - Build It Right: "Five structural checks that catch broken financial models" (`build-it-right/notebooks/five-structural-checks.ipynb`). Balance, signs and units, hard-codes, circularity and time-axis checks on a synthetic model exported to CSV. Data and deterministic generator in `build-it-right/data/`.

- 2026-12-13: Initial scaffold. README with the three tracks (Build It Right, Stress-Test, Forecast in Code), placeholder track READMEs, notebook header template, contributing rules, MIT and CC BY 4.0 licenses, requirements, a gitignore that excludes paid material, and a checks workflow.

### Changed

- 2026-12-27: Prepared the repository to go public. Search-friendly titles on the main README and the three track READMEs, an Open in Colab badge for each notebook on the main README and its track README, and a free sample link next to the full book link in each notebook header. Removed the placeholder tutorial-page lines and the notes that referred to the repository as private.

- 2026-12-13: Track READMEs describe each tutorial, how to run it and the matching book chapters.

### Fixed

- 2026-12-13: Build It Right export now rounds values to 4 decimals instead of 2, so Inputs C7 (monthly churn) shows 0.025 instead of 0.03. Regenerated `build-it-right/data/model_export.csv` and re-ran the tutorial notebook; all five checks still fail and the findings are unchanged.
