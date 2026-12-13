"""Generate revenue_index.csv for the walk-forward backtest tutorial.

A synthetic monthly revenue index for a fictional subscription business,
January 2020 to December 2026. Growth runs in three regimes (fast, slow,
moderate), with mild seasonality and autocorrelated noise. Seeded, so the
file is reproducible. Run from this folder: python generate_revenue_index.py
"""
import numpy as np
import pandas as pd

SEED = 39
N_MONTHS = 84


def make_series(seed=SEED, n=N_MONTHS):
    rng = np.random.default_rng(seed)
    t = np.arange(n)
    growth = np.where(t < 30, 0.012, np.where(t < 54, 0.004, 0.008))   # monthly log growth
    level = 100 * np.exp(np.cumsum(growth))
    season = 1 + 0.35 * (0.10 * np.sin(2 * np.pi * (t % 12) / 12) + 0.04 * np.cos(4 * np.pi * (t % 12) / 12))
    noise = np.zeros(n)
    for i in range(1, n):
        noise[i] = 0.5 * noise[i - 1] + rng.normal(0, 0.02)
    return level * season * np.exp(noise)


if __name__ == "__main__":
    months = pd.date_range("2020-01-01", periods=N_MONTHS, freq="MS")
    df = pd.DataFrame({"month": months.strftime("%Y-%m-%d"), "revenue_index": make_series().round(3)})
    df.to_csv("revenue_index.csv", index=False)
    print(f"wrote revenue_index.csv with {len(df)} rows")
