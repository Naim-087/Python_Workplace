from utils.file_handler import load_students, save_students

from config.setting import (
    MIN_AGE,
    MAX_AGE,
    MIN_MARKS,
    MAX_MARKS
)


def find_student(students, student_id):

    for student in students:

        if student["id"] == student_id:
            return student

    return None


def read_student_id():

    while True:

        try:
            student_id = int(input("Enter Student ID: "))

            if student_id > 0:
                return student_id

            print("ID must be positive.")

        except ValueError:
            print("Enter a valid ID.")


# SEARCH STUDENT
def search_student():

    students = load_students()

    student_id = read_student_id()

    student = find_student(students, student_id)

    if student:

        print("\nStudent Found!")

        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Marks:", student["marks"])

    else:
        print("Student not found!")


# UPDATE STUDENT
def update_student():

    students = load_students()

    student_id = read_student_id()

    student = find_student(students, student_id)

    if not student:
        print("Student not found!")
        return

    print("\nEnter new information.")
    print("Press Enter to keep the existing value.")

    name = input(f"Name [{student['name']}]: ").strip()

    if name:
        student["name"] = name

    age = input(f"Age [{student['age']}]: ").strip()

    if age:
        try:
            age = int(age)

            if MIN_AGE <= age <= MAX_AGE:
                student["age"] = age
            else:
                print("Invalid age. Keeping previous age.")

        except ValueError:
            print("Invalid age. Keeping previous age.")

    marks = input(f"Marks [{student['marks']}]: ").strip()

    if marks:
        try:
            marks = int(marks)

            if MIN_MARKS <= marks <= MAX_MARKS:
                student["marks"] = marks
            else:
                print("Invalid marks. Keeping previous marks.")

        except ValueError:
            print("Invalid marks. Keeping previous marks.")

    if save_students(students):
        print("Student updated successfully!")


# DELETE STUDENT
def delete_student():

    students = load_students()

    student_id = read_student_id()

    student = find_student(students, student_id)

    if not student:
        print("Student not found!")
        return

    confirmation = input(
        f"Are you sure you want to delete {student['name']}? (y/n): "
    ).strip().lower()

    if confirmation == "y":

        students.remove(student)

        if save_students(students):
            print("Student deleted successfully!")

    else:
        print("Deletion cancelled.")