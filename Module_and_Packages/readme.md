# Python Modules & Packages

## 1. Introduction

As Python projects grow, writing all code in a single file becomes difficult to maintain, understand, and reuse.

Python provides **modules and packages** to organize code into smaller, reusable, and manageable components.

- **Module:** A single Python file (`.py`) containing functions, classes, and variables.
- **Package:** A directory containing multiple related Python modules, usually organized around a common purpose.

They help developers build scalable, maintainable, and reusable applications.

## 2. Modules in Python

A module is simply a Python file that contains reusable code.

### Creating a Module

Create a file named `math_operations.py`:

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

PI = 3.1416
```

### Importing a Module

Create another file named `main.py`:

```python
import math_operations

result = math_operations.add(10, 5)

print(result)  # 15
print(math_operations.PI)
```

### Different Ways to Import Modules

**1. Import the entire module**

```python
import math

print(math.sqrt(25))
```

**2. Import specific functions**

```python
from math import sqrt, factorial

print(sqrt(25))
print(factorial(5))
```

**3. Import with an alias**

```python
import numpy as np

array = np.array([1, 2, 3])
```

**4. Import all names (not recommended)**

```python
from math import *
```

Avoid wildcard imports because they can create naming conflicts and reduce code readability.

## 3. Packages in Python

A package is a directory that groups related Python modules together.

### Example Package Structure

```text
my_project/
│
├── main.py
│
└── utilities/
    ├── __init__.py
    ├── math_operations.py
    └── string_operations.py
```

The `__init__.py` file identifies a regular Python package and can also contain package initialization code. Modern Python also supports namespace packages without it.

### Creating Package Modules

**math_operations.py**

```python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b
```

**string_operations.py**

```python
def uppercase(text):
    return text.upper()

def lowercase(text):
    return text.lower()
```

### Importing from a Package

In `main.py`:

```python
from utilities.math_operations import add, multiply
from utilities.string_operations import uppercase

print(add(10, 20))
print(multiply(5, 4))
print(uppercase("python"))
```

## 4. Built-in Modules

Python provides many built-in modules that offer ready-to-use functionality.

| Module | Purpose |
|---|---|
| `os` | Interacting with the operating system |
| `sys` | Accessing Python interpreter information |
| `math` | Mathematical operations |
| `random` | Generating random values |
| `datetime` | Working with dates and times |
| `json` | Handling JSON data |
| `pathlib` | Working with file and directory paths |
| `logging` | Application logging |

Example:

```python
import os
import datetime

print(os.getcwd())
print(datetime.datetime.now())
```

## 5. Third-Party Packages

Third-party packages are developed by external contributors and installed using `pip`.

Examples commonly used in AI Engineering:

| Package | Purpose |
|---|---|
| NumPy | Numerical computing |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Scikit-learn | Machine learning |
| TensorFlow | Deep learning |
| PyTorch | Deep learning |
| OpenCV | Image processing |
| Transformers | Working with pretrained models |

### Installing Packages

```bash
pip install numpy pandas matplotlib
```

### Importing Packages

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

## 6. `__name__ == "__main__"`

Python provides a special variable called `__name__`.

It helps determine whether a Python file is executed directly or imported as a module.

```python
def main():
    print("Application started")

if __name__ == "__main__":
    main()
```

- When the file runs directly, `__name__` is `"__main__"`.
- When the file is imported, `__name__` contains its module name.

This prevents application-specific code from executing automatically when another file imports the module.

## 7. Absolute and Relative Imports

Python supports two common import approaches.

**Absolute import:**

```python
from utilities.math_operations import add
```

**Relative import:**

```python
from .math_operations import add
```

Relative imports are useful when importing modules within the same package.

## 8. Recommended Project Structure for AI Engineering

For larger AI and machine learning projects, separate code according to its responsibility.

```text
ai_project/
│
├── main.py
├── requirements.txt
│
├── data/
│   ├── raw/
│   └── processed/
│
├── config/
│   └── settings.py
│
├── preprocessing/
│   ├── __init__.py
│   ├── cleaning.py
│   └── normalization.py
│
├── models/
│   ├── __init__.py
│   └── model.py
│
├── training/
│   ├── __init__.py
│   └── train.py
│
├── evaluation/
│   ├── __init__.py
│   └── metrics.py
│
└── utils/
    ├── __init__.py
    └── helpers.py
```

**Benefits:**

- Separates preprocessing, training, and evaluation.
- Makes code easier to debug and maintain.
- Encourages code reusability.
- Supports collaboration among developers.
- Makes large AI projects easier to scale.

## 9. Best Practices

1. Keep each module focused on a specific responsibility.
2. Use meaningful and descriptive module and package names.
3. Avoid writing the entire application in one Python file.
4. Prefer explicit imports over wildcard imports.
5. Use `__init__.py` when organizing regular Python packages.
6. Avoid circular imports between modules.
7. Keep dependencies documented in `requirements.txt`.
8. Use reusable functions and classes instead of duplicating code.
9. Keep configuration, preprocessing, model training, and evaluation separate.

## 10. Key Takeaways

| Concept | Description |
|---|---|
| Module | A single Python `.py` file |
| Package | A collection of related Python modules |
| `import` | Imports a module |
| `from ... import` | Imports specific objects |
| `as` | Creates an alias |
| `__init__.py` | Initializes a regular Python package |
| `__name__` | Identifies the module's execution context |
| `pip` | Installs third-party packages |

**Final Note:** Modules and packages are essential for writing clean, reusable, maintainable, and scalable Python applications. They become particularly important when developing machine learning pipelines, deep learning systems, and production-level AI applications.