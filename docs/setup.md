# Setup

## Requirements

- Python 3.14 or newer
- `uv` if you want to use the `uv run` commands
- `pytest` for running tests

## Install Steps

1. Make sure Python is installed.
2. Install the project dependencies with `uv sync` if you are using uv.
3. If you are not using uv, make sure `pytest` is available in your environment.

## Run Steps

```powershell
python src/cli.py add "Learn Codex structure"
python src/cli.py list
python src/cli.py done 1
python src/cli.py delete 1
```

The app creates `tasks.json` in the project root if it needs to save tasks.

## Test Steps

```powershell
pytest
```

If you are using uv, run:

```powershell
uv run pytest
```
