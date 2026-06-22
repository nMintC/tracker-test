"""Tests for task behavior."""

from src.cli import format_task
from src.task import Task, create_task, delete_task, mark_task_done, normalize_title


def test_create_task_trims_title_and_assigns_id():
    tasks: list[Task] = []

    task = create_task(tasks, "  Learn Codex structure  ")

    assert task.id == 1
    assert task.title == "Learn Codex structure"
    assert task.completed is False
    assert tasks == [task]


def test_create_task_rejects_empty_title():
    tasks: list[Task] = []

    try:
        create_task(tasks, "   ")
    except ValueError as exc:
        assert str(exc) == "Task title cannot be empty."
    else:
        raise AssertionError("Expected create_task to raise ValueError.")


def test_mark_task_done_updates_task_state():
    tasks = [Task(id=1, title="Learn Codex structure")]

    result = mark_task_done(tasks, 1)

    assert result is True
    assert tasks[0].completed is True


def test_delete_task_removes_matching_task():
    tasks = [
        Task(id=1, title="First"),
        Task(id=2, title="Second"),
    ]

    result = delete_task(tasks, 1)

    assert result is True
    assert tasks == [Task(id=2, title="Second")]


def test_normalize_title_strips_spaces():
    assert normalize_title("  Keep me  ") == "Keep me"


def test_format_task_marks_completed_tasks():
    task = Task(id=3, title="Finished", completed=True)

    assert format_task(task) == "3. [x] Finished"
