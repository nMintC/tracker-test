# AGENTS.md

## Project Overview

This project is a small, beginner-friendly Task Tracker CLI.

It is meant to show how Markdown guidance files can help Codex understand a codebase and make safe, consistent changes.

## Project Structure

- `src/`: application code for tasks, storage, and the CLI.
- `tests/unit/`: unit tests for task logic and JSON storage.
- `docs/`: project notes, setup steps, and coding conventions.
- `.agents/skills/`: short workflow guides for Codex tasks.

## Rules for Codex

- Read the current files before editing anything.
- Keep changes small, clear, and easy to review.
- Use only the Python standard library for application code.
- Add or update tests when behavior changes.
- Follow `docs/conventions.md` when writing or editing code.
- Keep CLI code separate from business logic and storage logic.
- Summarize changed files and validation steps at the end.

## Commands

- Run the app: `python src/cli.py`
- Run tests: `pytest`
- Run through uv: `uv run pytest`

## Done Criteria

A task is complete when:

- the feature works as requested
- tests cover the important behavior
- the code follows the project conventions
- the changed files are summarized clearly
