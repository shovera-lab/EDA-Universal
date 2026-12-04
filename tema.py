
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
TITULO = "Mi análisis de ventas"
ICONO = "📊"  # emoji que aparece en el título y en la pestaña del navegador
SUBTITULO = (
    "Carga un archivo, diagnostica su calidad, límpialo paso a paso viendo el código "
    "pandas de cada acción y explóralo con filtros, tablas dinámicas y gráficos interactivos."
)
PIE_DE_PAGINA = "Mi análisis de ventas · Inteligencia de negocios · Streamlit + pandas + Plotly"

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

COLOR_FONDO = "#071A1B"           # fondo de toda la página
COLOR_TARJETAS = "#102829"        # fondo de métricas, gráficos y barra lateral
COLOR_BORDES = "#20504B"          # líneas alrededor de las tarjetas
COLOR_TEXTO = "#D9F7F0"           # texto normal de toda la app
COLOR_TITULOS = "#F0FFFC"         # títulos de cada sección
COLOR_TEXTO_SECUNDARIO = "#83B9AE"  # descripciones y textos pequeños
COLOR_PRINCIPAL = "#00E5C0"       # botones, pestaña activa y detalles

# ---------------------------------------------------------------------------
# 4. ENCABEZADO (el banner grande de arriba)
# ---------------------------------------------------------------------------
# Es un degradado de 3 colores: inicio → centro → final
ENCABEZADO_COLOR_1 = "#064E45"
ENCABEZADO_COLOR_2 = "#008F83"
ENCABEZADO_COLOR_3 = "#00BFA5"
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
    "#00E5C0",  # 1. Turquesa brillante
    "#00A86B",  # 2. Verde esmeralda
    "#38BDF8",  # 3. Azul cielo
    "#A78BFA",  # 4. Violeta futurista
    "#FBBF24",  # 5. Ámbar
    "#F472B6",  # 6. Rosa
    "#FB7185",  # 7. Coral
    "#E2E8F0"   # 8. Plata clara
]

# Escala para valores de menor a mayor (del más claro al más oscuro)
SECUENCIAL = ["#D9FFF5", "#A7F3D0", "#6EE7B7", "#34D399", "#10B981", "#047857", "#064E45"]

# Escala para correlaciones: negativo → cero → positivo
DIVERGENTE = ["#F87171", "#FCA5A5", "#263F42", "#5EEAD4", "#00A88F"]

