"""
Module: check_cumulative.py

Temporary script to verify whether the retail sales data
is cumulative within each year.
"""

from pathlib import Path

from load_data import load_json
from transform_data import (
    create_dataframe,
    convert_date_column,
    extract_data_table,
    rename_columns,
    reshape_to_tidy,
)

FILE_PATH = Path("data/raw/retail_sales_2026-07-23.json")


def main() -> None:
    """Inspect the Republic of Uzbekistan data."""

    raw_data = load_json(FILE_PATH)

    table = extract_data_table(raw_data)

    df = create_dataframe(table)

    df = reshape_to_tidy(df)

    df = rename_columns(df)

    df = convert_date_column(df)

    uzbekistan = df[df["region_code"] == "1700"]

    print(
        uzbekistan[
            ["date", "retail_sales_mln_uzs"]
        ].head(12)
    )


if __name__ == "__main__":
    main()