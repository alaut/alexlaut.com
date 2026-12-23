"""Add a CPI column to public/assets/upro.csv.

  cpi    CPI-U, all items, U.S. city average, not seasonally adjusted,
         1982-84 = 100 (FRED series CPIAUCNS)

Months after the last release repeat the last published value.
"""

from io import StringIO
from pathlib import Path
from urllib.request import urlopen

import pandas as pd

CSV = Path(__file__).resolve().parents[1] / "public" / "assets" / "upro.csv"
SERIES = {"cpi": "CPIAUCNS"}


def fred(series_id):
    with urlopen(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}") as r:
        s = pd.read_csv(StringIO(r.read().decode()), index_col=0, parse_dates=True).iloc[:, 0]
    s.index = s.index.to_period("M")
    return s


def main():
    d = pd.read_csv(CSV, dtype={"month": str})[["month", "upro", "spx"]]
    months = pd.PeriodIndex(d["month"], freq="M")
    for col, sid in SERIES.items():
        s = fred(sid)
        full = s.reindex(pd.period_range(s.index[0], months[-1], freq="M")).ffill()
        d[col] = full.reindex(months).values
        last = s.index[-1]
        print(f"{col}: {sid} through {last}, carried to {months[-1]}")
    d["cpi"] = d["cpi"].round(3)
    d.to_csv(CSV, index=False, lineterminator="\n")


if __name__ == "__main__":
    main()
