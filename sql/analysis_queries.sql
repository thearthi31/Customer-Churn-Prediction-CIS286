-- Run against outputs/telco_churn.db (table: telco_customers)

-- 1. Churn distribution
SELECT [Churn Label], COUNT(*) AS customers FROM telco_customers GROUP BY [Churn Label];

-- 2. Customers by contract and churn status
SELECT Contract, [Churn Label], COUNT(*) AS customers FROM telco_customers GROUP BY Contract, [Churn Label];

-- 3. Average monthly charge: churned vs retained
SELECT [Churn Label], ROUND(AVG([Monthly Charge]),2) AS avg_monthly_charge FROM telco_customers GROUP BY [Churn Label];

-- 4. Customers by payment method and churn status
SELECT [Payment Method], [Churn Label], COUNT(*) AS customers FROM telco_customers GROUP BY [Payment Method], [Churn Label];

-- 5. Churn rate (%) by contract
SELECT Contract, COUNT(*) AS customers,
       ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS churn_rate_pct
FROM telco_customers GROUP BY Contract ORDER BY churn_rate_pct DESC;

-- 6. Churn rate (%) by internet type
SELECT COALESCE([Internet Type], 'No Internet') AS internet_type, COUNT(*) AS customers,
       ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS churn_rate_pct
FROM telco_customers GROUP BY 1 ORDER BY churn_rate_pct DESC;

-- 7. Average tenure (months) churned vs retained
SELECT [Churn Label], ROUND(AVG([Tenure in Months]),1) AS avg_tenure_months FROM telco_customers GROUP BY [Churn Label];

-- 8. Top churn reasons
SELECT [Churn Reason], COUNT(*) AS customers FROM telco_customers
WHERE Churn = 1 GROUP BY [Churn Reason] ORDER BY customers DESC LIMIT 10;
