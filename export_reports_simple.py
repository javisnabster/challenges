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

    if archivos_creados > 0:
        print(" Ejecuta streamlit")
    else:
        print("Algo salio mal")

if __name__ == '__main__':
    exportar_csvs()
