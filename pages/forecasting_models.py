from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"


st.set_page_config(
    page_title="Forecasting Models",
    page_icon=":bar_chart:",
    layout="wide",
)


@st.cache_data
def load_models() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "model_comparison.csv")


models = load_models()
best_model = models.loc[models["MAPE"].idxmin()]

st.title("Forecasting Model Comparison")

st.markdown("""
Several statistical forecasting models were evaluated and compared using
three common forecasting error metrics:

- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- MAPE (Mean Absolute Percentage Error)

Lower values indicate better forecasting performance.
""")

st.divider()

st.subheader("Model Performance")

st.dataframe(
    models,
    use_container_width=True,
    hide_index=True,
)

st.success(f"""
Best Model: **{best_model['Model']}**

MAPE: **{best_model['MAPE']:.2f}%**

MAE: **{best_model['MAE']:,.0f}**

RMSE: **{best_model['RMSE']:,.0f}**
""")

st.divider()

st.subheader("Forecast Accuracy Comparison (MAPE)")

fig = px.bar(
    models.sort_values("MAPE"),
    x="Model",
    y="MAPE",
    color="MAPE",
    text="MAPE",
    title="Forecasting Model Comparison",
)

fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")

fig.update_layout(
    xaxis_title="Forecasting Model",
    yaxis_title="MAPE (%)",
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Interpretation")

st.markdown("""
The comparison shows that forecasting accuracy improves substantially
when trend and seasonality are incorporated into the models.

Among all evaluated approaches, the tuned **SARIMA** model achieved
the lowest forecasting errors, indicating that it best captured the
underlying trend and yearly seasonal behavior of Uzbekistan's retail sales.
""")
