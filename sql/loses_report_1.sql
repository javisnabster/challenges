SELECT
    Brand,
    COUNT(DISTINCT InventoryId) AS num_productos_en_perdida,
    COUNT(*) AS num_registros,
    SUM(Profit_Unitario * SalesQuantity) AS perdida_total_usd,
    ROUND(AVG(Profit_Unitario), 2) AS profit_promedio_unitario
FROM sales_analytics.gold_analytical_revenue
WHERE Profit_Unitario < 0
GROUP BY Brand
HAVING SUM(Profit_Unitario * SalesQuantity) < 0
ORDER BY perdida_total_usd ASC;