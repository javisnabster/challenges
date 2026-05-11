WITH top_10_products AS (
    SELECT 
        InventoryId,
        SUM(Profit_Unitario) AS sum_profit,
        SUM(Margin_Unitario) AS sum_margin,
        RANK() OVER (ORDER BY SUM(Profit_Unitario) DESC) as rank_profit,
        RANK() OVER (ORDER BY SUM(Margin_Unitario) DESC) as rank_margin
    FROM sales_analytics.gold_analytical_revenue
    GROUP BY InventoryId
)

SELECT * FROM top_10_products 
WHERE rank_profit <= 10 OR rank_margin <= 10
ORDER BY rank_profit ASC;


