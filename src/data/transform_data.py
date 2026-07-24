"""
Module: transform_data.py

This module contains functions for transforming the raw dataset
into formats suitable for analysis.
"""

from typing import Any

import pandas as pd


def extract_data_table(data: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Extract the data table from the raw JSON structure."""
    return data[0]["data"]


def create_dataframe(table: list[dict[str, Any]]) -> pd.DataFrame:
    """Convert the extracted data into a pandas DataFrame."""
    return pd.DataFrame(table)


def reshape_to_tidy(df: pd.DataFrame) -> pd.DataFrame:
    """Convert the dataset from wide format to tidy (long) format."""

    id_columns = [
        "Code",
        "Klassifikator",
        "Klassifikator_ru",
        "Klassifikator_en",
        "Klassifikator_uzc",
    ]

    return df.melt(
        id_vars=id_columns,
        var_name="Date",
        value_name="Sales",
    )


def rename_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Rename columns using consistent English names."""

    column_mapping = {
        "Code": "region_code",
        "Klassifikator": "region_uz",
        "Klassifikator_ru": "region_ru",
        "Klassifikator_en": "region_en",
        "Klassifikator_uzc": "region_uz_cyrillic",
        "Date": "date",
        "Sales": "retail_sales_mln_uzs",
    }

    return df.rename(columns=column_mapping)


def convert_date_column(df: pd.DataFrame) -> pd.DataFrame:
    """Convert the date column to pandas datetime."""

    df = df.copy()

    df["date"] = (
        df["date"]
        .str.replace("-M", "-", regex=False)
        + "-01"
    )

    df["date"] = pd.to_datetime(df["date"])

    return df


def convert_cumulative_to_monthly(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert cumulative retail sales into monthly retail sales.

    The cumulative values are preserved in the original column.
    A new column is created with monthly values.
    """

    df = df.copy()

    # Sort before calculating differences
    df = df.sort_values(["region_code", "date"])

    # Extract year for grouping
    df["year"] = df["date"].dt.year

    # Calculate monthly sales within each region and year
    df["monthly_retail_sales_mln_uzs"] = (
        df.groupby(
            ["region_code", "year"]
        )["retail_sales_mln_uzs"]
        .diff()
    )

    # January has no previous month, so keep the cumulative value
    january_mask = df["date"].dt.month == 1

    df.loc[
        january_mask,
        "monthly_retail_sales_mln_uzs",
    ] = df.loc[
        january_mask,
        "retail_sales_mln_uzs",
    ]

    # Remove helper column
    df = df.drop(columns="year")

    return df