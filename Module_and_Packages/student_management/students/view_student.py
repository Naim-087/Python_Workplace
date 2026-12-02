from utils.file_handler import load_students


def view_all_students():

    students = load_students()

    if not students:
        print("\nNo student records found!")
        return

    print("\n" + "-" * 60)

    print(
        f"{'ID':<10}"
        f"{'NAME':<25}"
        f"{'AGE':<10}"
        f"{'MARKS':<10}"
    )

    print("-" * 60)

    for student in students:

        print(
            f"{student['id']:<10}"
            f"{student['name']:<25}"
            f"{student['age']:<10}"
            f"{student['marks']:<10}"
        )

    print("-" * 60)