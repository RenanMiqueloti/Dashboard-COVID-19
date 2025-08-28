import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="COVID-19 Dashboard", layout="wide")
st.title("📊 Dashboard COVID-19 (Dados da Johns Hopkins)")

@st.cache_data(show_spinner=True)
def load_data():
    url = "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_global.csv"
    df = pd.read_csv(url)
    df = df.drop(columns=["Lat", "Long", "Province/State"])
    df = df.groupby("Country/Region").sum().T
    df.index = pd.to_datetime(df.index)
    df = df.diff().fillna(0)  # Novos casos por dia
    df = df.clip(lower=0)     # Remove valores negativos
    return df

df = load_data()
countries = df.columns.tolist()
country = st.selectbox("Escolha um país", sorted(countries), index=0)

dfc = df[country].to_frame(name="new_cases")
dfc["new_cases_7d"] = dfc["new_cases"].rolling(7).mean()

col1, col2 = st.columns(2)
col1.metric("Total de casos", f"{int(dfc['new_cases'].sum()):,}".replace(",", "."))
col2.metric("Última data", str(dfc.index.max().date()))

st.subheader("Novos casos diários (7 dias média)")
fig = px.line(dfc, x=dfc.index, y=["new_cases", "new_cases_7d"],
              labels={"value": "casos", "index": "data"})
st.plotly_chart(fig, use_container_width=True)
