SELECT 
    DATE_TRUNC('month', transaction_date) AS sales_month,
    SUM(total_amount) AS monthly_revenue,
    COUNT(transaction_id) AS total_transactions
FROM 
    retail_sales
GROUP BY 
    sales_month
ORDER BY 
    sales_month;