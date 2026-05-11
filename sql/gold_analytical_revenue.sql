CREATE OR REPLACE TABLE sales_analytics.gold_analytical_revenue AS
WITH stg_revenue AS (
SELECT 
    A.*, 
    B.*
FROM sales_analytics.stg_analytical_costs A
LEFT JOIN sales_analytics.stg_final_purchases B
    ON A.Store = B.Store AND A.Brand = B.Brand AND A.InventoryId = B.InventoryId AND A.Periodo = B.Periodo),

gold_revenue AS (
SELECT *,
    (SalesPrice - Costo_Unitario_Real) AS Profit_Unitario,
    CASE 
        WHEN SalesPrice > 0 THEN (SalesPrice - Costo_Unitario_Real) / SalesPrice
        ELSE 0 
    END AS Margin_Unitario
FROM stg_revenue
WHERE SalesPrice IS NOT NULL)

SELECT * FROM gold_revenue;



