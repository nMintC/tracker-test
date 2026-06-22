"""Command-line interface for the task tracker."""

from __future__ import annotations

import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.storage import DEFAULT_TASKS_FILE, load_tasks, save_tasks
from src.task import Task, create_task, delete_task, mark_task_done


def print_usage() -> None:
    """Show the available commands."""
    print("Usage: python src/cli.py <command> [arguments]")
    print("Commands: add, list, done, delete")


def parse_task_id(args: list[str], command: str) -> int | None:
    """Convert the task id argument into an integer."""
    if len(args) < 2:
        print(f"Error: {command} requires a task id.")
        return None

    try:
        task_id = int(args[1])
    except ValueError:
        print("Error: task id must be a number.")
        return None

    if task_id <= 0:
        print("Error: task id must be a positive number.")
        return None

    return task_id


def format_task(task: Task) -> str:
    """Create one line of output for a task."""
    status = "x" if task.completed else " "
    return f"{task.id}. [{status}] {task.title}"


def main(argv: list[str] | None = None) -> int:
    """Run the CLI."""
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print_usage()
        return 0

    command = args[0]

    try:
        tasks = load_tasks(DEFAULT_TASKS_FILE)
    except ValueError as exc:
        print(f"Error: {exc}")
        return 1

    if command == "add":
        if len(args) < 2:
            print("Error: add requires a task title.")
            return 1

        title = " ".join(args[1:])
        try:
            task = create_task(tasks, title)
        except ValueError as exc:
            print(f"Error: {exc}")
            return 1

        save_tasks(tasks, DEFAULT_TASKS_FILE)
        print(f"Added task {task.id}: {task.title}")
        return 0

    if command == "list":
        if not tasks:
            print("No tasks yet.")
            return 0

        for task in sorted(tasks, key=lambda item: item.id):
            print(format_task(task))
        return 0

    if command == "done":
        task_id = parse_task_id(args, command)
        if task_id is None:
            return 1

        if not mark_task_done(tasks, task_id):
            print(f"Error: task {task_id} not found.")
            return 1

        save_tasks(tasks, DEFAULT_TASKS_FILE)
        print(f"Marked task {task_id} as done.")
        return 0

    if command == "delete":
        task_id = parse_task_id(args, command)
        if task_id is None:
            return 1

        if not delete_task(tasks, task_id):
            print(f"Error: task {task_id} not found.")
            return 1

        save_tasks(tasks, DEFAULT_TASKS_FILE)
        print(f"Deleted task {task_id}.")
        return 0

    print(f"Error: unknown command '{command}'.")
    print_usage()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
