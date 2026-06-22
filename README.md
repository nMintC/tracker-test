# Task Tracker CLI

This is a small Python command-line app for tracking tasks.

It lets you add tasks, list them, mark them as done, and delete them.

## Purpose

The project is intentionally simple so it can be used as a test case for Markdown project context.

It shows how `AGENTS.md`, `docs/*.md`, and `.agents/skills/*.md` can guide Codex toward consistent changes.

## Commands

- Add a task: `python src/cli.py add "Learn Codex structure"`
- List tasks: `python src/cli.py list`
- Mark a task as done: `python src/cli.py done 1`
- Delete a task: `python src/cli.py delete 1`

## Examples

```powershell
python src/cli.py add "Learn Codex structure"
python src/cli.py list
python src/cli.py done 1
python src/cli.py delete 1
```

The app stores tasks in a local `tasks.json` file in the project root.

## Tests

Run the unit tests with:

```powershell
pytest
```

If you are using uv, you can also run:

```powershell
uv run pytest
```
