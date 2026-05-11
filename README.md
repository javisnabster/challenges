# Sales Analytics Challenge

## 🎯 iNDEX
1. [Context](#-Context)
2. [State of Art](#-State-of-Art)
3. [Data Architecture](#-Data-Architecture)
4. [Instructions](#-Instructions)
5. [Conclusions](#-conclusiones)

---

## 📋 Context

### Description

The main goal is to desing and implement a solution to answer some questions about Sales Data. In particular to get a better understanding of the profits and losses given the historical data.


### Available Data

| Dataset | Description |
|---------|-------------|
| BegInvFINAL12312016.csv | Initial inventory containing stock levels and prices per SKU and store |
| EndInvFINAL12312016.csv | Final inventory containing stock levels and prices per SKU and store |
| InvoicePurchases12312016.csv | Purchase invoices with quantity, amount and freight details |
| 2017PurchasePricesDec.csv | Purchase price catalog by brand and product |
| PurchasesFINAL12312016.csv | Complete 2016 purchase record by store, product and vendor |
| SalesFINAL12312016.csv | Complete 2016 sales record with quantity, price and sales date |


---

## State of Art

#### 1. Technolgies
- **DuckDB**: For data wharehouse simulation like BigQuery
- **Streamlit**: For data visualization simplicity
- **Pandas**: For state of art development.



#### 2. Business understanding

Given the next references:

##### References

Horngren, C. T., Datar, S. M., & Rajan, M. V. (2015). *Cost accounting: A managerial emphasis* (15th ed.). Pearson.

Chopra, S., & Meindl, P. (2016). *Supply chain management: Strategy, planning, and operation* (6th ed.). Pearson.

I took in consideration the next formulas in order to compute the required KPI's of profit and margin for the challenge:

##### Formulas

**Cost of Manufactured Goods (COGS)**
$$COGS = I_i + C_p - I_f$$

**Holding Cost**
$$C_A = \left(\frac{I_i + I_f}{2}\right) \times T_A \times c_a$$

**Invoice Cost**
$$C_F = \text{Invoiced Amount} \times \%_{fee}$$

**Lead Time Cost**
$$C_{LT} = C_p \times LT \times c_k$$

**Net Profit**
$$\text{Profit} = \text{Invoiced Amount} - (COGS + C_A + C_F + C_{LT})$$

**Margin Profit**
$$\text{Margin} = \left(\frac{\text{Profit}}{\text{Invoiced Amount}}\right) \times 100\%$$

---

## 🏗️ Data Architecture

### Data Pipeline Design

```
RAW DATA (CSVs)
       ↓
SOURCE LAYER
       ↓
STAGING LAYER
├── stg_analytical_costs.sql
└── stg_final_purchases.sql
       ↓
GOLD LAYER
└── gold_analytical_revenue.sql
       ↓
REPORTING LAYER
       ↓
EXPORT (CSVs)
       ↓
STREAMLIT DASHBOARD
```

---

## Instructions

### Requirements
```bash
python3 --version  # Python 3.7+
```

### Initial Setup

#### 1. Dependencies
```bash
python3 -m pip install pandas duckdb streamlit plotly
```

#### 2. Database Generation
```bash
cd /challenges
./scripts/ingest_data.sh
```

#### 3. Pipeline Execution
```bash
duckdb scripts/challenge.db < sql/stg_analytical_costs.sql
duckdb scripts/challenge.db < sql/stg_final_purchases.sql
duckdb scripts/challenge.db < sql/gold_analytical_revenue.sql
python3 export_reports_simple.py
./run_dashboard.sh
```


### Working Tree
```
challenges/
├── sql/
│   ├── database_creation.sql
│   ├── stg_analytical_costs.sql
│   ├── stg_final_purchases.sql
│   ├── gold_analytical_revenue.sql
│   ├── revenue_reports.sql
│   ├── revenue_reports_2.sql
│   ├── loses_report_1.sql
│   └── loses_report_2.sql
├── scripts/
│   ├── challenge.db
│   └── ingest_data.sh
├── exports/
│   ├── Top_10_Productos.csv
│   ├── Top_10_Marcas.csv
│   ├── Perdidas_por_Marca.csv
│   └── Productos_Criticos.csv
├── dashboard.py
├── export_reports_simple.py
├── run_dashboard.sh
└── README.md
```

---

## Claude Optimization

### Overview
This solution includes an automated Claude prompt generator that creates an optimized analysis prompt from processed sales data. Instead of requiring API calls, the system generates a structured text prompt that can be used with Claude locally on Annie's computer.

### How It Works
When running `export_reports_simple.py`, after generating the 4 CSV reports, the script automatically creates an optimized prompt (`prompt_for_annie.txt`) containing:
- **Structured Data Summary**: Top 5 products and brands with key metrics
- **Loss Analysis**: Top 3 brands and products with significant losses
- **Overall Metrics**: Total profit, average margin, and total losses
- **Analysis Task**: Clear instruction asking for 3 specific, actionable recommendations

### Using the Prompt
1. Run the export script: `python3 export_reports_simple.py`
2. Find the generated prompt: `exports/prompt_for_annie.txt`
3. Copy the entire prompt content
4. Paste it into Claude (web, desktop app, or Claude Code)
5. Claude will analyze the data and return top 3 recommendations for Annie

### Token Optimization
The prompt is designed to be concise (~2K tokens input) to ensure fast processing while maintaining all critical data points needed for meaningful analysis. This makes it efficient for local Claude usage without API overhead.

### Output Example
Annie receives exactly 3 actionable recommendations formatted as:
```
TOP 3 ACTIONABLE RECOMMENDATIONS FOR ANNIE:
1. [Specific action on products/brands with business impact]
2. [Action addressing identified losses]
3. [Action capitalizing on top performers]
```

---

## Conclusions

### What it worked Fine
- Data manipulation was a success because of the precise reaserch made previously 


### Future Fixes
- Negative numbers on costs, very likely because of data source bugs

---


