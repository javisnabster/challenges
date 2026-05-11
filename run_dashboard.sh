

clear
echo ""
echo "🏃 INICIANDO EL DASHBOARD..."
echo "⚽ Pausa el partido, déjame levantar esto"
echo ""

# Primero, verificar si hay CSVs (son la base de todo)
if [ ! -d "exports" ]; then
    echo "❌ ESPERA... no hay carpeta de exports"
    echo "   Generando los CSVs rápido rápido..."
    echo ""
    python3 export_reports_simple.py
    echo ""
    echo "✅ Listo. Los CSVs ya están"
fi

# Instalar lo que falta (ojalá ya esté todo)
echo "📦 Instalando/verificando paquetes..."
python3 -m pip install -q streamlit plotly pandas duckdb 2>&1 | grep -v "already satisfied" || true
echo "   ✅ Listo"

# LISTO PARA LEVANTAR
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎉 DASHBOARD LEVANTÁNDOSE EN:"
echo "   http://localhost:8501"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 CTRL+C para salir (si la presentación sale mal)"
echo "   R en la terminal para recargar"
echo "   F5 en el navegador para refresh"
echo ""
echo "⚽ Vuelve al partido cuando esté listo"
echo ""

# FIRME, A LEVANTAR ESTO
streamlit run dashboard.py --logger.level=error 2>/dev/null || streamlit run dashboard.py
