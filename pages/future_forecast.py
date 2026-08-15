from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


MODEL_NAME = "SARIMA(2,1,2)(1,1,1,12)"
DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"


st.set_page_config(
    page_title="Future Forecast",
    page_icon=":chart_with_upwards_trend:",
    layout="wide",
)


@st.cache_data
def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    history = pd.read_csv(DATA_DIR / "retail_sales_processed.csv")
    forecast = pd.read_csv(DATA_DIR / "final_sarima_forecast.csv")

    history["date"] = pd.to_datetime(history["date"])
    forecast["date"] = pd.to_datetime(forecast["date"])

    required_forecast_columns = {"date", "forecast_sales_mln_uzs"}
    missing_columns = required_forecast_columns.difference(forecast.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Forecast file is missing required columns: {missing}")

    return history, forecast


history, forecast = load_data()
history = history[history["region_code"] == 1700].copy()

st.title("Retail Sales Forecast")
st.markdown(f"Forecast model: **{MODEL_NAME}**")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Forecast Horizon", f"{len(forecast)} months")

with col2:
    st.metric("Forecast Start", forecast["date"].min().strftime("%b %Y"))

with col3:
    st.metric("Forecast End", forecast["date"].max().strftime("%b %Y"))

st.divider()

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=history["date"],
        y=history["monthly_retail_sales_mln_uzs"],
        mode="lines",
        name="Historical sales",
    )
)

fig.add_trace(
    go.Scatter(
        x=forecast["date"],
        y=forecast["forecast_sales_mln_uzs"],
        mode="lines",
        name=f"{MODEL_NAME} forecast",
        line=dict(dash="dash", width=3),
    )
)

fig.update_layout(
    title=f"Historical Retail Sales and {MODEL_NAME} Forecast",
    xaxis_title="Date",
    yaxis_title="Retail Sales (million UZS)",
    hovermode="x unified",
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Forecast Values")

forecast_table = forecast.copy()
forecast_table["date"] = forecast_table["date"].dt.strftime("%Y-%m")
forecast_table = forecast_table.rename(
    columns={
        "date": "Month",
        "forecast_sales_mln_uzs": f"{MODEL_NAME} forecast, mln UZS",
    }
)

st.dataframe(
    forecast_table,
    use_container_width=True,
    hide_index=True,
)
