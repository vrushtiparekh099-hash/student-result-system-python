# statistics.py

import csv

FILE_NAME = "students.csv"


def show_statistics():

    try:

        total_students = 0
        passed = 0
        failed = 0

        percentages = []

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.reader(file)

            next(reader)      # Skip Header

            for row in reader:

                total_students += 1

                percentage = float(row[6])

                percentages.append(percentage)

                if row[7] == "Fail":
                    failed += 1
                else:
                    passed += 1

        if total_students == 0:

            print("\nNo Student Records Found.")
            return

        highest = max(percentages)
        lowest = min(percentages)
        average = sum(percentages) / total_students

        print("\n" + "=" * 55)
        print("               STUDENT STATISTICS")
        print("=" * 55)

        print(f"Total Students      : {total_students}")
        print(f"Passed Students     : {passed}")
        print(f"Failed Students     : {failed}")
        print(f"Highest Percentage  : {highest:.2f}%")
        print(f"Lowest Percentage   : {lowest:.2f}%")
        print(f"Average Percentage  : {average:.2f}%")

        print("=" * 55)

    except FileNotFoundError:

        print("\nstudents.csv file not found.")