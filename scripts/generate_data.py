"""Create the synthetic CSVs used by the Power BI report (data/ folder).

Fixed seed, so the numbers are the same every time. All data is fake.
    python scripts/generate_data.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
OUT = Path(__file__).resolve().parents[1] / "data"
OUT.mkdir(exist_ok=True)

regions = pd.DataFrame({
    "RegionID": range(1, 6),
    "Region": ["Northeast", "Southeast", "Midwest", "Southwest", "West"],
})
cats = ["Office Supplies", "Furniture", "Technology", "Breakroom"]
products = pd.DataFrame({
    "ProductID": range(1, 81),
    "Product": [f"{cats[i % 4]} {i + 1:02d}" for i in range(80)],
    "Category": [cats[i % 4] for i in range(80)],
    "UnitCost": np.round(rng.uniform(4, 400, 80), 2),
})
products["UnitPrice"] = np.round(products.UnitCost * rng.uniform(1.2, 1.8, 80), 2)
reps = pd.DataFrame({
    "SalesRepID": range(1, 21),
    "SalesRep": [f"Rep {i:02d}" for i in range(1, 21)],
    "RegionID": [(i % 5) + 1 for i in range(20)],
})

days = pd.date_range("2024-01-01", "2025-12-31", freq="D")
rows = []
for d in days:
    n = rng.poisson(22 * (1.25 if d.month in (3, 6, 9, 12) else 1.0) * (0.4 if d.dayofweek >= 5 else 1.0)
                    * (1 + 0.0004 * (d - days[0]).days))
    for _ in range(n):
        p = products.iloc[rng.integers(80)]
        r = reps.iloc[rng.integers(20)]
        q = int(rng.integers(1, 12))
        disc = float(rng.choice([0, 0, 0, 0.05, 0.1]))
        rows.append([d.date(), int(p.ProductID), int(r.SalesRepID), int(r.RegionID), q,
                     p.UnitPrice, round(q * p.UnitPrice * (1 - disc), 2), round(q * p.UnitCost, 2)])
sales = pd.DataFrame(rows, columns=["OrderDate", "ProductID", "SalesRepID", "RegionID",
                                    "Quantity", "UnitPrice", "SalesAmount", "CostAmount"])
sales.insert(0, "SalesID", range(1, len(sales) + 1))

# monthly targets per region: 8% above the same month last year (2024 uses a flat base)
m = sales.assign(Month=pd.to_datetime(sales.OrderDate).dt.to_period("M").dt.to_timestamp())
actual = m.groupby(["RegionID", "Month"]).SalesAmount.sum().reset_index()
targets = []
for (rid, mon), amt in actual.set_index(["RegionID", "Month"]).SalesAmount.items():
    prev = actual[(actual.RegionID == rid) & (actual.Month == mon - pd.DateOffset(years=1))]
    base = prev.SalesAmount.iloc[0] if len(prev) else amt * float(rng.uniform(0.9, 1.1))
    targets.append([rid, mon.date(), round(base * 1.08, -2)])
targets = pd.DataFrame(targets, columns=["RegionID", "MonthStart", "TargetAmount"])

for name, df in [("sales", sales), ("products", products), ("regions", regions),
                 ("sales_reps", reps), ("targets", targets)]:
    df.to_csv(OUT / f"{name}.csv", index=False)
    print(f"{name}.csv: {len(df):,} rows")
