# Retail Sales Forecasting in Uzbekistan

End-to-end data science project for forecasting retail sales in Uzbekistan using statistical time series models and Streamlit.

## Project Overview

This repository presents a complete time series forecasting workflow for monthly retail sales in Uzbekistan using official government statistics. It covers data loading, preprocessing, validation, exploratory analysis, model comparison, SARIMA tuning, final forecasting, and an interactive Streamlit dashboard.

## Business Problem

Retail sales are a key indicator of economic activity. Businesses, investors, researchers, and public-sector analysts can use retail sales forecasts to understand consumer demand, monitor economic growth, and support planning decisions.

## Data

Primary source: Statistics Agency of Uzbekistan.

Dataset characteristics:

- Monthly observations from January 2020 to June 2026
- Republic-level series and 14 administrative regions
- Retail sales reported in million UZS
- Original cumulative monthly values transformed into monthly retail sales

During validation, one negative monthly value was detected for the Fergana region in November 2023. Manual inspection showed that it comes from a decrease in the official cumulative value between October and November 2023. The observation is retained to preserve fidelity to the official source.

## Final Model

The best-performing model is:

**SARIMA(2,1,2)(1,1,1,12)**

Performance on the test period:

| Metric | Value |
| --- | ---: |
| MAE | 3,737,429 |
| RMSE | 6,600,003 |
| MAPE | 6.75% |

The final 12-month forecast is saved in:

- [`data/processed/final_sarima_forecast.csv`](data/processed/final_sarima_forecast.csv)
- [`data/processed/future_forecast.csv`](data/processed/future_forecast.csv)

## Repository Structure

```text
.
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── retail_sales_forecasting.ipynb
├── pages/
│   ├── about.py
│   ├── eda.py
│   ├── forecasting_models.py
│   └── future_forecast.py
├── reports/
│   ├── article/
│   └── figures/
├── src/
│   └── data/
├── streamlit_app.py
├── requirements.txt
└── environment.yml
```

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/<your-username>/uz-retail-sales-forecast.git
cd uz-retail-sales-forecast
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

Conda users can use:

```bash
conda env create -f environment.yml
conda activate uz-retail-env
```

## Reproduce the Data Pipeline

Run the ETL pipeline from the repository root:

```bash
python -m src.data.run_pipeline
```

This regenerates:

- `data/processed/retail_sales_processed.csv`

## Run the Notebook

Open and run the full notebook:

```bash
jupyter lab notebooks/retail_sales_forecasting.ipynb
```

The notebook compares baseline, exponential smoothing, ARIMA, and SARIMA models, then uses the tuned **SARIMA(2,1,2)(1,1,1,12)** model for the final forecast.

## Run the Streamlit Dashboard

Launch the dashboard from the repository root:

```bash
streamlit run streamlit_app.py
```

Dashboard pages:

- Exploratory Data Analysis
- Forecasting Model Comparison
- Future Forecast
- About the Project

## Reports and Figures

- [Technical report](reports/article/Retail_Sales_Forecasting_in_Uzbekistan_Using_Statistical_Time_Series_Models.docx)
- [Monthly retail sales trend](reports/figures/monthly_retail_sales_trend.png)
- [Regional average sales](reports/figures/regional_average_sales.png)

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Scikit-learn
- Statsmodels
- Streamlit

## Future Improvements

- Add macroeconomic indicators such as GDP, inflation, and exchange rates
- Evaluate machine learning and deep learning forecasting models
- Automate monthly data refreshes
- Deploy the Streamlit dashboard publicly

## Usage

This repository is published as a professional data science portfolio project. The source code and data are provided for learning, evaluation, and demonstration purposes.
