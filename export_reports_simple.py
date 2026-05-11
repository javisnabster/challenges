#!/usr/bin/env python3
"""
SCRIPT: Exportar Reports a CSV
"""

import os
import pandas as pd
import duckdb
from datetime import datetime

# CONFIG
DB_PATH = './scripts/challenge.db'

# ==================== FUNCIONES ====================

def leer_sql(archivo):
    """Lee un archivo SQL y lo ejecuta
    """
    with open(f'./sql/{archivo}', 'r') as f:
        sql = f.read()

    try:
        conn = duckdb.connect(DB_PATH, read_only=True)
        df = conn.execute(sql).df()
        conn.close()
        return df
    except Exception as e:
        print(f"   Error en {archivo}: {str(e)}")
        return None

def generar_prompt_para_annie():
    """Genera un prompt optimizado para Annie usando Claude localmente
    """
    try:
        # Leer los CSVs generados
        productos = pd.read_csv('./exports/Top_10_Productos.csv')
        marcas = pd.read_csv('./exports/Top_10_Marcas.csv')
        perdidas = pd.read_csv('./exports/Perdidas_por_Marca.csv')
        productos_criticos = pd.read_csv('./exports/Productos_Criticos.csv')

        # Extraer datos resumidos
        top_5_productos = productos.head(5)[['InventoryId', 'sum_profit', 'sum_margin']].to_string(index=False)
        top_5_marcas = marcas.head(5)[['Brand', 'sum_profit', 'sum_margin']].to_string(index=False)
        top_3_perdidas = perdidas.head(3)[['Brand', 'perdida_total_usd', 'num_productos_en_perdida']].to_string(index=False)
        top_3_criticos = productos_criticos.head(3)[['InventoryId', 'perdida_total_usd', 'unidades_vendidas']].to_string(index=False)

        # Calcular totales generales
        total_profit = productos['sum_profit'].sum()
        total_margin = productos['sum_margin'].mean()
        total_perdidas = perdidas['perdida_total_usd'].sum()

        # Construir el prompt
        prompt = f"""SALES ANALYTICS PROMPT - OPTIMIZED FOR CLAUDE ANALYSIS

You are a sales and supply chain analyst. Analyze the following retail business data and provide exactly 3 concrete, actionable recommendations that Annie (the business owner) should implement immediately to improve profitability and reduce losses.

BUSINESS DATA SUMMARY:

TOP 5 PERFORMING PRODUCTS (by profit):
{top_5_productos}

TOP 5 PERFORMING BRANDS (by profit):
{top_5_marcas}

TOP 3 BRANDS WITH HIGHEST LOSSES:
{top_3_perdidas}

TOP 3 CRITICAL PRODUCTS (with losses):
{top_3_criticos}

OVERALL METRICS:
- Total Profit: ${total_profit:,.2f}
- Average Margin: {total_margin:.2f}%
- Total Losses: ${total_perdidas:,.2f}

ANALYSIS TASK:
Based on the data above, provide exactly 3 specific, measurable recommendations that Annie should take immediately:

1. [Action 1 - Focus on specific products/brands with clear business impact]
2. [Action 2 - Address identified losses or inefficiencies]
3. [Action 3 - Capitalize on top performing items]

Format your response as:
TOP 3 ACTIONABLE RECOMMENDATIONS FOR ANNIE:
1. [Recommendation]
2. [Recommendation]
3. [Recommendation]
"""

        return prompt

    except FileNotFoundError as e:
        print(f"   ⚠️  Error: CSVs not found yet: {str(e)}")
        return None

def exportar_csvs():
    """Función principal: lee queries y exporta a CSVs
    """

    reportes = {
        'revenue_reports.sql': 'Top_10_Productos.csv',
        'revenue_reports_2.sql': 'Top_10_Marcas.csv',
        'loses_report_1.sql': 'Perdidas_por_Marca.csv',
        'loses_report_2.sql': 'Productos_Criticos.csv',
    }

    os.makedirs('./exports', exist_ok=True)

    print("\n📁 Exportando reports a CSV...")
    print("   (esto toma ~10 segundos)\n")

    archivos_creados = 0

    for sql_file, csv_name in reportes.items():
        print(f"   📝 {sql_file}...", end=" ")

        df = leer_sql(sql_file)

        if df is None or len(df) == 0:
            print("⚠️  sin datos")
            continue

        csv_path = f'./exports/{csv_name}'
        df.to_csv(csv_path, index=False)
        print(f"✅ ({len(df)} filas)")
        archivos_creados += 1

    print(f"\n{'='*50}")
    print(f"{archivos_creados} archivos generados en ./exports/")
    print(f"{'='*50}\n")

    # Generar prompt optimizado para Annie
    if archivos_creados > 0:
        print("📋 Generando prompt optimizado para Claude...\n")
        prompt = generar_prompt_para_annie()

        if prompt:
            prompt_path = './exports/prompt_for_annie.txt'
            with open(prompt_path, 'w', encoding='utf-8') as f:
                f.write(prompt)
            print(f"✅ Prompt generado: {prompt_path}")
            print(f"\n🚀 Próximos pasos:")
            print(f"   1. Abre el archivo: {prompt_path}")
            print(f"   2. Copia todo el contenido")
            print(f"   3. Pégalo en Claude (o usa Claude Code)")
            print(f"   4. Annie recibirá las 3 recomendaciones\n")
        else:
            print(" Ejecuta streamlit")
    else:
        print("Algo salio mal")

if __name__ == '__main__':
    exportar_csvs()
