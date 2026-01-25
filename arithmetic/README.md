# Python Arithmetic Functions

A simple Python project with basic arithmetic functions and corresponding unit tests, designed for learning Python and TDD.

## Features

- Addition, subtraction, multiplication, and division functions (see `arithmetic.py`)
- Unit tests for all operations (see `arithmetic_test.py`)
- Follows red-green TDD philosophy using pytest
- Project instructions in `copilot-instructions.md`

## Tech Stack
- Python
- pytest
- Ubuntu
- gh client

## Usage

1. Clone the repository:
   ```
   git clone <repo-url>
   cd python-copilot
   ```
2. Use the arithmetic.py module in your Python code:
   ```python
   import arithmetic
   result = arithmetic.add(2, 3)
   print(result)  # Output: 5
   ```

## Running Tests

Run the tests with:
```
pytest arithmetic_test.py
```

## License

MIT License
