# Files, Paths, Environment Variables & Serialization in Python

## 1. File Handling

File handling allows Python programs to read, write, create, and manage files.

### Opening Files

Use the built-in `open()` function.

```python
# Read a file
with open("data.txt", "r") as file:
    content = file.read()

# Write to a file (overwrites existing content)
with open("data.txt", "w") as file:
    file.write("Hello, AI Engineering!")

# Append to a file
with open("data.txt", "a") as file:
    file.write("\nNew data")
```

### Common File Modes

| Mode | Description |
|---|---|
| `r` | Read |
| `w` | Write (overwrite) |
| `a` | Append |
| `x` | Create a new file |
| `b` | Binary mode |
| `t` | Text mode (default) |

**Best Practice:** Use `with open()` because it automatically closes the file, even if an exception occurs.

---

## 2. Working with File Paths

The `pathlib` module provides an object-oriented approach to handling file paths.

```python
from pathlib import Path

# Create a path
file_path = Path("data") / "dataset.csv"

# Check whether a file exists
print(file_path.exists())

# Check whether it is a file or directory
print(file_path.is_file())
print(file_path.is_dir())

# Create directories
Path("outputs").mkdir(parents=True, exist_ok=True)

# Get file name and extension
print(file_path.name)
print(file_path.suffix)

# Read and write text
file_path.write_text("Sample data")
content = file_path.read_text()
```

**Why it matters:** AI projects frequently involve managing datasets, model checkpoints, configuration files, logs, and output directories.

---

## 3. Environment Variables

Environment variables store configuration values outside the source code.

They are useful for managing API keys, database credentials, model settings, and application configurations.

```python
import os

# Read an environment variable
api_key = os.getenv("API_KEY")

# Set an environment variable
os.environ["MODEL_NAME"] = "gpt-model"

# Read with a default value
model = os.getenv("MODEL_NAME", "default-model")

print(model)
```

### Using `.env` Files

Install the package:

```bash
pip install python-dotenv
```

Create a `.env` file:

```env
API_KEY=your_secret_key
MODEL_NAME=my_ai_model
```

Load environment variables:

```python
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_KEY")
model_name = os.getenv("MODEL_NAME")
```

**Security Best Practices:**
- Never hardcode API keys or passwords.
- Never commit `.env` files to GitHub.
- Add `.env` to `.gitignore`.
- Use environment variables for sensitive configuration.

---

## 4. JSON Serialization

JSON (JavaScript Object Notation) is a lightweight format for storing and exchanging structured data.

Python provides the built-in `json` module.

### Python Dictionary to JSON

```python
import json

data = {
    "model": "CNN",
    "accuracy": 0.95,
    "epochs": 20
}

# Serialize: Python object → JSON string
json_data = json.dumps(data, indent=4)

print(json_data)
```

### JSON to Python Dictionary

```python
# Deserialize: JSON string → Python object
python_data = json.loads(json_data)

print(python_data["model"])
```

### Working with JSON Files

```python
# Write JSON to a file
with open("config.json", "w") as file:
    json.dump(data, file, indent=4)

# Read JSON from a file
with open("config.json", "r") as file:
    loaded_data = json.load(file)
```

**Important JSON Methods:**

| Method | Purpose |
|---|---|
| `json.dumps()` | Python object → JSON string |
| `json.loads()` | JSON string → Python object |
| `json.dump()` | Write JSON to file |
| `json.load()` | Read JSON from file |

---

## 5. CSV File Handling

CSV (Comma-Separated Values) is commonly used for storing tabular data.

Python provides the built-in `csv` module.

### Writing CSV Files

```python
import csv

data = [
    ["Name", "Accuracy"],
    ["CNN", 0.95],
    ["ResNet", 0.97]
]

with open("results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)
```

### Reading CSV Files

```python
import csv

with open("results.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

### Working with CSV Using Pandas

```python
import pandas as pd

# Read CSV
df = pd.read_csv("dataset.csv")

# Inspect data
print(df.head())
print(df.info())

# Save CSV
df.to_csv("processed_data.csv", index=False)
```

**AI Engineering Use Cases:**
- Loading datasets and labels.
- Managing training metadata.
- Saving model evaluation results.
- Analyzing predictions.

---

## 6. Basic Serialization

Serialization converts Python objects into a format that can be stored or transferred.

Deserialization reconstructs the original object.

### Using Pickle

The `pickle` module supports serialization of many Python objects.

```python
import pickle

data = {
    "model": "CNN",
    "accuracy": 0.95
}

# Serialize
with open("data.pkl", "wb") as file:
    pickle.dump(data, file)

# Deserialize
with open("data.pkl", "rb") as file:
    loaded_data = pickle.load(file)

print(loaded_data)
```

**Important:** Never load pickle files from untrusted sources because deserialization can execute malicious code.

### Serialization in AI Engineering

| Format | Common Use |
|---|---|
| JSON | Configuration and structured metadata |
| CSV | Tabular datasets and experiment results |
| Pickle | Python object serialization |
| Joblib | Saving certain Python objects and scikit-learn models |
| PyTorch `.pt` / `.pth` | Saving model weights or checkpoints |
| TensorFlow SavedModel | Saving TensorFlow models |

---

## 7. Important Concepts to Remember

| Concept | Main Purpose |
|---|---|
| File Handling | Read and write data |
| `pathlib` | Manage file and directory paths |
| Environment Variables | Store configuration securely |
| JSON | Exchange structured data |
| CSV | Store tabular data |
| Serialization | Convert objects into storable formats |
| Deserialization | Reconstruct stored objects |

## 8. Practical Mini Project

**Task: AI Model Configuration Manager**

Build a small Python program that:

1. Reads model configuration from a JSON file.
2. Retrieves an API key from environment variables.
3. Creates an output directory using `pathlib`.
4. Saves model evaluation results in a CSV file.
5. Serializes a Python dictionary using JSON.

This combines essential Python skills used in real-world AI engineering projects.

---

## Key Takeaway

File handling, paths, environment variables, and serialization are fundamental Python skills for building reliable AI applications. They help manage datasets, configurations, API credentials, model checkpoints, and experiment results efficiently.