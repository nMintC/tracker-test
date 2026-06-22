# Conventions

## Code Style

- Keep functions short and readable.
- Use simple names for variables and functions.
- Prefer plain Python over clever tricks.
- Separate CLI code, business logic, and storage code.

## Testing Rules

- Put unit tests in `tests/unit/`.
- Test one behavior at a time.
- Cover normal cases and common edge cases.
- Keep tests easy to read.

## Error Handling Rules

- Show clear messages for user mistakes.
- Do not crash for missing files or bad command input.
- Raise `ValueError` for invalid data in helper code when that keeps the failure easy to understand.
