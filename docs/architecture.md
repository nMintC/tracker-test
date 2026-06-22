# Architecture

## Overview

This project is a simple task tracker CLI with three small modules:

- `src/task.py` holds the task data model and task operations.
- `src/storage.py` loads and saves tasks in JSON format.
- `src/cli.py` reads user commands and prints messages.

## Module Responsibilities

- `task.py`
  - defines the `Task` model
  - creates new tasks
  - marks tasks as done
  - deletes tasks from a list

- `storage.py`
  - reads `tasks.json`
  - writes the current tasks back to `tasks.json`
  - handles a missing file by returning an empty list

- `cli.py`
  - parses command-line arguments
  - calls task helpers and storage helpers
  - shows friendly success and error messages

## Data Flow

1. The user runs a CLI command.
2. `src/cli.py` loads tasks from `tasks.json`.
3. `src/task.py` updates the in-memory task list.
4. `src/storage.py` saves the updated list back to disk.
5. The CLI prints the result for the user.

## Storage Explanation

Tasks are stored as JSON in a local `tasks.json` file.

The file contains a list of task objects with these fields:

- `id`
- `title`
- `completed`

If the file does not exist, the app treats it as an empty task list.
