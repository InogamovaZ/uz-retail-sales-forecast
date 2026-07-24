"""
Module: validate_data.py

This module contains functions for validating the processed dataset.
"""

import pandas as pd


def check_missing_values(df: pd.DataFrame) -> pd.Series:
    """Return the number of missing values in each column."""
    return df.isna().sum()


def check_duplicate_rows(df: pd.DataFrame) -> int:
    """Return the number of duplicate rows."""
    return int(df.duplicated().sum())


def check_negative_sales(df: pd.DataFrame) -> int:
    """Return the number of negative monthly sales values."""
    return int((df["monthly_retail_sales_mln_uzs"] < 0).sum())


def get_negative_sales(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return rows where monthly sales are negative.
    """
    return df[df["monthly_retail_sales_mln_uzs"] < 0]


def check_region_observations(df: pd.DataFrame) -> pd.Series:
    """Count observations for each region."""
    return df.groupby("region_code").size()