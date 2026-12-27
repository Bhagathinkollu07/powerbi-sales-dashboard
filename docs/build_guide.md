# Build the report (about 1-2 hours)

1. **Get data**: Power BI Desktop > Get Data > Text/CSV, load the 5 files in `data/`.
   Open Transform Data and apply the steps in `power_query/` (types, trimming, removing blanks and duplicate SalesID, Profit column).
2. **Date table**: Modeling > New table, paste `dax/date_table.dax`, mark it as the date table.
3. **Relationships**: set them up as in `docs/data_model.md`.
4. **Measures**: create a `_Measures` table and add the measures in `dax/measures.dax`.
5. **Pages**
   - *Overview*: KPI cards (Total Sales, Profit Margin %, Orders, Sales YoY Growth %), line chart of Total Sales and Sales LY by Year Month, bar chart of sales by Category, slicers for Year and Region.
   - *Targets*: matrix of Region x Month with Total Sales, Target, % of Target, conditional formatting on Target Status.
   - *Products*: table with Product Rank by Sales, Total Sales, Profit Margin %; drill-through to a product detail page.
   - *Product detail (drill-through)*: monthly sales and units for the selected product, split by region.
6. **Check the numbers**: compare a few totals with the CSVs (for example total 2025 sales in Excel vs the card).
7. **Save** as `Sales_Performance_Dashboard.pbix` in the repo root, and save page screenshots in `screenshots/` as `overview.png`, `targets.png`, `products.png`.
8. Optional: publish to Power BI Service and set scheduled refresh.
