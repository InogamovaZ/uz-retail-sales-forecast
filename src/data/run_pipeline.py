"""
Module: run_pipeline.py

Run the complete ETL pipeline.
"""

from pathlib import Path

from src.data.load_data import load_json
from src.data.save_data import save_to_csv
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
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "retail_sales_2026-07-23.json"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "retail_sales_processed.csv"


def main() -> None:
    """Run the complete ETL pipeline."""

    print("=" * 60)
    print("RETAIL SALES ETL PIPELINE")
    print("=" * 60)

    # Load
    raw_data = load_json(RAW_DATA_PATH)

    # Transform
    table = extract_data_table(raw_data)
    df = create_dataframe(table)
    df = reshape_to_tidy(df)
    df = rename_columns(df)
    df = convert_date_column(df)
    df = convert_cumulative_to_monthly(df)

    # Validation
    missing = check_missing_values(df)
    duplicates = check_duplicate_rows(df)
    negative = check_negative_sales(df)

    print("\nValidation Summary")
    print("-" * 30)

    print(f"Missing values : {missing.sum()}")
    print(f"Duplicate rows : {duplicates}")
    print(f"Negative values: {negative}")

    if missing.sum() == 0:
        print("Missing values check passed")
    else:
        print("Missing values detected")

    if duplicates == 0:
        print("Duplicate check passed")
    else:
        print("Duplicate rows detected")

    if negative == 0:
        print("No negative monthly values")
    else:
        print("Negative monthly values found (review recommended)")

    # Save
    save_to_csv(df, OUTPUT_PATH)

    print("\nProcessed dataset saved successfully.")
    print(f"Location: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
