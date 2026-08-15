from pathlib import Path

import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_ROOT / "reports" / "article"
REPORT_CANDIDATES = [
    REPORT_DIR / "Retail_Sales_Forecasting_in_Uzbekistan.pdf",
    REPORT_DIR / "Retail_Sales_Forecasting_in_Uzbekistan_Using_Statistical_Time_Series_Models.pdf",
    REPORT_DIR / "Retail_Sales_Forecasting_in_Uzbekistan_Using_Statistical_Time_Series_Models.docx",
]
REPORT_PATH = next((path for path in REPORT_CANDIDATES if path.exists()), None)


st.title("About the Project")

st.markdown("""
## Retail Sales Forecasting in Uzbekistan

This project presents an end-to-end data science workflow for forecasting
monthly retail sales in Uzbekistan using official government statistics.

The project includes data collection, preprocessing, exploratory data analysis,
statistical forecasting, model evaluation, and visualization through an
interactive Streamlit dashboard.
""")

st.subheader("Project Objectives")

st.markdown("""
- Collect official retail sales statistics.
- Clean and preprocess historical data.
- Explore long-term trends and seasonal patterns.
- Develop and compare multiple forecasting models.
- Select the most accurate forecasting model.
- Generate a 12-month retail sales forecast.
- Present results through an interactive dashboard.
""")

st.subheader("Dataset")

st.markdown("""
The dataset contains monthly retail sales statistics for all regions of
Uzbekistan from **January 2020 to June 2026**.

The original data were obtained from the **Statistics Agency of Uzbekistan**
and transformed from cumulative values into monthly retail sales values for
time series analysis.
""")

st.subheader("Methodology")

st.markdown("""
The project follows a complete forecasting workflow:

1. Data collection
2. Data preprocessing
3. Exploratory Data Analysis (EDA)
4. Time series decomposition
5. Model development
6. Model evaluation
7. Final forecasting
8. Interactive visualization
""")

st.subheader("Forecasting Models")

st.markdown("""
The following forecasting models were evaluated:

- Naive
- Seasonal Naive
- Simple Exponential Smoothing (SES)
- Holt's Linear Trend
- Holt-Winters
- ARIMA
- SARIMA
- Tuned SARIMA
""")

st.success("""
### Best Forecasting Model

**SARIMA(2,1,2)(1,1,1,12)**

Performance:

- MAE: 3.74 million UZS
- RMSE: 6.60 million UZS
- MAPE: 6.75%

The tuned SARIMA model achieved the highest forecasting accuracy among all evaluated models.
""")

st.subheader("Technologies")

st.markdown("""
- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Scikit-learn
- Statsmodels
- Streamlit
""")

st.subheader("Project Structure")

st.code("""
data/
notebooks/
pages/
reports/
src/
tests/
README.md
streamlit_app.py
""")

st.subheader("Author")

st.markdown("""
**Zuhra Inogamova**

Bachelor student

Tashkent University of Information Technologies (TUIT)

This project was developed as a portfolio project to demonstrate
skills in data analysis, statistical forecasting, and interactive
dashboard development.
""")

st.markdown("---")

st.caption(
    "Retail Sales Forecasting in Uzbekistan using Statistical Time Series Models, 2026"
)

st.subheader("Additional Resources")

st.markdown("""
- **GitHub Repository:** `uz-retail-sales-forecast`
- **Project Report:** Download below.
""")

if REPORT_PATH is None:
    st.warning("Project report file was not found in reports/article.")
else:
    mime = (
        "application/pdf"
        if REPORT_PATH.suffix.lower() == ".pdf"
        else "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )
    with REPORT_PATH.open("rb") as report_file:
        st.download_button(
            f"Download Report ({REPORT_PATH.suffix.upper().lstrip('.')})",
            report_file,
            file_name=REPORT_PATH.name,
            mime=mime,
        )
