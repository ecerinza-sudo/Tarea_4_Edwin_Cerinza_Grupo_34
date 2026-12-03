import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración general de la página
st.set_page_config(page_title="Dashboard Esperanza de Vida (OMS)", layout="wide")

# Carga y limpieza básica de datos
@st.cache_data
def cargar_datos():
    df = pd.read_csv("Life Expectancy Data.csv")
    df.columns = df.columns.str.strip()
    return df

df = cargar_datos()

# ==========================================
# 2. FILTROS (A la izquierda en st.sidebar)
# ==========================================
st.sidebar.header("Filtros")

# Filtro por Estado de desarrollo (multiselect como en la imagen)
estados_disponibles = sorted(df["Status"].dropna().unique())
estados_sel = st.sidebar.multiselect(
    "Estado del país (Status)",
    options=estados_disponibles,
    default=estados_disponibles
)

# Filtro por País
paises_disponibles = sorted(df[df["Status"].isin(estados_sel)]["Country"].unique())
paises_sel = st.sidebar.multiselect(
    "Países (vacío = todos)",
    options=paises_disponibles,
    default=[]
)

# Filtro por Rango de Años (slider)
anio_min = int(df["Year"].min())
anio_max = int(df["Year"].max())
rango_anios = st.sidebar.slider(
    "Rango de años",
    min_value=anio_min,
    max_value=anio_max,
    value=(anio_min, anio_max)
)

st.sidebar.markdown("---")
st.sidebar.caption("Fuente: Organización Mundial de la Salud (OMS) - Kaggle Dataset.")

# Aplicar filtros al DataFrame
df_filtrado = df[
    (df["Status"].isin(estados_sel)) &
    (df["Year"].between(rango_anios[0], rango_anios[1]))
]
if paises_sel:
    df_filtrado = df_filtrado[df_filtrado["Country"].isin(paises_sel)]

# ==========================================
# 1. TÍTULO Y CONTEXTO (st.title, st.caption)
# ==========================================
st.title("Análisis global de esperanza de vida (OMS)")
texto_paises = ", ".join(paises_sel[:5]) + ("..." if len(paises_sel) > 5 else "") if paises_sel else "Todos los países"
st.caption(
    f"Mostrando {len(df_filtrado):,} registros | Estado: {', '.join(estados_sel) if estados_sel else 'Ninguno'} | "
    f"Países: {texto_paises} | Años: {rango_anios[0]} - {rango_anios[1]}"
)

# Validar que existan datos con los filtros actuales
if df_filtrado.empty:
    st.warning("No hay registros que coincidan con los filtros seleccionados. Ajusta las opciones en la barra lateral.")
    st.stop()

# ==========================================
# 3. MÉTRICAS CLAVE (st.columns, st.metric)
# ==========================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Registros",
        value=f"{len(df_filtrado):,}"
    )

with col2:
    media_vida = df_filtrado["Life expectancy"].mean()
    st.metric(
        label="Esperanza de vida media",
        value=f"{media_vida:.1f} años"
    )

with col3:
    desv_vida = df_filtrado["Life expectancy"].std()
    st.metric(
        label="Desviación estándar",
        value=f"{desv_vida:.1f} años" if pd.notna(desv_vida) else "N/A"
    )

with col4:
    pib_medio = df_filtrado["GDP"].mean()
    st.metric(
        label="PIB per cápita medio",
        value=f"${pib_medio:,.0f} USD" if pd.notna(pib_medio) else "N/A"
    )

st.markdown("---")

# ==========================================
# 4. SECCIONES POR PESTAÑAS (st.tabs)
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs([
    "Exploración de datos",
    "Visualizaciones",
    "Comparativa por estado",
    "Hallazgos"
])

# ==========================================
# 5. CONTENIDO EN CADA SECCIÓN
# ==========================================
with tab1:
    st.subheader("Tabla de datos filtrados")
    st.dataframe(df_filtrado, use_container_width=True)

    st.subheader("Resumen por estado de desarrollo")
    resumen = (
        df_filtrado.groupby("Status", as_index=False)
        .agg(
            Registros=("Country", "count"),
            Esperanza_Vida_Media=("Life expectancy", "mean"),
            Desv_Estandar=("Life expectancy", "std"),
            Escolaridad_Media=("Schooling", "mean")
        )
        .round(2)
    )
    st.dataframe(resumen, use_container_width=True)

    with st.expander("Detalle técnico del dataset"):
        st.write(
            "El conjunto de datos proviene del Observatorio Mundial de la Salud (OMS) y abarca indicadores "
            "de salud, mortalidad, inmunización y factores socioeconómicos entre 2000 y 2015."
        )
        st.write("Columnas disponibles:", list(df_filtrado.columns))

with tab2:
    st.subheader("Tendencia y distribución de la esperanza de vida")
    col_g1, col_g2 = st.columns(2)

    with col_g1:
        evolucion = df_filtrado.groupby(["Year", "Status"], as_index=False)["Life expectancy"].mean()
        fig_linea = px.line(
            evolucion,
            x="Year",
            y="Life expectancy",
            color="Status",
            markers=True,
            title="Evolución anual promedio por estado",
            labels={"Year": "Año", "Life expectancy": "Esperanza de vida (años)", "Status": "Estado"}
        )
        st.plotly_chart(fig_linea, use_container_width=True)

    with col_g2:
        fig_box = px.box(
            df_filtrado,
            x="Status",
            y="Life expectancy",
            color="Status",
            title="Distribución de esperanza de vida por estado",
            labels={"Status": "Estado", "Life expectancy": "Esperanza de vida (años)"}
        )
        st.plotly_chart(fig_box, use_container_width=True)

    with st.expander("Detalle técnico de las gráficas"):
        st.write(
            "El gráfico de líneas muestra el promedio anual agrupado por clasificación de desarrollo. "
            "El diagrama de cajas permite identificar la mediana, los cuartiles y valores atípicos."
        )

with tab3:
    st.subheader("Relación entre factores socioeconómicos y esperanza de vida")
    df_disp = df_filtrado.dropna(subset=["Schooling", "Life expectancy", "GDP"])
    fig_scatter = px.scatter(
        df_disp,
        x="Schooling",
        y="Life expectancy",
        color="Status",
        hover_name="Country",
        title="Escolaridad vs. Esperanza de vida",
        labels={
            "Schooling": "Años de escolaridad",
            "Life expectancy": "Esperanza de vida (años)",
            "Status": "Estado"
        }
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    with st.expander("Detalle técnico de correlación"):
        corr = df_filtrado[["Life expectancy", "Schooling", "GDP", "Adult Mortality"]].corr().round(2)
        st.dataframe(corr, use_container_width=True)

with tab4:
    st.subheader("Principales hallazgos")
    st.markdown(
        """
        - **Brecha por desarrollo:** Los países desarrollados mantienen una esperanza de vida promedio significativamente superior frente a los países en desarrollo.
        - **Tendencia positiva:** Entre 2000 y 2015 se observa un crecimiento sostenido en la esperanza de vida global.
        - **Impacto educativo y económico:** Existe una correlación positiva fuerte entre los años de escolaridad y la longevidad de la población.
        """
    )

    with st.expander("Notas metodológicas"):
        st.write(
            "Los cálculos de promedios y desviaciones estándar se actualizan dinámicamente según los filtros "
            "seleccionados en el panel izquierdo (`st.sidebar`)."
        )
