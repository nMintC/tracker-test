"""JSON storage helpers for tasks."""

from __future__ import annotations

import json
from pathlib import Path

from src.task import Task

DEFAULT_TASKS_FILE = Path("tasks.json")


def load_tasks(path: Path | str = DEFAULT_TASKS_FILE) -> list[Task]:
    """Load tasks from a JSON file.

    Missing files are treated as empty task lists.
    """
    file_path = Path(path)
    if not file_path.exists():
        return []

    try:
        raw_data = file_path.read_text(encoding="utf-8")
        data = json.loads(raw_data)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Could not read tasks from {file_path}: invalid JSON.") from exc

    if not isinstance(data, list):
        raise ValueError(f"Could not read tasks from {file_path}: expected a list of tasks.")

    tasks: list[Task] = []
    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Task entry {index} in {file_path} is not a JSON object.")

        try:
            tasks.append(Task.from_dict(item))
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Task entry {index} in {file_path} is invalid.") from exc

    return tasks


def save_tasks(tasks: list[Task], path: Path | str = DEFAULT_TASKS_FILE) -> None:
    """Save tasks to a JSON file."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    payload = [task.to_dict() for task in tasks]
    file_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
