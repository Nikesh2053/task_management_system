
import json
from pathlib import Path


DATA_FILE = Path(__file__).parent / "tasks.json"


class StorageError(Exception):
    """Custom exception for task storage errors."""
    pass


def load_tasks():
    if not DATA_FILE.exists():
        save_tasks([])
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise StorageError("Task data must be a JSON list.")

        return tasks

    except json.JSONDecodeError as error:
        raise StorageError(
            "Your task data file contains invalid JSON. "
            "Please correct tasks.json and try again."
        ) from error

    except OSError as error:
        raise StorageError(
            "Unable to access the task storage file."
        ) from error


def save_tasks(tasks):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)

    except OSError as error:
        raise StorageError(
            "Unable to save your task. Please check file permissions."
        ) from error
