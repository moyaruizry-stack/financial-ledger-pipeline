-- query 1: summary of total income vs expenses split by account type (debit vs credit)
SELECT
    Account_Type,
    Flow_Type,
    ROUND(SUM(Amount), 2) as Total_Volume,
    COUNT(*) as Transaction_Count
FROM transactions
GROUP BY Account_Type, Flow_Type;

-- query 2: top expense categories ranking where money is being spent
SELECT
    Category,
    ROUND(SUM(Amount), 2) as Total_Spent
FROM transactions
WHERE Flow_Type = 'Outflow'
GROUP BY Category
ORDER BY Total_Spent DESC;

-- query 3: identify credit card usage velocity (are they spending heavily on credit? debit?)
SELECT
    Transaction_Date,
    Description,
    Amount
FROM transactions
WHERE Account_Type = 'Visa_Credit' AND Flow_Type = 'Outflow'
ORDER BY Amount DESC
LIMIT 5;