# Customer Churn Prediction and Analysis – CIS286

**Intern ID:** CIS286 | **Name:** Arthi Ch | **Duration:** 8 weeks

An end-to-end telecom churn project: data cleaning, exploratory analysis, SQL queries, a Logistic Regression model, and a Power BI dashboard.

## Problem Statement
Losing customers is expensive for a telecom provider. This project finds which customers are most likely to churn, and which factors are linked to churn, so retention efforts can be targeted.

## Dataset
`data/raw/telco.csv`: 7,043 customers and 50 original columns (demographics, location, services, billing, satisfaction, churn details). The target is `Churn Label` (Yes = churned), giving 1,869 churned customers (**26.54%**) and 5,174 retained.

## Project Structure
```
Customer-Churn-Prediction-CIS286/
├── README.md
├── requirements.txt
├── main.py                      # entry point
├── src/churn_project.py         # cleaning, EDA charts, model, evaluation, SQLite export
├── data/
│   ├── raw/telco.csv
│   └── processed/               # cleaned data + test-set predictions (Power BI input)
├── models/                      # saved model pipelines (.joblib)
├── outputs/
│   ├── figures/                 # churn distribution, confusion matrix, ROC curve
│   ├── reports/                 # metrics JSON + classification reports
│   └── telco_churn.db           # SQLite database used by the SQL queries
├── sql/analysis_queries.sql
├── documentation/               # data notes, Power BI guide, report template
├── screenshots/                 # dashboard screenshots (add yours)
└── powerbi/                     # Customer_Churn_Dashboard.pbix + background images
```

## How to Run
```bash
git clone https://github.com/<your-username>/Customer-Churn-Prediction-CIS286.git
cd Customer-Churn-Prediction-CIS286
python -m venv venv && source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt

python main.py                         # default run
python main.py --exclude-satisfaction  # leakage-safe comparison run
```
Input: `data/raw/telco.csv`. Output: cleaned CSV and predictions in `data/processed/`, charts in `outputs/figures/`, metrics in `outputs/reports/`, model in `models/`, and the SQLite database in `outputs/`.

## Methodology
1. Create the binary target from `Churn Label`.
2. Exclude `Customer ID` (identifier) and `Customer Status`, `Churn Score`, `Churn Category`, `Churn Reason` (they reveal the outcome).
3. Impute missing values (median for numeric, most frequent for categorical), scale numeric features, one-hot encode categorical features.
4. Train a class-balanced Logistic Regression on an 80/20 stratified split (`random_state=42`).
5. Evaluate on the 1,409 held-out customers.

## Model Results (test set, 1,409 customers)
| Run | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Default (includes Satisfaction Score) | 0.9510 | 0.8920 | 0.9278 | 0.9096 | 0.9918 |
| `--exclude-satisfaction` | 0.8098 | 0.6019 | 0.8369 | 0.7002 | 0.9002 |

**Important caveat:** `Satisfaction Score` is almost a proxy for the outcome here. Every customer scoring 1 or 2 churned and every customer scoring 4 or 5 stayed. It is probably collected around the time of churn, so the default numbers are likely too optimistic for predicting churn in advance. The second row is the more realistic estimate. Both are reported for transparency.

## Key Findings (from the data)
- **Contract type:** month-to-month customers churn at 45.8%, versus 10.7% for one-year and 2.6% for two-year contracts.
- **Internet type:** Fiber Optic customers churn at 40.7%, versus 25.7% for Cable, 18.6% for DSL and 7.4% for customers with no internet service.
- **Payment method:** Mailed Check (36.9%) and Bank Withdrawal (34.0%) churn far more than Credit Card (14.5%).
- **Tenure:** churned customers averaged 18.0 months, versus 37.6 months for retained customers.
- **Price:** churned customers pay more per month on average ($74.44 vs $61.27).
- **Top churn reasons:** competitors with better devices (313) and better offers (311), followed by support staff attitude (220).

These are descriptive associations, not proof of cause.

## Power BI Dashboard
`powerbi/Customer_Churn_Dashboard.pbix` is a one-page dashboard titled **Telecom Customer Churn Analysis**, built on `data/processed/cleaned_telco_data.csv`.

- **KPI cards:** customer count, churned customers with churn rate, and monthly charge
- **Charts, each split by churn status:** customers by payment method, internet type, contract and tenure
- **Slicers:** contract, internet type and payment method, to filter the whole page

DAX measures are in `documentation/POWER_BI_GUIDE.md` and layout details in `powerbi/README.md`.

<!-- Add a screenshot: ![Dashboard](screenshots/dashboard_overview.png) -->
<img width="1163" height="802" alt="Screenshot 2026-11-28 120111" src="https://github.com/user-attachments/assets/7cb89dd6-cd2a-4a5f-8ded-83033bbb9cb6" />


## Tech Stack
Python, pandas, scikit-learn, matplotlib, seaborn, SQLite/SQL, Power BI
