# main.py

from menu import display_menu
from student import Student
from filehandler import save_student, view_students
from validation import (
    validate_name,
    validate_roll,
    validate_marks,
    roll_exists
)
from report import print_result
from search import search_student
from update import update_student
from delete import delete_student
from ranking import display_ranking
from statistics import show_statistics


def add_student():

    print("\n========== ADD NEW STUDENT ==========")

    roll = input("Enter Roll Number : ")

    if not validate_roll(roll):
        return

    if roll_exists(roll):
        print("❌ Roll Number already exists.")
        return

    name = input("Enter Student Name : ")

    if not validate_name(name):
        return

    english = input("Enter English Marks : ")

    if not validate_marks(english):
        return

    maths = input("Enter Maths Marks : ")

    if not validate_marks(maths):
        return

    science = input("Enter Science Marks : ")

    if not validate_marks(science):
        return

    student = Student(
        roll,
        name,
        int(english),
        int(maths),
        int(science)
    )

    save_student(student)

    print_result(student)


def main():

    while True:

        choice = display_menu()

        if choice == "1":

            add_student()

        elif choice == "2":

            view_students()

        elif choice == "3":

            roll = input("Enter Roll Number : ")

            search_student(roll)

        elif choice == "4":

            roll = input("Enter Roll Number : ")

            update_student(roll)

        elif choice == "5":

            roll = input("Enter Roll Number : ")

            delete_student(roll)

        elif choice == "6":

            display_ranking()

        elif choice == "7":

            show_statistics()

        elif choice == "8":

            roll = input("Enter Roll Number : ")

            search_student(roll)

        elif choice == "9":

            print("\nThank You for using Student Result Management System.")
            break

        else:

            print("\n❌ Invalid Choice. Please Enter 1 to 9.")


if __name__ == "__main__":
    main()