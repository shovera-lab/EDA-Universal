"""
🎨 TEMA VISUAL DEL DASHBOARD
============================
Este es el ÚNICO archivo que necesitas editar para cambiar cómo se ve la app.

Reglas:
  1. Cambia solo lo que está a la DERECHA del signo "=".
  2. Los colores van entre comillas y en formato hexadecimal: "#1d4ed8".
     Busca colores en: https://htmlcolorcodes.com/es/
  3. No borres ningún nombre de la izquierda (la app los necesita).
  4. Guarda el archivo (Ctrl + S) y recarga la página del dashboard.

Si algo se daña, vuelve a copiar este archivo desde GitHub.
"""

# ---------------------------------------------------------------------------
# 1. TEXTOS DE LA APP
# ---------------------------------------------------------------------------
TITULO = "Mi análisis de ventas FM"
ICONO = "📊"  # emoji que aparece en el título y en la pestaña del navegador
SUBTITULO = (
    "Carga un archivo, diagnostica su calidad, límpialo paso a paso viendo el código "
    "pandas de cada acción y explóralo con filtros, tablas dinámicas y gráficos interactivos."
)
PIE_DE_PAGINA = "Mi análisis de ventas FM · Business Intelligence · Streamlit + pandas + Plotly"

# ---------------------------------------------------------------------------
# 2. TIPOGRAFÍA
# ---------------------------------------------------------------------------
# Nombre de una fuente de Google Fonts (https://fonts.google.com), por ejemplo:
# "Inter", "Poppins", "Roboto", "Montserrat", "Nunito", "Lato"
FUENTE = "Inter"
TAMANO_TEXTO_GRAFICOS = 13  # tamaño de letra dentro de los gráficos

# ---------------------------------------------------------------------------
# 3. COLORES GENERALES
# ---------------------------------------------------------------------------
# ¿Tema oscuro? Pon True y cambia también los colores de abajo a tonos oscuros
# (fondo y tarjetas oscuros, texto y títulos claros).
MODO_OSCURO = True

COLOR_FONDO = "#080B18"           # fondo de toda la página
COLOR_TARJETAS = "#12182B"        # fondo de métricas, gráficos y barra lateral
COLOR_BORDES = "#29365E"          # líneas alrededor de las tarjetas
COLOR_TEXTO = "#E6ECFF"           # texto normal de toda la app
COLOR_TITULOS = "#FFFFFF"         # títulos de cada sección
COLOR_TEXTO_SECUNDARIO = "#A5B4D4"  # descripciones y textos pequeños
COLOR_PRINCIPAL = "#2979FF"       # botones, pestaña activa y detalles

# ---------------------------------------------------------------------------
# 4. ENCABEZADO (el banner grande de arriba)
# ---------------------------------------------------------------------------
# Es un degradado de 3 colores: inicio → centro → final
ENCABEZADO_COLOR_1 = "#172554"
ENCABEZADO_COLOR_2 = "#4C1D95"
ENCABEZADO_COLOR_3 = "#7C3AED"
ENCABEZADO_COLOR_TEXTO = "#FFFFFF"

# ---------------------------------------------------------------------------
# 5. FORMA
# ---------------------------------------------------------------------------
REDONDEO = 18  # qué tan redondeadas son las esquinas (0 = cuadradas, 30 = muy redondas)
SOMBRAS = True  # True = tarjetas con sombra · False = diseño plano

# ---------------------------------------------------------------------------
# 6. COLORES DE LOS GRÁFICOS
# ---------------------------------------------------------------------------
# Colores para las categorías, en orden (1.ª categoría, 2.ª, 3.ª…).
# Deja al menos 8 colores y procura que se distingan bien entre sí.
PALETA = [
    "#2979FF",  # Azul eléctrico
    "#A855F7",  # Púrpura futurista
    "#00D4FF",  # Cian brillante
    "#F59E0B",  # Ámbar
    "#EC4899",  # Rosa neón
    "#22C55E",  # Verde esmeralda
    "#F97316",  # Naranja intenso
    "#E2E8F0"   # Plata clara
]

# Escala para valores de menor a mayor (del más claro al más oscuro)
SECUENCIAL = ["#DBEAFE", "#BFDBFE", "#93C5FD", "#60A5FA", "#3B82F6", "#2563EB", "#1E3A8A"]

# Escala para correlaciones: negativo → cero → positivo
DIVERGENTE = ["#F87171", "#FDA4AF", "#29324D", "#A78BFA", "#7C3AED"]


