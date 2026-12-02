from utils.file_handler import load_students, save_students

from config.setting import (
    MIN_AGE,
    MAX_AGE,
    MIN_MARKS,
    MAX_MARKS
)


def read_integer(prompt, minimum, maximum):

    while True:

        try:
            value = int(input(prompt))

            if minimum <= value <= maximum:
                return value

            print(f"Enter a value between {minimum} and {maximum}.")

        except ValueError:
            print("Please enter a valid number.")


def add_student():

    students = load_students()

    student_id = read_integer(
        "Enter Student ID: ", 1, 10**9
    )

    # Check duplicate ID
    for student in students:

        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()

    while not name:
        print("Name cannot be empty!")
        name = input("Enter Student Name: ").strip()

    age = read_integer(
        "Enter Age: ", MIN_AGE, MAX_AGE
    )

    marks = read_integer(
        "Enter Marks: ", MIN_MARKS, MAX_MARKS
    )

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)

    if save_students(students):
        print("\nStudent added successfully!")