CREATE OR REPLACE TABLE sales_analytics.stg_final_purchases AS
WITH sales_extraction AS (
SELECT 
    Store, 
    Brand, 
    InventoryId, 
    SalesDate,
    date_trunc('month', SalesDate) AS Periodo,
    SalesDollars,
    SalesQuantity,
    SalesPrice
FROM sales_analytics.ventas_finales)

SELECT 
    Store, 
    Brand, 
    InventoryId, 
    Periodo,
    SUM(SalesDollars) AS SalesDollars,
    SUM(SalesQuantity) AS SalesQuantity,
    AVG(SalesPrice) AS SalesPrice
FROM sales_extraction
GROUP BY 1,2,3,4;
