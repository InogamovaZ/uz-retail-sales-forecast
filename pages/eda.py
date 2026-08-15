from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"


st.set_page_config(
    page_title="Exploratory Data Analysis",
    page_icon=":chart_with_upwards_trend:",
    layout="wide",
)


@st.cache_data
def load_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    df = pd.read_csv(DATA_DIR / "retail_sales_processed.csv")
    regional = pd.read_csv(DATA_DIR / "regional_average.csv")
    monthly = pd.read_csv(DATA_DIR / "monthly_average.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df, regional, monthly


df, regional, monthly = load_data()

st.title("Exploratory Data Analysis")

st.markdown("""
This page provides an overview of the historical retail sales data
used in this forecasting project.
""")

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Period", "2020-2026")

with col2:
    st.metric("Observations", len(df))

with col3:
    st.metric("Regions", df["region_en"].nunique())

with col4:
    st.metric("Missing Values", int(df.isna().sum().sum()))

st.subheader("Monthly Retail Sales Trend")

national = df[df["region_code"] == 1700]

fig = px.line(
    national,
    x="date",
    y="monthly_retail_sales_mln_uzs",
    title="Monthly Retail Sales in Uzbekistan (2020-2026)",
)

st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("Average Monthly Retail Sales by Region")

fig = px.bar(
    regional,
    x="monthly_retail_sales_mln_uzs",
    y="region_en",
    orientation="h",
    color="monthly_retail_sales_mln_uzs",
    title="Average Monthly Retail Sales by Region (2020-2026)",
)

fig.update_layout(yaxis={"categoryorder": "total ascending"})

st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("Average Monthly Retail Sales by Calendar Month")

fig = px.bar(
    monthly,
    x="month_name",
    y="monthly_retail_sales_mln_uzs",
    color="monthly_retail_sales_mln_uzs",
    title="Average Monthly Retail Sales by Month",
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.info("""
### Key Findings

- Retail sales show a clear long-term upward trend.
- December consistently records the highest average retail sales.
- Tashkent City has the highest average monthly retail sales among all regions.
- The time series exhibits strong annual seasonality, supporting the use of seasonal forecasting models.
""")
