import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración de la página
st.set_page_config(
    page_title="Dashboard - Life Expectancy",
    layout="wide"
)

# Título principal
st.title("Dashboard Interactivo - Esperanza de Vida Mundial (WHO)")

# Descripción inicial
st.write("""
Este dashboard presenta un análisis exploratorio de datos basado en el dataset
Life Expectancy (WHO), utilizado para estudiar factores relacionados con la
esperanza de vida en diferentes países.
""")

@st.cache_data
def cargar_datos():
    return pd.read_csv("Life Expectancy Data.csv")

# Cargar datos
df = cargar_datos()

# ==========================
# SIDEBAR - FILTROS
# ==========================

st.sidebar.header("Filtros")

estado = st.sidebar.selectbox(
    "Estado del país:",
    options=df["Status"].unique()
)

anio = st.sidebar.slider(
    "Selecciona el año:",
    int(df["Year"].min()),
    int(df["Year"].max()),
    int(df["Year"].max())
)

# Aplicar filtros

df_filtrado = df[
    (df["Status"] == estado) &
    (df["Year"] == anio)
]


# ==========================
# MÉTRICAS
# ==========================


st.subheader("Métricas principales")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Registros",
    len(df_filtrado)
)

col2.metric(
    "Esperanza de vida promedio",
    round(df_filtrado["Life expectancy "].mean(), 2)
)

col3.metric(
    "Desviación estándar",
    round(df_filtrado["Life expectancy "].std(), 2)
)

# ==========================
# EXPLORACIÓN DE DATOS
# ==========================

st.subheader("Datos filtrados")

st.dataframe(df_filtrado)


# ==========================
# VISUALIZACIONES
# ==========================

st.subheader("Visualizaciones")

st.write("""
Las siguientes visualizaciones nos permitirán explorar algunas de las relaciones más importantes
identificadas durante el análisis exploratorio de datos. Y es que estas gráficas facilitan la interpretación
de los resultados relacionados con la esperanza de vida, la escolaridad y los indicadores económicos.
""")

st.write("Relación entre escolaridad y esperanza de vida")

st.write("""
Esta gráfica nos permite observar cómo varía la esperanza de vida en función de los niveles
de escolaridad registrados en los diferentes países con respecto al tiempo.
""")

fig, ax = plt.subplots(figsize=(8,5))

sns.scatterplot(
    data=df_filtrado,
    x="Schooling",
    y="Life expectancy ",
    ax=ax
)

ax.set_title("Escolaridad vs Esperanza de Vida")

st.pyplot(fig)


# ==========================
# TENDENCIA TEMPORAL
# ==========================

st.subheader("Evolución de la esperanza de vida a través del tiempo")

st.write("""
La siguiente visualización nos muestra el comportamiento de la esperanza de vida promedio
a lo largo del periodo analizado (2000-2015).
""")

tendencia = (
    df[df["Status"] == estado]
    .groupby("Year")["Life expectancy "]
    .mean()
)

fig2, ax2 = plt.subplots(figsize=(8,5))

ax2.plot(
    tendencia.index,
    tendencia.values,
    marker="o"
)

ax2.set_title(
    f"Evolución de la esperanza de vida - {estado}"
)

ax2.set_xlabel("Año")
ax2.set_ylabel("Esperanza de vida promedio")

st.pyplot(fig2)


# ==========================
# RELACIÓN ENTRE PIB Y ESPERANZA DE VIDA
# ==========================

st.subheader("Relación entre PIB y esperanza de vida")

st.write("""
Esta gráfica nos permite explorar la relación existente entre el producto interno bruto (PIB)
y la esperanza de vida observada en los países seleccionados.
""")

fig3, ax3 = plt.subplots(figsize=(8,5))

sns.scatterplot(
    data=df_filtrado,
    x="GDP",
    y="Life expectancy ",
    ax=ax3
)

ax3.set_title("PIB vs Esperanza de vida")

st.pyplot(fig3)

# ==========================
# VALIDACIÓN ESTADÍSTICA
# ==========================

st.subheader("Validación estadística")

st.markdown("""
### Comparación entre países desarrollados y en desarrollo

Se realizó una comparación de la esperanza de vida entre países
desarrollados y países en desarrollo.

El resultado mostró diferencias claras entre ambos grupos.

**Resultado obtenido:**

- Estadístico t: 29.77
- Valor p: 2.46e-170

### Interpretación

Estos datos indican que la esperanza de vida promedio es mayor
en los países desarrollados. Y es que la diferencia observada es lo 
suficientemente grande como para considerar que no se debe al azar.

Esto mismo indica que factores relacionados con el nivel de desarrollo
de los países pueden estar asociados con una mejor esperanza de vida.
""")


# ==========================
# HALLAZGOS PRINCIPALES
# ==========================

st.subheader("Hallazgos principales")

st.markdown("""
### ¿Qué analicé?

Se estudió un conjunto de datos de la Organización mundial de la salud (OMS)
que contiene información de diferentes países entre los años 2000 y 2015.
El análisis contiene indicadores de salud, educación, mortalidad y economía,
con el propósito de comprender qué factores se relacionan con la esperanza de vida.

### ¿Qué encontré?

Los países con mayores niveles de escolaridad y mejores indicadores de
desarrollo presentan, en promedio, mayores niveles de esperanza de vida.
Asimismo, se encontraron diferencias claras entre países desarrollados
y países en desarrollo, siendo los primeros los que registran las mayores
esperanzas de vida durante el período analizado.

### ¿Qué significa?

Los resultados muestran que factores relacionados con la educación, las condiciones
económicas y el acceso a servicios de salud parecen estar relacionados con una
mejor calidad de vida y así mismo, con una mayor esperanza de vida de la población.

### ¿Qué se recomienda?

Se recomienda fortalecer las estrategias orientadas a mejorar el acceso a la educación,
la atención en la salud y las condiciones de desarrollo social, especialmente
en los países que presentan menores niveles de esperanza de vida, con el objetivo de mejorar 
la calidad de vida de la población, reducir las desigualdades y asi mismo, aumentar la esperanza de vida.

### Conclusión general

Para finalizar decimos que, los resultados obtenidos muestran que variables relacionadas
con la educación, el desarrollo económico y las condiciones de salud presentan una
relación importante con la esperanza de vida de la población. Por el otro lado, las
diferencias identificadas entre países desarrollados y en desarrollo evidencian la
importancia de fortalecer políticas orientadas al bienestar social y al mejoramiento
de las condiciones de vida de la población.

""")
