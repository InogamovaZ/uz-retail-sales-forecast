"""
Module: save_data.py

This module contains functions for saving processed datasets.
"""

from pathlib import Path

import pandas as pd


def save_to_csv(df: pd.DataFrame, output_path: Path) -> None:
    """
    Save a DataFrame to a CSV file.

    Args:
        df: DataFrame to save.
        output_path: Path to the output CSV file.
    """

    # Create the directory if it does not exist
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_path, index=False, encoding="utf-8-sig")