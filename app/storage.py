import json

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DATA_FILE = DATA_DIR / "employees.json"


def load_employees(file_path=DATA_FILE):
    """
    Load employee data from JSON file.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        return []

    try:

        with open(file_path, "r", encoding="utf-8") as file:

            employees = json.load(file)

        if not isinstance(employees, list):
            raise ValueError("JSON data must be a list.")

        return employees

    except json.JSONDecodeError as error:

        raise ValueError("Invalid JSON file.") from error


def save_employees(employees, file_path=DATA_FILE):
    """
    Save employee data into JSON file.
    """

    file_path = Path(file_path)

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            employees,
            file,
            indent=4,
            ensure_ascii=False
        )