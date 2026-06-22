"""Tests for JSON storage."""

from src.storage import load_tasks, save_tasks
from src.task import Task


def test_load_tasks_returns_empty_list_for_missing_file(tmp_path):
    file_path = tmp_path / "tasks.json"

    tasks = load_tasks(file_path)

    assert tasks == []


def test_save_and_load_tasks_round_trip(tmp_path):
    file_path = tmp_path / "tasks.json"
    tasks = [
        Task(id=1, title="Learn Codex structure"),
        Task(id=2, title="Write tests", completed=True),
    ]

    save_tasks(tasks, file_path)
    loaded_tasks = load_tasks(file_path)

    assert loaded_tasks == tasks


def test_load_tasks_rejects_invalid_json(tmp_path):
    file_path = tmp_path / "tasks.json"
    file_path.write_text("{not valid json}", encoding="utf-8")

    try:
        load_tasks(file_path)
    except ValueError as exc:
        assert "invalid JSON" in str(exc)
    else:
        raise AssertionError("Expected load_tasks to raise ValueError.")
