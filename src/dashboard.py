import os
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

PG_HOST = os.getenv("PG_HOST", "localhost")
PG_PORT = os.getenv("PG_PORT", "5432")
PG_DB   = os.getenv("PG_DB", "iotdb")
PG_USER = os.getenv("PG_USER", "iotuser")
PG_PASS = os.getenv("PG_PASS", "iotpass")

engine = create_engine(f"postgresql+psycopg2://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_DB}")

def load_data(view_name):
    return pd.read_sql(f'SELECT * FROM {view_name}', engine)


tab1, tab2, tab3 = st.tabs([
    "📊 Média por Dispositivo",
    "⏰ Leituras por Hora",
    "🌡️ Máx/Mín por Dia"
])

# Media por dispositivo
with tab1:
    st.subheader("Média de Temperatura por Dispositivo")
    df_avg_temp = load_data("avg_temp_por_dispositivo")
    fig1 = px.bar(df_avg_temp, x="device_id", y="avg_temp")
    st.plotly_chart(fig1, use_container_width=True)


# Leituras por hora do dia
with tab2:
    st.subheader("Leituras por Hora do Dia")
    df_leituras_hora = load_data("leituras_por_hora")
    fig2 = px.line(df_leituras_hora, x="hora", y="contagem")
    st.plotly_chart(fig2, use_container_width=True)


# Temp max e min por dia
with tab3:
    st.subheader("Temperaturas Máximas e Mínimas por Dia")
    df_temp_max_min = load_data("temp_max_min_por_dia")
    fig3 = px.line(df_temp_max_min, x="data", y=["temp_max", "temp_min"])
    st.plotly_chart(fig3, use_container_width=True)
