# delete.py

import csv

FILE_NAME = "students.csv"


def delete_student(roll_no):

    deleted = False
    records = []

    try:

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.reader(file)

            # Save Header
            header = next(reader)
            records.append(header)

            for row in reader:

                if row[0] == roll_no:

                    deleted = True

                else:

                    records.append(row)

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerows(records)

        if deleted:

            print("\n✅ Student Deleted Successfully.")

        else:

            print("\n❌ Student not found.")

    except FileNotFoundError:

        print("\n❌ students.csv file not found.")