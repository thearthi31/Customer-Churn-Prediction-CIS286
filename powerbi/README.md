# Power BI Dashboard

**File:** `Customer_Churn_Dashboard.pbix` (1 page, 1280 x 720)
**Data source:** `data/processed/cleaned_telco_data.csv` (table `cleaned_telco_data`, 7,043 rows)
**Assets:** `assets/dashboard_page_background.avif` (page background) and `assets/dashboard_wallpaper.jpg` (wallpaper)

## Page layout: "Telecom Customer Churn Analysis"
Subtitle: *Customer Retention | Churn Insights | Business Analytics*

| Section | Visual | Fields |
|---|---|---|
| KPI cards | Customers card | Customer ID |
| | Churn card | Churned Customers, Churn Rate (DAX measures) |
| | Monthly charge card | Monthly Charge |
| Charts (each split by Churn Label) | Clustered bar | Payment Method vs customer count |
| | Clustered column | Internet Type vs customer count |
| | Clustered column | Contract vs customer count |
| | Clustered column | Tenure in Months vs customer count |
| Slicers | Three slicers | Contract, Internet Type, Payment Method |

## Open it
Open the `.pbix` in Power BI Desktop. If the data source path breaks, use *Transform data → Data source settings → Change Source* and point it to `data/processed/cleaned_telco_data.csv`.

Dashboard screenshots go in `../screenshots/`. DAX measures are in `../documentation/POWER_BI_GUIDE.md`.
