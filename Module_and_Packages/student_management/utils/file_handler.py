import json

from config.setting import DATA_DIR, STUDENT_FILE


# READ DATA
def load_students():

    try:

        DATA_DIR.mkdir(parents=True, exist_ok=True)

        if not STUDENT_FILE.exists():

            STUDENT_FILE.write_text(
                "[]",
                encoding="utf-8"
            )

            return []

        with open(STUDENT_FILE, "r", encoding="utf-8") as file:

            students = json.load(file)

        if not isinstance(students, list):
            print("Invalid student data format.")
            return []

        return students

    except json.JSONDecodeError:

        print("Error: Invalid JSON file.")
        return []

    except OSError as error:

        print("File error:", error)
        return []


# WRITE DATA
def save_students(students):

    try:

        DATA_DIR.mkdir(parents=True, exist_ok=True)

        with open(STUDENT_FILE, "w", encoding="utf-8") as file:

            json.dump(
                students,
                file,
                indent=4
            )

        return True

    except OSError as error:

        print("Error saving data:", error)
        return False