# Data model

Star schema with one fact table and four dimensions. All relationships are
one-to-many, single direction (dimension filters the fact).

```
           Date ('Date'[Date])
             |  1:*  Sales[OrderDate]
Products ----+---- Sales ---- SalesReps
 1:* ProductID       |  1:*      1:* SalesRepID
                     |
                  Regions ---- Targets
             1:* RegionID      1:* RegionID
```

| Table | Grain | Key columns |
|---|---|---|
| Sales | one row per order line | SalesID, OrderDate, ProductID, SalesRepID, RegionID |
| Products | one row per product | ProductID, Category |
| Regions | one row per region | RegionID |
| SalesReps | one row per rep | SalesRepID, RegionID |
| Targets | one row per region per month | RegionID, MonthStart |
| Date | one row per day | Date (marked as date table) |

**Targets** are monthly, so relate `Targets[MonthStart]` to `'Date'[Date]` and
`Targets[RegionID]` to `Regions[RegionID]`. Because MonthStart is always the
1st of the month, target measures work at month, quarter and year level.

Hide the ID columns in report view so users only see names.
