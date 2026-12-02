from students.add_student import add_student
from students.view_student import view_all_students
from students.manage_student import (
    search_student,
    update_student,
    delete_student
)
from utils.calculations import calculate_average_marks


def show_menu():

    print("\n" + "=" * 40)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average Marks")
    print("7. Exit")


def main():

    while True:

        show_menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_all_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            calculate_average_marks()

        elif choice == "7":
            print("Thank you for using the application!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()