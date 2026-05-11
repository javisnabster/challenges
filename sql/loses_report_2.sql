SELECT
    InventoryId,
    SUM(SalesQuantity) AS unidades_vendidas,
    ROUND(AVG(Margin_Unitario) * 100, 2) AS margen_promedio_pct,
    ROUND(SUM(Profit_Unitario * SalesQuantity), 2) AS perdida_total_usd,
    ROUND(AVG(Profit_Unitario), 2) AS profit_unitario_promedio
FROM sales_analytics.gold_analytical_revenue
WHERE Profit_Unitario < 0 AND SalesQuantity > 0
GROUP BY InventoryId
ORDER BY perdida_total_usd ASC
LIMIT 15;