# Unit Testing and Debugging in Python

## 1. Introduction

Writing code is not enough; we also need to verify that it works correctly and identify errors when something goes wrong.

Python provides testing frameworks and debugging tools to make applications more reliable, maintainable, and easier to develop.

Two important concepts are:

- **Unit Testing:** Testing individual functions or components to verify that they produce the expected results.
- **Debugging:** Identifying, analyzing, and fixing errors in a program.

## 2. Unit Testing

Unit testing is the process of testing individual units of code, such as functions or methods, independently.

### Installing pytest

`pytest` is a popular third-party Python testing framework.

```bash
pip install pytest
```

### Example: Creating a Module

Create a file named `calculator.py`:

```python
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b
```

### Writing Test Cases

Create another file named `test_calculator.py`:

```python
import pytest

from calculator import add, subtract, divide


def test_add():
    assert add(10, 5) == 15


def test_subtract():
    assert subtract(10, 5) == 5


def test_divide():
    assert divide(10, 5) == 2


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
```

### Running Tests

```bash
pytest
```

Run with detailed output:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest test_calculator.py
```

## 3. Important pytest Features

### 3.1 Assertions

Assertions verify whether an expression produces the expected result.

```python
def test_add():
    result = add(10, 20)

    assert result == 30
    assert result > 0
    assert isinstance(result, int)
```

If an assertion fails, pytest reports the expected and actual values.

### 3.2 Testing Exceptions

Use `pytest.raises()` to verify that a function raises an expected exception.

```python
import pytest


def test_division_error():
    with pytest.raises(ZeroDivisionError):
        result = 10 / 0
```

### 3.3 Parametrized Testing

`pytest.mark.parametrize` allows the same test function to run with multiple input combinations.

```python
import pytest
from calculator import add


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (10, 20, 30),
        (-5, 5, 0),
        (0, 0, 0)
    ]
)
def test_add(a, b, expected):
    assert add(a, b) == expected
```

## 4. Debugging in Python

Debugging is the process of identifying and fixing errors in a program.

Common Python errors include:

| Error | Description |
|---|---|
| `SyntaxError` | Incorrect Python syntax |
| `NameError` | Using an undefined variable |
| `TypeError` | Performing an operation on incompatible types |
| `ValueError` | Providing an inappropriate value |
| `IndexError` | Accessing an invalid list index |
| `KeyError` | Accessing a nonexistent dictionary key |

## 5. Understanding Stack Traces

A stack trace shows where an error occurred and how the program reached that point.

Example:

```python
def calculate():
    numbers = [10, 20, 30]
    print(numbers[5])


calculate()
```

Output:

```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    calculate()
  File "main.py", line 3, in calculate
    print(numbers[5])

IndexError: list index out of range
```

### How to Read a Stack Trace

- **Traceback:** Indicates that an error occurred.
- **File:** Identifies the Python file.
- **Line number:** Shows where the error occurred.
- **Error type:** Identifies the category of error.
- **Error message:** Explains what went wrong.

In this example, the list contains only three elements, but the program tries to access index `5`.

## 6. Debugging Using Logging

Logging records information about program execution and helps developers understand application behavior.

Python provides a built-in `logging` module.

### Example

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s: %(message)s"
)


def calculate_total(a, b):

    logging.debug("Calculation started")

    result = a + b

    logging.info(f"Calculation result: {result}")

    return result


calculate_total(10, 20)
```

### Important Logging Levels

| Level | Purpose |
|---|---|
| `DEBUG` | Detailed debugging information |
| `INFO` | General application information |
| `WARNING` | Unexpected situations |
| `ERROR` | Operations that fail |
| `CRITICAL` | Serious application failures |

### Logging Exceptions

```python
import logging

logging.basicConfig(level=logging.INFO)


def divide(a, b):

    try:
        return a / b

    except ZeroDivisionError:
        logging.exception("Division failed")
        raise


divide(10, 0)
```

`logging.exception()` records the exception message and traceback when called inside an exception handler.

## 7. Debugging Using Breakpoints

A breakpoint pauses program execution at a specific line, allowing developers to inspect variables and understand program behavior.

Python provides a built-in debugger called `pdb`.

### Using breakpoint()

```python
def calculate_total(a, b):

    result = a + b

    breakpoint()

    return result


calculate_total(10, 20)
```

When execution reaches `breakpoint()`, the debugger pauses.

### Common pdb Commands

| Command | Purpose |
|---|---|
| `n` | Execute the next line |
| `s` | Step into a function |
| `c` | Continue execution |
| `p variable` | Print a variable |
| `l` | Display surrounding source code |
| `q` | Quit debugging |

### Debugging in VS Code

1. Open your Python file.
2. Click beside a line number to set a breakpoint.
3. Press `F5` to start debugging.
4. Use Step Over, Step Into, and Continue.
5. Inspect variables in the Variables panel.

## 8. Recommended Project Structure

For modular Python applications, keep test files separate from application code.

```text
project/
│
├── main.py
│
├── calculator/
│   ├── __init__.py
│   └── operations.py
│
├── tests/
│   ├── __init__.py
│   ├── test_addition.py
│   └── test_division.py
│
└── requirements.txt
```

### Running Tests

```bash
pytest
```

### Running a Specific Test File

```bash
pytest tests/test_addition.py
```

### Running Tests with Detailed Output

```bash
pytest -v
```

### Measuring Test Coverage

Install the coverage plugin:

```bash
pip install pytest-cov
```

Run:

```bash
pytest --cov=calculator
```

Test coverage indicates how much of the application code is executed during testing. High coverage does not automatically guarantee correct behavior.

## 9. Best Practices

1. Write tests for individual functions and methods.
2. Use descriptive test names.
3. Test normal inputs, edge cases, and invalid inputs.
4. Use `pytest.raises()` to test expected exceptions.
5. Keep test files separate from application modules.
6. Use logging instead of relying entirely on `print()` statements.
7. Read stack traces carefully before changing code.
8. Use breakpoints to inspect variables and execution flow.
9. Run tests after modifying existing code.
10. Test both successful and unsuccessful scenarios.

## 10. Key Takeaways

| Concept | Purpose |
|---|---|
| Unit Testing | Tests individual components |
| pytest | Python testing framework |
| `assert` | Checks expected results |
| `pytest.raises()` | Tests expected exceptions |
| `parametrize` | Tests multiple input combinations |
| Stack Trace | Shows the path leading to an error |
| Logging | Records application execution information |
| Breakpoint | Pauses execution for inspection |
| `pdb` | Built-in Python debugger |
| Test Coverage | Measures executed code during testing |

## Final Note

Unit testing and debugging are essential software engineering skills. They help developers detect errors early, verify functionality, and build reliable applications.

In AI Engineering, these practices are particularly useful for testing data preprocessing functions, data pipelines, model utilities, and evaluation metrics.