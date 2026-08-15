from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Retail Sales Forecasting",
    page_icon=":chart_with_upwards_trend:",
    layout="wide",
)

DATA_DIR = Path(__file__).resolve().parent / "data" / "processed"


@st.cache_data
def load_csv(filename: str) -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / filename)


st.title("Retail Sales Forecasting in Uzbekistan")

st.markdown("""
Welcome to the interactive dashboard for the **Retail Sales Forecasting in Uzbekistan** project.

This dashboard presents:

- Exploratory Data Analysis (EDA)
- Forecasting model comparison
- Future retail sales forecast
- Key project information

Use the navigation menu on the left to explore each section.
""")

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Dataset Period", "2020-2026")

with col2:
    st.metric("Regions", "14")

with col3:
    st.metric("Best Model", "SARIMA")

with col4:
    st.metric("MAPE", "6.75%")

st.divider()

st.subheader("Project Summary")

st.write("""
This project develops an end-to-end statistical forecasting framework using official retail sales data
published by the Statistics Agency of Uzbekistan.

Several forecasting models were evaluated, including:

- Naive
- Seasonal Naive
- Simple Exponential Smoothing
- Holt's Linear Trend
- Holt-Winters
- ARIMA
- SARIMA

Hyperparameter tuning identified **SARIMA(2,1,2)(1,1,1,12)** as the best-performing model,
achieving the lowest forecasting error on the test dataset.
""")
