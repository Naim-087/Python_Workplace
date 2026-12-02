from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directory
DATA_DIR = BASE_DIR / "data"

# Student JSON file
STUDENT_FILE = DATA_DIR / "students.json"


# Validation settings
MIN_AGE = 1
MAX_AGE = 120

MIN_MARKS = 0
MAX_MARKS = 100

