-- mase_by_horizon.sql
-- Score a walk-forward backtest by horizon with MASE. Target: PostgreSQL 17.
-- Input: backtest_errors.csv, written by notebooks/walk-forward-backtest.ipynb
-- (one row per origin, horizon and model). Run from the data/ folder:
--   psql -d <your_database> -f ../sql/mase_by_horizon.sql

DROP TABLE IF EXISTS backtest_errors;
CREATE TABLE backtest_errors (
    origin       date    NOT NULL,   -- last month of history the forecast could see
    target_month date    NOT NULL,
    horizon      integer NOT NULL,
    model        text    NOT NULL,
    forecast     numeric NOT NULL,
    actual       numeric NOT NULL,
    scale        numeric NOT NULL,   -- in-sample seasonal naive MAE at the origin
    PRIMARY KEY (origin, horizon, model)
);

\copy backtest_errors FROM 'backtest_errors.csv' WITH (FORMAT csv, HEADER true)

-- 1. Walk-forward: MASE per horizon, then an equal-weight average across horizons.
WITH per_horizon AS (
    SELECT model, horizon, avg(abs(forecast - actual) / scale) AS mase
    FROM backtest_errors
    GROUP BY model, horizon
)
SELECT model,
       round(avg(mase) FILTER (WHERE horizon = 1), 2)  AS h1,
       round(avg(mase) FILTER (WHERE horizon = 3), 2)  AS h3,
       round(avg(mase) FILTER (WHERE horizon = 6), 2)  AS h6,
       round(avg(mase) FILTER (WHERE horizon = 12), 2) AS h12,
       round(avg(mase), 2)                             AS mase_all_horizons,
       rank() OVER (ORDER BY avg(mase))                AS walk_forward_rank
FROM per_horizon
GROUP BY model
ORDER BY walk_forward_rank;

-- 2. The single holdout is one slice of the same table: the December 2025 origin.
SELECT model,
       round(avg(abs(forecast - actual) / scale), 2)                 AS holdout_mase,
       rank() OVER (ORDER BY avg(abs(forecast - actual) / scale))    AS holdout_rank
FROM backtest_errors
WHERE origin = DATE '2025-12-01'
GROUP BY model
ORDER BY holdout_rank;
