# search.py

import csv

FILE_NAME = "students.csv"


def search_student(roll_no):

    try:

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.reader(file)

            next(reader)      # Skip Header

            found = False

            for row in reader:

                if row[0] == roll_no:

                    print("\n" + "=" * 45)
                    print("         STUDENT DETAILS")
                    print("=" * 45)

                    print(f"Roll Number : {row[0]}")
                    print(f"Name        : {row[1]}")
                    print(f"English     : {row[2]}")
                    print(f"Maths       : {row[3]}")
                    print(f"Science     : {row[4]}")
                    print(f"Total       : {row[5]}")
                    print(f"Percentage  : {row[6]}%")
                    print(f"Grade       : {row[7]}")

                    print("=" * 45)

                    found = True
                    break

            if not found:
                print("\n❌ Student not found.")

    except FileNotFoundError:

        print("\n❌ students.csv file not found.")