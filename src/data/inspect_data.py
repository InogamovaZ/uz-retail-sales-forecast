"""
Module: inspect_data.py

This script is used to inspect the structure of the raw JSON dataset.
"""

from pathlib import Path

from src.data.load_data import load_json


PROJECT_ROOT = Path(__file__).resolve().parents[2]
FILE_PATH = PROJECT_ROOT / "data" / "raw" / "retail_sales_2026-07-23.json"


def main() -> None:
    """Inspect the first data record."""

    data = load_json(FILE_PATH)

    dataset = data[0]

    first_row = dataset["data"][0]

    print("=" * 60)
    print("FIRST DATA RECORD")
    print("=" * 60)

    for key, value in first_row.items():
        print(f"{key}: {value} ({type(value).__name__})")


if __name__ == "__main__":
    main()
