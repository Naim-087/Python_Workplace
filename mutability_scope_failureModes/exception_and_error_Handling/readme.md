# Python Exceptions and Error Handling

## 1. Introduction

Exception handling in Python is a mechanism used to detect and manage runtime errors without abruptly terminating a program.

In AI Engineering, exception handling is important for building reliable applications, especially when working with:
- Machine Learning and Deep Learning models
- Data preprocessing and validation
- File handling and dataset loading
- API requests and external services
- Model training and inference pipelines

## 2. Types of Errors in Python

Python errors can generally be divided into three categories:

- **Syntax Errors:** Occur when Python syntax rules are violated.
- **Runtime Errors:** Occur while the program is executing.
- **Logical Errors:** Occur when code runs successfully but produces incorrect results.

Common Python exceptions include:

| Exception | Description |
|---|---|
| `ValueError` | Invalid value passed to a function |
| `TypeError` | Operation performed on an incompatible data type |
| `NameError` | Variable or name is not defined |
| `IndexError` | List index is out of range |
| `KeyError` | Dictionary key does not exist |
| `FileNotFoundError` | Requested file does not exist |
| `ZeroDivisionError` | Division by zero |
| `ImportError` | Module or import cannot be loaded |

## 3. Try and Except

The `try` block contains code that may raise an exception. The `except` block handles the exception if it occurs.

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("Division by zero is not allowed.")
```

## 4. Else Block

The `else` block executes only when no exception occurs inside the `try` block.

```python
try:
    result = 10 / 2

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print("Result:", result)
```

## 5. Finally Block

The `finally` block always executes, whether an exception occurs or not. It is commonly used for cleanup operations.

```python
try:
    file = open("data.txt", "r")
    content = file.read()

except FileNotFoundError:
    print("File not found.")

finally:
    print("Execution completed.")
```

For file handling, Python's `with open()` is generally preferred because it automatically closes the file.

## 6. Raising Exceptions

The `raise` keyword allows developers to generate exceptions manually when a condition is invalid.

```python
def validate_data(data):
    if data is None:
        raise ValueError("Input data cannot be None.")

    return data

validate_data(None)
```

This is useful for validating datasets, model inputs, and configuration parameters.

## 7. Custom Exceptions

Custom exceptions allow developers to define application-specific errors.

```python
class ModelLoadingError(Exception):
    pass


def load_model(path):
    if not path.endswith(".pth"):
        raise ModelLoadingError("Invalid model file format.")

    print("Model loaded successfully.")


try:
    load_model("model.txt")

except ModelLoadingError as error:
    print("Error:", error)
```

## 8. Best Practices

1. Catch specific exceptions instead of using a general `except` block.
2. Avoid silently ignoring exceptions.
3. Use meaningful error messages.
4. Use `finally` or context managers for resource cleanup.
5. Validate input data before processing.
6. Use logging instead of relying only on `print()` in production applications.
7. Create custom exceptions for complex AI applications.
8. Avoid using exceptions as a replacement for normal control flow.

## 9. Application in AI Engineering

Exception handling is particularly useful in AI Engineering:

- **Data Loading:** Handle missing or corrupted datasets.
- **Preprocessing:** Detect invalid images, missing values, and incorrect input shapes.
- **Model Training:** Handle invalid configurations and unexpected training errors.
- **Model Inference:** Validate input dimensions and data types.
- **API Integration:** Manage connection failures and invalid responses.
- **Deployment:** Prevent application crashes and provide meaningful error messages.

### Example: Handling an AI Model Input

```python
import numpy as np

def validate_image(image):
    if image is None:
        raise ValueError("Image is missing.")

    if not isinstance(image, np.ndarray):
        raise TypeError("Image must be a NumPy array.")

    if image.ndim not in (2, 3):
        raise ValueError("Invalid image dimensions.")

    return image

try:
    image = np.zeros((224, 224, 3))
    validate_image(image)
    print("Image is valid.")

except (ValueError, TypeError) as error:
    print("Input validation failed:", error)
```

## 10. Conclusion

Exception handling is an essential Python programming skill for developing robust and reliable applications. In AI Engineering, it helps manage errors during data processing, model development, inference, and deployment.

Understanding `try`, `except`, `else`, `finally`, `raise`, and custom exceptions provides a strong foundation for building production-ready AI systems.

## References

- [Python Official Documentation – Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python Official Documentation – Built-in Exceptions](https://docs.python.org/3/library/exceptions.html)