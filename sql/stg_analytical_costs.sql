CREATE OR REPLACE TABLE sales_analytics.stg_analytical_costs AS
WITH inventario_final AS (
    SELECT 
        Store, 
        Brand,
        InventoryId,
        endDate,
        Price as FinalPrice,
        onHand as FinalOnHand
    FROM sales_analytics.inventario_final
),

inventario_inicial AS (
    SELECT 
        Store, 
        Brand,
        InventoryId,
        startDate,
        Price as InitialPrice,
        onHand as InitialOnHand
    FROM sales_analytics.inventario_inicial
),


invoice_purchases AS (
    SELECT 
        VendorNumber,
        InvoiceDate,
        PODate,
        PONumber,
        Freight,
        Dollars as InvoiceDollars,
        Quantity as InvoiceQuantity
    FROM sales_analytics.invoice_purchases
),


compras_finales AS (
    SELECT 
        *
    FROM sales_analytics.compras_finales
),


inventory_purchases as (
    SELECT 
       A.*,
       B.InitialPrice,  
       B.InitialOnHand,
       C.FinalPrice,
       C.FinalOnHand
    FROM compras_finales A
    FULL JOIN inventario_inicial B
        ON A.Store = B.Store AND A.Brand = B.Brand AND A.InventoryId = B.InventoryId
    FULL JOIN inventario_final C
        ON A.Store = C.Store AND A.Brand = C.Brand AND A.InventoryId = C.InventoryId
    WHERE A.ReceivingDate > B.startDate AND A.ReceivingDate < C.endDate
),

cost_inventory_invoice AS (
    SELECT 
        A.*,
        B.InvoiceDate,
        B.PODate,
        B.PONumber,
        B.Freight,
        B.InvoiceDollars,
        B.InvoiceQuantity
    FROM inventory_purchases A
    LEFT JOIN invoice_purchases B
        ON A.VendorNumber = B.VendorNumber AND A.PODate = B.PODate AND A.PONumber = B.PONumber
),


cost_inventory_invoice_1 AS (
    SELECT 
        A.*,
        (ReceivingDate - PODate) as LeadTime,
        date_trunc('month', ReceivingDate) AS Periodo
    FROM cost_inventory_invoice A
),

agregado as (
SELECT 
    Store, 
    Brand, 
    InventoryId, 
    Periodo,
    AVG(FinalPrice) AS FinalPrice,
    AVG(InitialPrice) AS InitialPrice,
    SUM(FinalOnHand) AS FinalOnHand,
    SUM(InitialOnHand) AS InitialOnHand,
    SUM(InvoiceDollars) AS InvoiceDollars,
    AVG(LeadTime) AS LeadTime,
    SUM(Dollars) AS Dollars,
    SUM(InvoiceQuantity) AS InvoiceQuantity,
    SUM(Freight) AS Freight
FROM cost_inventory_invoice_1
GROUP BY 1,2,3,4),


agregado_2 AS (
SELECT 
    *,
    (InitialOnHand * InitialPrice) + (Dollars + Freight) - (FinalOnHand * FinalPrice)  AS Costo_Inventario,
    ((InitialOnHand + FinalOnHand) / 2) * 0.0005 * 30 AS costo_almacenaje,
    (LeadTime * Dollars * (0.0615 / 30)) AS Costo_LT 
FROM agregado),


agregado_3 AS (
SELECT 
    *,
    (Costo_Inventario + costo_almacenaje + Costo_LT) AS Costo_Final_Total,
    
    CASE 
        WHEN InvoiceQuantity > 0 THEN (Costo_Inventario + costo_almacenaje + Costo_LT) / InvoiceQuantity 
        ELSE 0 
    END AS Costo_Unitario_Real
FROM agregado_2)

SELECT * FROM agregado_3 WHERE Costo_Final_Total > 0;