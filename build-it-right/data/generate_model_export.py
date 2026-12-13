"""Generate model_export.csv for the five structural checks tutorial.

A small synthetic three-sheet monthly model (Inputs, Calc, BalanceSheet) for a
fictional subscription business, January 2027 to December 2028, exported cell
by cell the way you would export a spreadsheet: one row per cell with its
sheet, address, label, unit, month header, value and formula.

The model contains deliberate mistakes so the checks have something to find.
The notebook lists them at the end. Values are calculated here from the
formulas (with iteration, like a spreadsheet with iterative calculation
switched on), so the exported values match the formulas.

Deterministic: no randomness. Run from this folder: python generate_model_export.py
"""
import re

import pandas as pd

MONTHS = pd.period_range("2027-01", periods=24, freq="M")
COLS = ["D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O",
        "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", "AA"]
cells = []      # dicts: sheet, cell, row, label, unit, header_month, value, formula


def add(sheet, col, row, label, unit, header, value=None, formula=""):
    cells.append({"sheet": sheet, "cell": f"{col}{row}", "row": row, "label": label, "unit": unit,
                  "header_month": header, "value": value, "formula": formula})


# Inputs sheet: one value per row in column C
inputs = [
    (4, "Price per customer", "EUR per month", 45),
    (5, "Opening customers", "customers", 600),
    (6, "New customers per month", "customers", 55),
    (7, "Monthly churn", "share of customers", 0.025),
    (8, "Variable costs", "share of revenue", 0.28),
    (9, "Fixed costs", "EUR per month", 21000),
    (10, "Rent", "EUR k per month", 4.5),                    # units mistake
    (11, "Software subscriptions", "EUR per month", -1800),  # sign mistake
    (12, "Opening cash", "EUR", 150000),
    (13, "Interest rate on cash", "share per year", 0.03),
    (14, "Deposit paid in July 2027", "EUR", 8000),
]
for row, label, unit, value in inputs:
    add("Inputs", "C", row, label, unit, "", value)

# Month headers (row 3). BalanceSheet K3 repeats July: a time-axis mistake.
for sheet in ("Calc", "BalanceSheet"):
    for i, col in enumerate(COLS):
        label = str(MONTHS[i])
        if sheet == "BalanceSheet" and col == "K":
            label = "2027-07"
        add(sheet, col, 3, "Month", "", label, label)


def calc_rows(i, c, p):
    first = i == 0
    return [
        (5, "Opening customers", "customers", "=Inputs!C5" if first else f"={p}8"),
        (6, "New customers", "customers", "=Inputs!C6"),
        (7, "Cancellations", "customers", f"={c}5*Inputs!C7"),
        (8, "Closing customers", "customers", f"={c}5+{c}6-{c}7"),
        (10, "Revenue", "EUR", f"={c}8*Inputs!C4"),
        (11, "Variable costs", "EUR", f"={c}10*Inputs!C8"),
        (12, "Fixed costs", "EUR", "=Inputs!C9"),
        (13, "Rent", "EUR k", "=Inputs!C10"),
        (14, "Software subscriptions", "EUR", "=Inputs!C11"),
        (15, "Marketing", "EUR", f"={c}6*120"),                     # hard-coded cost per new customer
        (16, "Interest income", "EUR", f"={c}22*Inputs!C13/12"),    # circular: uses closing cash
        (17, "Operating profit", "EUR", f"={c}10-{c}11-{c}12-{c}13-{c}14-{c}15+{c}16"),
        (19, "Opening cash", "EUR", "=Inputs!C12" if first else f"={p}22"),
        (20, "Increase in receivables", "EUR",
         "=BalanceSheet!D6" if first else f"=BalanceSheet!{c}6-BalanceSheet!{p}6"),
        (21, "Deposit paid", "EUR", "=Inputs!C14" if c == "J" else ""),
        (22, "Closing cash", "EUR", f"={c}19+{c}17-{c}20-{c}21"),
    ]


def bs_rows(i, c, p):
    first = i == 0
    nxt = COLS[i + 1] if i + 1 < len(COLS) else c
    return [
        (5, "Cash", "EUR", f"=Calc!{c}22"),
        (6, "Receivables", "EUR", f"=Calc!{nxt}10" if c == "L" else f"=Calc!{c}10"),   # L points a month ahead
        (7, "Deposits held", "EUR", "=Calc!D21" if first else f"={p}7"),               # missing +Calc!{c}21
        (8, "Total assets", "EUR", f"={c}5+{c}6+{c}7"),
        (10, "Equity paid in", "EUR", "=Inputs!C12"),
        (11, "Retained earnings", "EUR", "=Calc!D17" if first else f"={p}11+Calc!{c}17"),
        (12, "Total equity", "EUR", f"={c}10+{c}11"),
        (14, "Balance check", "EUR", f"={c}8-{c}12"),
    ]


for sheet, rows_fn in (("Calc", calc_rows), ("BalanceSheet", bs_rows)):
    for i, c in enumerate(COLS):
        p = COLS[i - 1] if i else None
        header = str(MONTHS[i]) if not (sheet == "BalanceSheet" and c == "K") else "2027-07"
        for row, label, unit, formula in rows_fn(i, c, p):
            value = 0.0 if formula == "" else None
            if sheet == "Calc" and c == "Q" and row == 10:       # typed over a formula with a number
                formula, value = "", 41250.0
            add(sheet, c, row, label, unit, header, value, formula)

# Evaluate: repeat until values settle (handles the circular interest like iterative calc)
REF = re.compile(r"(?:(\w+)!)?([A-Z]{1,2})(\d+)")
vals = {f"{x['sheet']}!{x['cell']}": x["value"] for x in cells if x["row"] != 3}
forms = {f"{x['sheet']}!{x['cell']}": x["formula"] for x in cells if x["formula"]}
for k in forms:
    vals[k] = 0.0


def evaluate(key):
    sheet = key.split("!")[0]
    expr = REF.sub(lambda m: f"vals[{(m.group(1) or sheet) + '!' + m.group(2) + m.group(3)!r}]", forms[key][1:])
    return eval(expr)


for _ in range(200):
    delta = 0.0
    for k in forms:
        new = evaluate(k)
        delta = max(delta, abs(new - vals[k]))
        vals[k] = new
    if delta < 1e-9:
        break

for x in cells:
    if x["row"] != 3:
        x["value"] = round(vals[f"{x['sheet']}!{x['cell']}"], 4)

df = pd.DataFrame(cells)[["sheet", "cell", "row", "label", "unit", "header_month", "value", "formula"]]
if __name__ == "__main__":
    df.to_csv("model_export.csv", index=False)
    print(f"wrote model_export.csv with {len(df)} cells")
