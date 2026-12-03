import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Esperanza de Vida", layout="wide")
st.title("Análisis de Esperanza de Vida (OMS)")

df = pd.read_csv("Life Expectancy Data.csv")
df.columns = df.columns.str.strip()

pais = st.selectbox("Selecciona un país:", sorted(df["Country"].unique()))
df_filtrado = df[df["Country"] == pais]

fig = px.line(
    df_filtrado,
    x="Year",
    y="Life expectancy",
    markers=True,
    title=f"Evolución de la Esperanza de Vida en {pais}"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader(f"Datos históricos de {pais}")
st.dataframe(df_filtrado, use_container_width=True)import streamlit as st...
