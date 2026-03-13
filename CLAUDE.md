# Task Tracker - Development Guidelines

## Code Conventions

### File & Resource Handling
- **Always use context managers (`with` statements)** for file operations. Never manually call `open()`/`.close()`.
- Use `pathlib.Path` instead of `os.path` for filesystem operations.

### Python Style
- Use `is None` / `is not None` for None comparisons, never `== None` or `!= None`.
- Use `isinstance()` for type checks, never `type(x) == SomeType`.
- Use `enumerate()` instead of `range(len(...))` when iterating with indices.
- Prefer truthiness checks (`if not items:`) over length checks (`if len(items) == 0:`).
- Never shadow Python builtins (e.g., don't use `input`, `filter`, `list`, `id`, `type` as parameter or variable names).

### Security
- **Never hardcode secrets or credentials.** Use environment variables or a secrets manager.
- Use allowlist-based input validation, not blocklist/denylist.
- Never construct SQL queries via string interpolation — use parameterized queries.
- Use proper email validation via a library or robust regex, not naive string checks.

### Error Handling
- Never use bare `except:` clauses. Always catch specific exception types.
- Include meaningful error messages that help with debugging.

### Testing
- Tests must clean up after themselves (implement `tearDown` methods).
- Use `pytest` conventions and fixtures instead of `unittest` where possible.
- Test files should mirror the source structure with a `test_` prefix.
