# Power BI Business Performance Dashboard

An interactive Power BI report that tracks sales, profit, growth and targets vs. actuals across regions, products and sales reps.

> The data is **synthetic** (made by `scripts/generate_data.py` with a fixed seed). No real company data is used.

<!-- Add your screenshots after building the report:
![Overview](screenshots/overview.png)
![Targets](screenshots/targets.png)
-->

## Report pages

| Page | What it answers |
|---|---|
| Overview | How are sales, profit margin and orders trending? Are we growing vs. last year? |
| Targets | Which regions are on target this month, close, or below? |
| Products | Which products drive sales and margin? Drill through to any product. |
| Product detail | Monthly sales and units for one product, by region |

## Data

| File | Rows | Description |
|---|---|---|
| `data/sales.csv` | 16,585 | Order lines, 2024-2025 |
| `data/products.csv` | 80 | Product, category, cost and price |
| `data/regions.csv` | 5 | Regions |
| `data/sales_reps.csv` | 20 | Sales reps and their region |
| `data/targets.csv` | 120 | Monthly sales target per region |

## How it's built

- **Power Query** (`power_query/`): sets data types, trims text, removes blank and duplicate rows, adds a Profit column, so the report refreshes with no manual fixes
- **Data model** (`docs/data_model.md`): star schema, one fact table and four dimensions plus a date table, one-to-many single-direction relationships
- **DAX** (`dax/measures.dax`): Total Sales, Profit Margin %, YoY and MoM growth, YTD, 3-month rolling average, Target, % of Target, target status, product ranking
- **Interactivity**: slicers for year, region and category; drill-through from products to a detail page

## Build it yourself

Follow `docs/build_guide.md`. To make new data: `pip install pandas numpy` then `python scripts/generate_data.py`.

## Tools

Power BI Desktop, Power Query (M), DAX, Python (pandas) for the sample data.
