# Power BI Dashboard Guide

Import `data/processed/cleaned_telco_data.csv` after running the Python project.

Suggested visuals:
- KPI cards: total customers, churned customers, churn rate and retained customers.
- Churn by Contract, Internet Type, Payment Method and Quarter.
- Churn by age, senior citizen status and dependents.
- Churn by monthly charge and tenure.
- Optional prediction review using `test_customer_predictions.csv`.

DAX:
```DAX
Total Customers = COUNTROWS('cleaned_telco_data')
Churned Customers = CALCULATE(COUNTROWS('cleaned_telco_data'), 'cleaned_telco_data'[Churn Label] = "Yes")
Churn Rate = DIVIDE([Churned Customers], [Total Customers], 0)
Retained Customers = CALCULATE(COUNTROWS('cleaned_telco_data'), 'cleaned_telco_data'[Churn Label] = "No")
```
Distinguish historical churn visuals from model predictions.
