"""
Module: test_validation.py

Run basic validation checks on the transformed dataset.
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
from src.data.validate_data import (
    check_duplicate_rows,
    check_missing_values,
    check_negative_sales,
    check_region_observations,
    get_negative_sales,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FILE_PATH = PROJECT_ROOT / "data" / "raw" / "retail_sales_2026-07-23.json"


def main() -> None:
    """Run validation checks."""

    raw_data = load_json(FILE_PATH)

    table = extract_data_table(raw_data)

    df = create_dataframe(table)

    df = reshape_to_tidy(df)

    df = rename_columns(df)

    df = convert_date_column(df)

    df = convert_cumulative_to_monthly(df)

    print("=" * 60)
    print("MISSING VALUES")
    print("=" * 60)
    print(check_missing_values(df))

    print("\n" + "=" * 60)
    print("DUPLICATE ROWS")
    print("=" * 60)
    print(check_duplicate_rows(df))

    print("\n" + "=" * 60)
    print("NEGATIVE SALES ROWS")
    print("=" * 60)

    print(
        get_negative_sales(df)[
            [
                "region_code",
                "region_en",
                "date",
                "retail_sales_mln_uzs",
                "monthly_retail_sales_mln_uzs",
            ]
        ]
    )

    print("\n" + "=" * 60)
    print("OBSERVATIONS PER REGION")
    print("=" * 60)
    print(check_region_observations(df))

    fergana = df[
        (df["region_code"] == "1730") &
        (df["date"].dt.year == 2023)
    ]

    print("\n" + "=" * 70)
    print("FERGANA REGION - 2023")
    print("=" * 70)

    print(
        fergana[
            [
                "date",
                "retail_sales_mln_uzs",
                "monthly_retail_sales_mln_uzs",
            ]
        ]
    )


if __name__ == "__main__":
    main()
