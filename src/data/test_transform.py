"""
Module: test_transform.py

Simple script for testing transformation functions.
"""

from pathlib import Path

from src.data.load_data import load_json
from src.data.transform_data import (
    create_dataframe,
    convert_cumulative_to_monthly,
    convert_date_column,
    extract_data_table,
    rename_columns,
    reshape_to_tidy,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FILE_PATH = PROJECT_ROOT / "data" / "raw" / "retail_sales_2026-07-23.json"


def main() -> None:
    """Test the transformation pipeline."""

    raw_data = load_json(FILE_PATH)

    table = extract_data_table(raw_data)

    df = create_dataframe(table)

    df = reshape_to_tidy(df)

    df = rename_columns(df)

    df = convert_date_column(df)

    df = convert_cumulative_to_monthly(df)

    uzbekistan = df[df["region_code"] == "1700"]

    print("=" * 70)
    print("FIRST 12 MONTHS OF UZBEKISTAN")
    print("=" * 70)

    print(
        uzbekistan[
            [
                "date",
                "retail_sales_mln_uzs",
                "monthly_retail_sales_mln_uzs",
            ]
        ].head(12)
    )


if __name__ == "__main__":
    main()
