"""Shared JSON persistence and input-validation utilities."""
import json
from pathlib import Path


def load_json(file_path, default):
    """Load JSON data, returning a copy of default if the file is missing/empty."""
    path = Path(file_path)
    if not path.exists():
        return default.copy() if isinstance(default, (dict, list)) else default
    try:
        with path.open("r", encoding="utf-8") as file:
            content = json.load(file)
        return content
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path}") from exc


def save_json(file_path, data):
    """Save JSON data using UTF-8 and readable indentation."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def get_non_empty_input(prompt):
    """Read input until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_int_input(prompt, minimum=None, maximum=None):
    """Read and validate an integer from the console."""
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Enter a number less than or equal to {maximum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")
