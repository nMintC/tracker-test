"""Task model and task-related helpers."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Task:
    """A single task in the tracker."""

    id: int
    title: str
    completed: bool = False

    def to_dict(self) -> dict[str, object]:
        """Convert the task into data that JSON can store."""
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> "Task":
        """Build a task from a dictionary loaded from JSON."""
        return cls(
            id=int(data["id"]),
            title=str(data["title"]),
            completed=bool(data.get("completed", False)),
        )


def normalize_title(title: str) -> str:
    """Trim the title and make sure it is not empty."""
    cleaned_title = title.strip()
    if not cleaned_title:
        raise ValueError("Task title cannot be empty.")
    return cleaned_title


def next_task_id(tasks: list[Task]) -> int:
    """Return the next task id for a list of tasks."""
    return max((task.id for task in tasks), default=0) + 1


def create_task(tasks: list[Task], title: str) -> Task:
    """Create a new task and add it to the list."""
    task = Task(id=next_task_id(tasks), title=normalize_title(title))
    tasks.append(task)
    return task


def find_task(tasks: list[Task], task_id: int) -> Task | None:
    """Find a task by id."""
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def mark_task_done(tasks: list[Task], task_id: int) -> bool:
    """Mark a task as completed."""
    task = find_task(tasks, task_id)
    if task is None:
        return False

    task.completed = True
    return True


def delete_task(tasks: list[Task], task_id: int) -> bool:
    """Delete a task from the list."""
    for index, task in enumerate(tasks):
        if task.id == task_id:
            del tasks[index]
            return True
    return False
