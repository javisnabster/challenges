-- 1. Creamos la base de datos
CREATE SCHEMA IF NOT EXISTS sales_analytics;


-- 2. Crear tablas y cargar CSVs automáticamente
CREATE TABLE sales_analytics.compras_2017 AS 
SELECT * FROM read_csv_auto('../data/2017PurchasePricesDec.csv');

CREATE TABLE sales_analytics.inventario_inicial AS 
SELECT * FROM read_csv_auto('../data/BegInvFINAL12312016.csv');

CREATE TABLE sales_analytics.inventario_final AS 
SELECT * FROM read_csv_auto('../data/EndInvFINAL12312016.csv');

CREATE TABLE sales_analytics.invoice_purchases AS 
SELECT * FROM read_csv_auto('../data/InvoicePurchases12312016.csv');

CREATE TABLE sales_analytics.compras_finales AS 
SELECT * FROM read_csv_auto('../data/PurchasesFINAL12312016.csv');

CREATE TABLE sales_analytics.ventas_finales AS 
SELECT * FROM read_csv_auto('../data/SalesFINAL12312016.csv');



SELECT 'Base de datos configurada exitosamente' AS estatus;