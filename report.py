# report.py

from result import Result


def print_result(student):

    print("\n" + "=" * 50)
    print("            STUDENT RESULT CARD")
    print("=" * 50)

    print(f"Roll Number : {student.roll_no}")
    print(f"Student Name: {student.name}")

    print("-" * 50)

    print(f"English     : {student.english}")
    print(f"Maths       : {student.maths}")
    print(f"Science     : {student.science}")

    print("-" * 50)

    total = Result.total(student)
    percentage = Result.percentage(student)
    grade = Result.grade(student)

    print(f"Total Marks : {total}/300")
    print(f"Percentage  : {percentage:.2f}%")
    print(f"Grade       : {grade}")

    if grade == "Fail":
        status = "FAIL"
    else:
        status = "PASS"

    print(f"Status      : {status}")

    print("=" * 50)