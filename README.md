# refactored-parakeet

A simple CLI task tracker built in Python.

## Architecture

- `task_tracker.py` - Main CLI application and task CRUD operations
- `utils.py` - Shared utility functions
- `test_tracker.py` - Test suite

## Development

### Running
```bash
python task_tracker.py <command> [args]
```

### Testing
```bash
python -m pytest test_tracker.py -v
```

### Conventions
- All functions should use type hints for parameters and return values.
- Use the `logging` module for output — not bare `print()` calls — so that verbosity is configurable.
- CSV handling should use the `csv` standard library module, not manual string splitting.
- Dictionary merging should use `{**d1, **d2}` or `d1 | d2` (Python 3.9+), not manual loops.
- List flattening should use `itertools.chain.from_iterable` or list comprehensions.
