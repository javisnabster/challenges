#!/usr/bin/env python3
"""
DASHBOARD: Sales Analytics
Creado a: 23:45 en pleno Cuartos de Final
Estado: FUNCIONA (NO preguntes cómo, solo funciona)
Nota: Está comentado porque mañana no voy a recordar qué hace nada

TODO para próxima semana:
  - [ ] Agregar gráficos más bonitos
  - [ ] Hacer un mapa de tiendas
  - [ ] Agregar filtros por rango de fechas
  - [ ] LIMPIEZA DE CÓDIGO (esto es un desastre)
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

# ==================== CONFIG (No toques nada aquí) ====================
st.set_page_config(
    page_title="📊 Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS que copy-paste de internet
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .header {
        color: #667eea;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .subheader {
        color: #764ba2;
        font-size: 1.5em;
        font-weight: bold;
        margin-top: 30px;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ==================== FUNCIONES ====================

@st.cache_data
def cargar_csv(nombre):
    """Carga un CSV
    @st.cache_data = "guarda el CSV en memoria para que no lo lea 100 veces"
    (sin esto el dashboard sería más lento que tortuga)
    """
    ruta = f'./exports/{nombre}'
    if os.path.exists(ruta):
        return pd.read_csv(ruta)
    else:
        st.warning(f"⚠️ Archivo no encontrado: {nombre}")
        return pd.DataFrame()

# ==================== PÁGINA ====================

# Títulos (más o menos formales)
st.markdown('<div class="header">📊 Sales Analytics Dashboard</div>', unsafe_allow_html=True)

st.divider()

# ==================== SIDEBAR (la navegación) ====================
with st.sidebar:
    st.title("🎛️ MENÚ")
    pagina = st.radio(
        "Elige qué ver:",
        ["⭐ Top Productos",
         "🏆 Top Marcas",
         "📉 Análisis de Pérdidas"]
    )

# ==================== PÁGINA 1: TOP PRODUCTOS ====================
if pagina == "⭐ Top Productos":
    st.markdown('<div class="subheader">Top Productos</div>',
                unsafe_allow_html=True)

    df = cargar_csv('Top_10_Productos.csv')

    if not df.empty:
        # Filtros simples (no complicar más)
        col1, col2 = st.columns(2)
        with col1:
            metrica = st.selectbox(
                "¿Por cuál métrica?",
                ["Profit", "Margin"],
                index=0,
                help="Profit = dinero absoluto. Margin = porcentaje"
            )

        with col2:
            orden = st.selectbox("¿Cómo ordenar?", ["Descendente", "Ascendente"])

        # Lógica para filtrar
        col_orden = 'rank_profit' if metrica == "Profit" else 'rank_margin'
        ascendente = orden == "Ascendente"
        df_filtrado = df.sort_values(col_orden, ascending=ascendente)

        # Mostrar tabla
        st.dataframe(df_filtrado, use_container_width=True, hide_index=True)

        # Gráficos (sin mucho esfuerzo, Plotly se encarga)
        col1, col2 = st.columns(2)

        with col1:
            # Gráfico 1: Barras de profit
            fig = px.bar(
                df_filtrado.head(10),
                x='InventoryId',
                y='sum_profit',
                title='Profit por Producto',
                color='sum_profit',
                color_continuous_scale='Viridis'
            )
            fig.update_xaxes(tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Gráfico 2: Barras de margin
            fig = px.bar(
                df_filtrado.head(10),
                x='InventoryId',
                y='sum_margin',
                title='Margin por Producto',
                color='sum_margin',
                color_continuous_scale='RdYlGn'
            )
            fig.update_xaxes(tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)

        # Gráfico fancy (scatter plot)
        st.markdown("---")
        fig = px.scatter(
            df_filtrado,
            x='sum_margin',
            y='sum_profit',
            size='sum_profit',
            hover_data=['InventoryId', 'rank_profit'],
            title=' ',
            color='sum_profit',
            color_continuous_scale='Viridis'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.error("❌ No hay datos")

# ==================== PÁGINA 2: TOP MARCAS ====================
elif pagina == "🏆 Top Marcas":
    st.markdown('<div class="subheader">Top Marcas</div>',
                unsafe_allow_html=True)

    df = cargar_csv('Top_10_Marcas.csv')

    if not df.empty:
        # Los mismos filtros de arriba
        col1, col2 = st.columns(2)
        with col1:
            metrica = st.selectbox(
                "¿Por cuál métrica?",
                ["Profit", "Margin"],
                index=0,
                key="top_marcas_metrica"
            )

        with col2:
            orden = st.selectbox(
                "¿Cómo ordenar?",
                ["Descendente", "Ascendente"],
                key="top_marcas_orden"
            )

        col_orden = 'rank_profit' if metrica == "Profit" else 'rank_margin'
        ascendente = orden == "Ascendente"
        df_filtrado = df.sort_values(col_orden, ascending=ascendente)

        # Tabla
        st.dataframe(df_filtrado, use_container_width=True, hide_index=True)

        # Gráficos
        col1, col2 = st.columns(2)

        with col1:
            fig = px.bar(
                df_filtrado.head(10),
                x='brand',
                y='sum_profit',
                title='Profit por Marca',
                color='sum_profit',
                color_continuous_scale='Blues'
            )
            fig.update_xaxes(tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.bar(
                df_filtrado.head(10),
                x='brand',
                y='sum_margin',
                title='Margin por Marca',
                color='sum_margin',
                color_continuous_scale='Greens'
            )
            fig.update_xaxes(tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)

        # Pie chart (porque se ve bonito en presentaciones)
        st.markdown("---")
        fig = px.pie(
            df_filtrado.head(10),
            names='brand',
            values='sum_profit',
            title=' '
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.error("❌ No hay datos")

# ==================== PÁGINA 3: ANÁLISIS DE PÉRDIDAS ====================
elif pagina == "📉 Análisis de Pérdidas":
    st.markdown('<div class="subheader">Análisis de Pérdidas</div>',
                unsafe_allow_html=True)

    # Tabs para separar dos análisis
    tab1, tab2 = st.tabs(["Pérdidas por Marca", "Productos Críticos"])

    # TAB 1: Pérdidas por Marca
    with tab1:
        df = cargar_csv('Perdidas_por_Marca.csv')

        if not df.empty:

            st.dataframe(df, use_container_width=True, hide_index=True)

            col1, col2 = st.columns(2)

            with col1:
                # Top marcas que pierden plata
                top_10 = df.nsmallest(10, 'perdida_total_usd')
                fig = px.bar(
                    top_10,
                    x='Brand',
                    y='perdida_total_usd',
                    title='Marcas con Más Pérdida',
                    color='perdida_total_usd',
                    color_continuous_scale='Reds'
                )
                fig.update_layout(yaxis_title="Pérdida ($)")
                fig.update_xaxes(tickangle=-45)
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                # Cuál marca tiene más productos rotos
                fig = px.bar(
                    df.nlargest(10, 'num_productos_en_perdida'),
                    x='Brand',
                    y='num_productos_en_perdida',
                    title='Marca con Más Productos Rotos',
                    color='num_productos_en_perdida',
                    color_continuous_scale='Oranges'
                )
                fig.update_layout(yaxis_title="Cantidad")
                fig.update_xaxes(tickangle=-45)
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Sin productos en pérdida")

    # TAB 2: Productos Críticos
    with tab2:
        df = cargar_csv('Productos_Criticos.csv')

        if not df.empty:

            st.dataframe(df, use_container_width=True, hide_index=True)

            col1, col2 = st.columns(2)

            with col1:
                # Cuánto pierden estos productos
                fig = px.bar(
                    df,
                    x='InventoryId',
                    y='perdida_total_usd',
                    title='Pérdida Total por Producto',
                    color='perdida_total_usd',
                    color_continuous_scale='Reds'
                )
                fig.update_layout(yaxis_title="Pérdida ($)")
                fig.update_xaxes(tickangle=-45)
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                # Cuánto se vende (aunque sea perdiendo)
                fig = px.bar(
                    df,
                    x='InventoryId',
                    y='unidades_vendidas',
                    title='Volumen Vendido',
                    color='unidades_vendidas',
                    color_continuous_scale='Purples'
                )
                fig.update_layout(yaxis_title="Unidades")
                fig.update_xaxes(tickangle=-45)
                st.plotly_chart(fig, use_container_width=True)

            # Scatter plot para ver relaciones
            st.markdown("---")
            fig = px.scatter(
                df,
                x='margen_promedio_pct',
                y='perdida_total_usd',
                size='unidades_vendidas',
                hover_data=['InventoryId'],
                title=' ',
                color='perdida_total_usd',
                color_continuous_scale='Reds'
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Sin productos críticos")

