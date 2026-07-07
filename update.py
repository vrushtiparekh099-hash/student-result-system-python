# update.py

import csv
from student import Student
from result import Result
from validation import validate_name, validate_marks

FILE_NAME = "students.csv"


def update_student(roll_no):

    updated = False
    records = []

    try:

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.reader(file)

            header = next(reader)
            records.append(header)

            for row in reader:

                if row[0] == roll_no:

                    print("\nStudent Found")
                    print("-" * 40)

                    print(f"Current Name     : {row[1]}")
                    print(f"Current English  : {row[2]}")
                    print(f"Current Maths    : {row[3]}")
                    print(f"Current Science  : {row[4]}")

                    print("-" * 40)

                    name = input("Enter New Name : ")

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
                        roll_no,
                        name,
                        int(english),
                        int(maths),
                        int(science)
                    )

                    total = Result.total(student)
                    percentage = Result.percentage(student)
                    grade = Result.grade(student)

                    records.append([
                        roll_no,
                        name,
                        english,
                        maths,
                        science,
                        total,
                        f"{percentage:.2f}",
                        grade
                    ])

                    updated = True

                else:

                    records.append(row)

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerows(records)

        if updated:

            print("\n✅ Student Updated Successfully.")

        else:

            print("\n❌ Student not found.")

    except FileNotFoundError:

        print("\n❌ students.csv file not found.")