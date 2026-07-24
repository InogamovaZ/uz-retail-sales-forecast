"""
Module: load_data.py

This module contains functions for loading raw data into the project.
"""

import json
from typing import Any


def load_json(file_path: str) -> Any:
    """
    Load a JSON file and return its contents.

    Args:
        file_path (str): Path to the JSON file.

    Returns:
        Any: Parsed JSON content (usually a dictionary or a list).
    """

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data