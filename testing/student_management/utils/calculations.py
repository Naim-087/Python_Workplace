from utils.file_handler import load_students


def calculate_average_marks():

    students = load_students()

    if not students:

        print("No student records available!")
        return

    total_marks = sum(
        student["marks"]
        for student in students
    )

    average = total_marks / len(students)

    print("\n===== MARKS STATISTICS =====")

    print("Total Students:", len(students))

    print("Total Marks:", total_marks)

    print("Average Marks:", round(average, 2))